# LineCrush | Why one search took 1.6 seconds

Jay told me search on LineCrush sometimes felt broken. The PostgreSQL query plan (`EXPLAIN ANALYZE`) showed a join that was rescanning the whole players table for every post in the results. In the plan, the join took about 775 milliseconds. Without it, the posts query took about 7. [LineCrush case study](https://www.spragginsdesigns.xyz/work/linecrush)

I took the player lookup out of the main query. The server now reads the posts first, collects the players they mention, and finds them in up to two indexed lookups. Those are database times. End to end, one text search went from about 1.6 seconds to 0.7. I measured that on my machine against the production database, three runs each way.

The same join had a second problem. When a post had no player ID, it matched on the name alone, and some players in different sports share a name, so a post could link to the wrong person. The new lookup uses the sport too.

## Run the example

From this directory, run these with Python 3.10 or newer. There's nothing to install.

```sh
python3 search.py
python3 -m unittest -v test_search
```

The first command prints the query plans and counts the instructions SQLite runs for the same 50 posts.

| Players in the table | Before | After |
| --- | --- | --- |
| 1,000 | about 379,000 | about 1,700 |
| 20,000 | about 7,561,000 | about 1,700 |

I count instructions because a timer gives a different answer on every laptop. Your numbers may differ a little with another SQLite version.

## What the tests check

- The old query scans the players table. Both new lookups use an index.
- The new search does the same amount of work when the table is four times bigger.
- It runs three queries in total, however many posts come back.
- The post with a shared name now links to the right player. Every other result and the order stay the same.
- A post about an unknown player still shows up, without a link.

## What this leaves out

This is a small model built for the walkthrough, with made-up names and SQLite in place of PostgreSQL. It shows the shape of the problem and the fix. The 1.6 and 0.7 second figures come from the real change, and this example doesn't reproduce them.

That change didn't finish the job either. Another filter in the same search still scanned a table for some queries, so I left that for a separate fix. [The query and the lookups](./search.py) · [Tests](./test_search.py)
