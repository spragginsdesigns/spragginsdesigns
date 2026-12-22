"""SQLite model of a slow search, before and after the fix.

Every name and row is made up. Run this file to print both query plans.
"""

import sqlite3

PLAYER_COUNT = 20_000
POST_COUNT = 50

BEFORE = """
    SELECT posts.id, MIN(players.id)
    FROM posts
    LEFT JOIN players
      ON players.id = posts.player_id
      OR (posts.player_id IS NULL AND players.name = posts.player_name)
    GROUP BY posts.id
    ORDER BY posts.id DESC
"""

POSTS = "SELECT id, sport, player_id, player_name FROM posts ORDER BY id DESC"


def make_db(player_count=PLAYER_COUNT):
    db = sqlite3.connect(":memory:")
    db.executescript("""
        CREATE TABLE players (id INTEGER PRIMARY KEY, sport TEXT, name TEXT);
        CREATE INDEX players_sport_name ON players (sport, name);
        CREATE TABLE posts (
            id INTEGER PRIMARY KEY, sport TEXT, player_id INTEGER, player_name TEXT
        );
    """)
    # Two different people share one name. The basketball player has the lower id.
    db.execute("INSERT INTO players VALUES (1, 'basketball', 'Sam Example')")
    db.execute("INSERT INTO players VALUES (2, 'hockey', 'Sam Example')")
    db.executemany(
        "INSERT INTO players VALUES (?, 'hockey', ?)",
        ((i, f"Player {i}") for i in range(3, player_count + 1)),
    )
    # Odd posts carry a player id. Even posts only have a sport and a name.
    for i in range(1, POST_COUNT - 1):
        player = i + 10
        db.execute(
            "INSERT INTO posts VALUES (?, 'hockey', ?, ?)",
            (i, player if i % 2 else None, f"Player {player}"),
        )
    db.execute("INSERT INTO posts VALUES (?, 'hockey', NULL, 'Sam Example')", (POST_COUNT - 1,))
    db.execute("INSERT INTO posts VALUES (?, 'hockey', NULL, 'Nobody Known')", (POST_COUNT,))
    db.commit()
    return db


def search_before(db):
    """Find each post's player inside the main query."""
    return db.execute(BEFORE).fetchall()


def by_id_query(count):
    return f"SELECT id FROM players WHERE id IN ({', '.join('?' * count)})"


def by_name_query(count):
    return f"""
        WITH wanted(sport, name) AS (VALUES {', '.join(['(?, ?)'] * count)})
        SELECT players.sport, players.name, MIN(players.id)
        FROM wanted CROSS JOIN players
          ON players.sport = wanted.sport AND players.name = wanted.name
        GROUP BY players.sport, players.name
    """


def search_after(db):
    """Read the posts, then look their players up in at most two batches."""
    posts = db.execute(POSTS).fetchall()
    ids = sorted({player_id for _, _, player_id, _ in posts if player_id is not None})
    names = sorted({(sport, name) for _, sport, player_id, name in posts if player_id is None})

    known_ids = set()
    if ids:
        known_ids = {row[0] for row in db.execute(by_id_query(len(ids)), ids)}
    by_name = {}
    if names:
        values = [value for pair in names for value in pair]
        rows = db.execute(by_name_query(len(names)), values)
        by_name = {(sport, name): player_id for sport, name, player_id in rows}

    return [
        (post_id, by_name.get((sport, name)) if player_id is None
         else player_id if player_id in known_ids else None)
        for post_id, sport, player_id, name in posts
    ]


def plan(db, sql, params=()):
    return [row[3] for row in db.execute("EXPLAIN QUERY PLAN " + sql, params)]


def work(db, search):
    """Count the SQLite instructions a search runs. Unlike a timer, this repeats."""
    steps = 0

    def count():
        nonlocal steps
        steps += 1
        return 0

    db.set_progress_handler(count, 1)
    try:
        search(db)
    finally:
        db.set_progress_handler(None, 0)
    return steps


def main():
    db = make_db()
    print("Before")
    for line in plan(db, BEFORE):
        print("  ", line)
    print("After, looking up ids")
    for line in plan(db, by_id_query(2), (11, 13)):
        print("  ", line)
    print("After, looking up names")
    for line in plan(db, by_name_query(1), ("hockey", "Sam Example")):
        print("  ", line)

    print(f"\n{'Players':>8} {'Before':>12} {'After':>8}   SQLite instructions")
    for size in (1_000, 20_000):
        sized = make_db(size)
        print(f"{size:>8,} {work(sized, search_before):>12,} {work(sized, search_after):>8,}")

    post = POST_COUNT - 1
    print("\nHockey post about Sam Example, who is player 2")
    print("   before: player", dict(search_before(db))[post])
    print("   after:  player", dict(search_after(db))[post])


if __name__ == "__main__":
    main()
