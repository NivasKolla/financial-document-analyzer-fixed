
import sqlite3
conn=sqlite3.connect("analysis.db",check_same_thread=False)
cursor=conn.cursor()
cursor.execute('CREATE TABLE IF NOT EXISTS analysis(id INTEGER PRIMARY KEY,query TEXT,result TEXT)')
conn.commit()
