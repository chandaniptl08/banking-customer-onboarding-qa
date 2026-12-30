"""Run read-only SQLite SELECT queries on the synthetic practice database."""
import sqlite3, sys
from pathlib import Path
dbpath=Path(__file__).with_name("training.db")
if not dbpath.exists(): sys.exit("Start app.py --reset once to create the practice database.")
if len(sys.argv)!=2 or not sys.argv[1].strip().lower().startswith("select"):
    sys.exit('Usage: python sql_check.py "SELECT * FROM customers;"')
with sqlite3.connect(f"{dbpath.as_uri()}?mode=ro",uri=True) as db:
    cursor=db.execute(sys.argv[1])
    print(" | ".join(c[0] for c in cursor.description))
    for row in cursor: print(" | ".join(map(str,row)))
