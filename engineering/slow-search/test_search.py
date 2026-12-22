"""Run with: python3 -m unittest -v test_search"""

import unittest

from search import (
    BEFORE, POST_COUNT, by_id_query, by_name_query, make_db, plan,
    search_after, search_before, work,
)

SHARED_NAME_POST = POST_COUNT - 1
UNKNOWN_PLAYER_POST = POST_COUNT


class SearchTests(unittest.TestCase):
    def setUp(self):
        self.db = make_db(1_000)
        self.addCleanup(self.db.close)

    def test_before_scans_players_for_each_post(self):
        self.assertTrue(any(line.startswith("SCAN players") for line in plan(self.db, BEFORE)))

    def test_after_uses_an_index_for_both_lookups(self):
        ids = plan(self.db, by_id_query(2), (11, 13))
        names = plan(self.db, by_name_query(1), ("hockey", "Sam Example"))
        for lines in (ids, names):
            self.assertTrue(any(line.startswith("SEARCH players") for line in lines), lines)
            self.assertFalse(any(line.startswith("SCAN players") for line in lines), lines)

    def test_after_does_the_same_work_as_players_grow(self):
        larger = make_db(4_000)
        self.addCleanup(larger.close)
        self.assertGreater(work(larger, search_before), 3 * work(self.db, search_before))
        self.assertEqual(work(larger, search_after), work(self.db, search_after))

    def test_after_runs_three_queries(self):
        queries = []
        self.db.set_trace_callback(queries.append)
        search_after(self.db)
        self.assertEqual(len(queries), 3)

    def test_before_links_a_shared_name_to_the_wrong_sport(self):
        self.assertEqual(dict(search_before(self.db))[SHARED_NAME_POST], 1)

    def test_after_uses_the_sport_to_pick_the_player(self):
        self.assertEqual(dict(search_after(self.db))[SHARED_NAME_POST], 2)

    def test_every_other_result_and_the_order_stay_the_same(self):
        def others(rows):
            return [row for row in rows if row[0] != SHARED_NAME_POST]
        self.assertEqual(others(search_before(self.db)), others(search_after(self.db)))

    def test_unknown_player_keeps_the_post(self):
        self.assertIn((UNKNOWN_PLAYER_POST, None), search_after(self.db))


if __name__ == "__main__":
    unittest.main(verbosity=2)
