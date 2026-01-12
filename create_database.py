import sqlite3

def create_database():
    with open('task_manager.sql', 'r') as f:
        sql = f.read()

    with sqlite3.connect('task_manager.db') as con:
        cur = con.cursor()
        cur.executescript(sql)

if __name__ == "__main__":
    create_database()