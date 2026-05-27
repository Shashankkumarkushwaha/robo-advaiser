import sqlite3

def init_db():
    conn = sqlite3.connect("finance.db")
    c = conn.cursor()

    c.execute('''CREATE TABLE IF NOT EXISTS users
                 (income INT, expense INT, savings INT)''')

    conn.commit()
    conn.close()

def insert_data(income, expense, savings):
    conn = sqlite3.connect("finance.db")
    c = conn.cursor()

    c.execute("INSERT INTO users VALUES (?, ?, ?)",
              (income, expense, savings))

    conn.commit()
    conn.close()