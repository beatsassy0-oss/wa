import sqlite3
def init_db():
 db = sqlite3.connect('waf.db')
 cur=db.cursor()
 cur.execute("""CREATE TABLE IF NOT EXISTS logs(
 id INTEGER PRIMARY KEY AUTOINCREMENT,
 ip TEXT NOT NULL,
 path TEXT,
 payload TEXT,
 attack_type TEXT,
 score INTEGER,
 timestamp DATETIME DEFAULT CURRENT_TIMESTAMP)""")
 cur.execute("""CREATE TABLE IF NOT EXISTS banned_ips(
  id INTEGER PRIMARY KEY AUTOINCREMENT,
  ip TEXT UNIQUE NOT NULL,
  reason TEXT,
  timestamp DATETIME DEFAULT CURRENT_TIMESTAMP)""")
 cur.execute("""CREATE TABLE IF NOT EXISTS fingerprints(
  id INTEGER PRIMARY KEY AUTOINCREMENT,
  fingerprint TEXT,
  ip TEXT NOT NULL,
  count INTEGER DEFAULT 1,
  timestamp DATETIME DEFAULT CURRENT_TIMESTAMP)
 """)
 cur.execute("""CREATE TABLE IF NOT EXISTS alogs(
 id INTEGER PRIMARY KEY AUTOINCREMENT,
 ip TEXT NOT NULL,
 path TEXT,
 payload TEXT,
 score INTEGER,
 timestamp DATETIME DEFAULT CURRENT_TIMESTAMP)""")
 db.commit()
 db.close()