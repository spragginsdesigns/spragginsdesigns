"""Small SQLite model of two C2 failures, before and after the fix.

Run with Python's standard library. Each failure has a test that shows the old
behavior losing work and a test that shows the fixed behavior keeping it.
"""

import sqlite3
import unittest

BATCH = 50  # How many requests one poll looks at.


def admit_one(db, *, keep_blocked=True, runnable_first=True):
    """One poll. Starts at most one job and returns its issue, or None.

    The defaults are the fixed behavior. The old behavior was
    keep_blocked=False: a request for a blocked issue was marked handled and
    never looked at again. runnable_first=False shows the problem that came
    next: once blocked requests stay pending, an oldest-first batch can be
    nothing but blocked work.
    """
    blocked_last = "blocked, " if runnable_first else ""
    with db:
        wakes = db.execute(f"""
            SELECT w.issue, b.issue IS NOT NULL AS blocked FROM wake AS w
            LEFT JOIN blocker AS b ON b.issue = w.issue
            ORDER BY {blocked_last}w.id LIMIT ?
        """, (BATCH,)).fetchall()
        for issue, blocked in wakes:
            if blocked:
                if not keep_blocked:
                    db.execute("DELETE FROM wake WHERE issue = ?", (issue,))
                continue
            # C2 already wrote the job and consumed its requests in one
            # transaction. Both fixes above kept that property.
            db.execute("INSERT INTO job VALUES (?) ON CONFLICT(issue) DO NOTHING", (issue,))
            db.execute("DELETE FROM wake WHERE issue = ?", (issue,))
            return issue
        return None


class DependencyReplay(unittest.TestCase):
    def setUp(self):
        self.db = sqlite3.connect(":memory:")
        self.addCleanup(self.db.close)
        self.db.executescript("""
            CREATE TABLE wake (id INTEGER PRIMARY KEY, issue TEXT NOT NULL);
            CREATE TABLE blocker (issue TEXT PRIMARY KEY);
            CREATE TABLE job (issue TEXT PRIMARY KEY);
        """)

    def request(self, issue):
        self.db.execute("INSERT INTO wake(issue) VALUES (?)", (issue,))

    def jobs(self):
        return self.db.execute("SELECT issue FROM job").fetchall()

    def blocked_child_then_unblocked(self, **behavior):
        self.db.execute("INSERT INTO blocker VALUES ('child')")
        self.request("child")
        self.request("child")
        self.assertIsNone(admit_one(self.db, **behavior))
        self.assertIsNone(admit_one(self.db, **behavior))
        # The blocker finishes. That update belongs to the blocker, so nothing
        # sends a new request for the child.
        self.db.execute("DELETE FROM blocker WHERE issue = 'child'")
        admit_one(self.db, **behavior)
        admit_one(self.db, **behavior)

    def test_before_blocked_request_is_lost(self):
        self.blocked_child_then_unblocked(keep_blocked=False)
        self.assertEqual(self.jobs(), [])

    def test_after_blocked_twice_then_unblocked_makes_one_job(self):
        self.blocked_child_then_unblocked()
        self.assertEqual(self.jobs(), [("child",)])

    def fifty_five_blocked_then_one_ready(self):
        for i in range(55):
            issue = f"waiting-{i}"
            self.db.execute("INSERT INTO blocker VALUES (?)", (issue,))
            self.request(issue)
        self.request("ready")

    def test_before_old_blocked_work_hides_new_runnable_work(self):
        self.fifty_five_blocked_then_one_ready()
        self.assertIsNone(admit_one(self.db, runnable_first=False))

    def test_after_runnable_work_is_considered_first(self):
        self.fifty_five_blocked_then_one_ready()
        self.assertEqual(admit_one(self.db), "ready")
        self.assertEqual(self.db.execute("SELECT count(*) FROM wake").fetchone(), (55,))

    def test_failure_after_job_insert_keeps_the_request_for_retry(self):
        self.request("child")
        self.db.commit()
        self.db.execute("""
            CREATE TRIGGER fail_once BEFORE DELETE ON wake
            BEGIN SELECT RAISE(ABORT, 'simulated interruption'); END;
        """)
        with self.assertRaises(sqlite3.IntegrityError):
            admit_one(self.db)
        self.assertEqual(self.jobs(), [])
        self.db.execute("DROP TRIGGER fail_once")
        self.assertEqual(admit_one(self.db), "child")


if __name__ == "__main__":
    unittest.main(verbosity=2)
