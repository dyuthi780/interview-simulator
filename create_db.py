import sqlite3

conn=sqlite3.connect("databases/questions.db")
#If questions.db does not exist, SQLite creates it automatically.

cursor=conn.cursor()
#A cursor is like a messenger. It is used to execute SQL commands and fetch data from the database.

cursor.execute("CREATE TABLE IF NOT EXISTS users( id integer PRIMARY KEY AUTOINCREMENT, name TEXT UNIQUE)")

cursor.execute("""
CREATE TABLE IF NOT EXISTS questions(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    subject TEXT,
    question TEXT,
    option_a TEXT,
    option_b TEXT,
    option_c TEXT,
    option_d TEXT,
    correct_answer TEXT,
    explanation TEXT
)
""")

cursor.execute("""
CREATE TABLE IF NOT EXISTS quiz_attempts(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    user_id INTEGER,
    score INTEGER,
    status TEXT,
    current_question INTEGER
)
""")

cursor.execute("""
CREATE TABLE IF NOT EXISTS attempt_questions(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    attempt_id INTEGER,
    question_id INTEGER,
    question_order INTEGER
)
""")

cursor.execute("""
CREATE TABLE IF NOT EXISTS user_answers(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    attempt_id INTEGER,
    question_id INTEGER,
    selected_answer TEXT,
    is_correct INTEGER
)
""")


conn.commit()
conn.close()
#Disconnects from database safely.
print("Database Created!")