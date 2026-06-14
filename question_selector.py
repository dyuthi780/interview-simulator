import sqlite3
import random

conn = sqlite3.connect("databases/questions.db")
cursor = conn.cursor()
    
def get_random_questions(subject, count):
    cursor.execute(
        "SELECT * FROM questions WHERE subject=? ORDER BY RANDOM() LIMIT ?",
        (subject, count)
    )
    return cursor.fetchall()

selected_questions = []

selected_questions.extend(get_random_questions("Python", 2))
selected_questions.extend(get_random_questions("C", 2))
selected_questions.extend(get_random_questions("DBMS", 2))
selected_questions.extend(get_random_questions("OS", 2))
selected_questions.extend(get_random_questions("Web", 1))
selected_questions.extend(get_random_questions("HR", 1))

random.shuffle(selected_questions)

