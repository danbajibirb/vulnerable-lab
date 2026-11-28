import sqlite3

# SECURE VERSION - An gyara shi da Parameterized Query

def login(username, password):
    conn = sqlite3.connect("users.db")
    cur = conn.cursor()

    # Bamu hada maganar user da query ba, mun yi amfani da ?
    query = "SELECT * FROM users WHERE username=? AND password=?"
    cur.execute(query, (username, password))

    user = cur.fetchone()
    conn.close()

    if user:
        print(f"Welcome {username}!")
        return True
    else:
        print("Login failed")
        return False

# Gwadawa: Ko barawo ya rubuta ' OR '1'='1, ba zai shiga ba
# Saboda computer zai dauke shi a matsayin suna kawai, ba umarni ba
login("' OR '1'='1", "123")
