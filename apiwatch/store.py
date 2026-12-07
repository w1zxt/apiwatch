import sqlite3

def record(path, results):
    with sqlite3.connect(path) as db:
        db.execute("""CREATE TABLE IF NOT EXISTS checks(id INTEGER PRIMARY KEY, checked_at TEXT DEFAULT CURRENT_TIMESTAMP,name TEXT,status INTEGER,ms REAL,ok INTEGER,error TEXT)""")
        db.executemany('INSERT INTO checks(name,status,ms,ok,error) VALUES(:name,:status,:ms,:ok,:error)',results)
