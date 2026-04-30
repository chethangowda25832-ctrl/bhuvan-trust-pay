import sqlite3
db = sqlite3.connect('trustguard.db')
db.execute("UPDATE users SET pin='1234' WHERE phone='9876543210'")
db.commit()
rows = db.execute("SELECT id,name,phone,pin FROM users").fetchall()
for r in rows:
    print(r)
db.close()
print("Done — Chethan PIN reset to 1234")
