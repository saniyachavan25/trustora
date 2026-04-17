import sqlite3

conn = sqlite3.connect("trustora.db", check_same_thread=False)
cursor = conn.cursor()

# ---------------- HABITS ----------------
def create_tables():
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS habits (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            habit TEXT
        )
    """)
    conn.commit()

def add_habit(habit):
    cursor.execute("INSERT INTO habits (habit) VALUES (?)", (habit,))
    conn.commit()

def get_habits():
    cursor.execute("SELECT * FROM habits")
    return cursor.fetchall()


# ---------------- DISTRACTIONS ----------------
def create_distraction_table():
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS distractions (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            trigger TEXT
        )
    """)
    conn.commit()

def add_distraction(trigger):
    cursor.execute("INSERT INTO distractions (trigger) VALUES (?)", (trigger,))
    conn.commit()

def get_distractions():
    cursor.execute("SELECT * FROM distractions")
    return cursor.fetchall()