"""Parameterized SQLite queries. Run with Python 3; assertions verify the example."""

import sqlite3
with sqlite3.connect(':memory:') as db:
    db.execute('CREATE TABLE notes (body TEXT)')
    note = "quote ' ; DROP TABLE notes; --"
    db.execute('INSERT INTO notes VALUES (?)', (note,))
    assert db.execute('SELECT body FROM notes').fetchall() == [(note,)]
print('OK: sqlite_parameters')
