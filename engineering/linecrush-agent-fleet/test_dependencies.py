"""Small SQLite model of two C2 failures. Run with Python's standard library."""

import sqlite3
import unittest


def admit_one(db):
    """An eligible issue gets one job, even if two events requested it."""
    with db:
        wake = db.execute("""
            SELECT w.issue FROM wake AS w
            LEFT JOIN blocker AS b ON b.issue = w.issue
            WHERE b.issue IS NULL
            ORDER BY w.id LIMIT 1
        """).fetchone()
        if wake is None:
            return None
        (issue,) = wake
        db.execute("INSERT INTO job VALUES (?) ON CONFLICT(issue) DO NOTHING", (issue,))
        db.execute("DELETE FROM wake WHERE issue = ?", (issue,))
        return issue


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

    def test_blocked_twice_then_unblocked_without_a_new_request(self):
        self.db.execute("INSERT INTO blocker VALUES ('child')")
        self.request("child")
        self.request("child")
        self.assertIsNone(admit_one(self.db))
        self.assertIsNone(admit_one(self.db))
        self.db.execute("DELETE FROM blocker WHERE issue = 'child'")
        self.assertEqual(admit_one(self.db), "child")
        self.assertIsNone(admit_one(self.db))
        self.assertEqual(self.db.execute("SELECT issue FROM job").fetchall(), [("child",)])

    def test_old_blocked_work_cannot_hide_new_runnable_work(self):
        for i in range(55):
            issue = f"waiting-{i}"
            self.db.execute("INSERT INTO blocker VALUES (?)", (issue,))
            self.request(issue)
        self.request("ready")
        # An oldest-first batch of 50 contains only blocked work.
        oldest = self.db.execute("SELECT issue FROM wake ORDER BY id LIMIT 50").fetchall()
        self.assertNotIn(("ready",), oldest)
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
        self.assertEqual(self.db.execute("SELECT issue FROM job").fetchall(), [])
        self.db.execute("DROP TRIGGER fail_once")
        self.assertEqual(admit_one(self.db), "child")


if __name__ == "__main__":
    unittest.main(verbosity=2)
