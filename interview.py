import sqlite3
import random


conn = sqlite3.connect("databases/questions.db")
wrong_questions = []
username = input("Enter your name: ")
cursor = conn.cursor()
cursor.execute(
    "SELECT id FROM users WHERE name=?",
    (username,)
)

user = cursor.fetchone()
if user:
    user_id = user[0]
else:
    cursor.execute(
        "INSERT INTO users(name) VALUES(?)",
        (username,)
    )
    conn.commit()
    user_id = cursor.lastrowid

cursor.execute("""
INSERT INTO quiz_attempts
(user_id, score, status, current_question)
VALUES (?, ?, ?, ?)
""",
(
    user_id,
    0,
    "Started",
    0
))

conn.commit()

attempt_id = cursor.lastrowid

print("User ID:", user_id)
print("Attempt ID:", attempt_id)



from question_selector import selected_questions
score = 0


for question in selected_questions:

    print("\n" + question[2])

    print("A.", question[3])
    print("B.", question[4])
    print("C.", question[5])
    print("D.", question[6])

    while True:
        answer = input("Your answer (A/B/C/D): ").upper()

        if answer in ["A", "B", "C", "D"]:
            break

        print("Please enter A, B, C or D.")

    correct_answer = question[7]

    if answer == correct_answer:

        print("✅ Correct!")
        score += 1
        result = 1

    else:

        print("❌ Incorrect!")
        result = 0

        print("Correct Answer:", correct_answer)
        print("Explanation:", question[8])

        wrong_questions.append(
            (
                question[2],
                answer,
                correct_answer,
                question[8]
            )
        )

    cursor.execute("""
    INSERT INTO user_answers
    (attempt_id, question_id, selected_answer, is_correct)
    VALUES (?, ?, ?, ?)
    """,
    (
        attempt_id,
        question[0],
        answer,
        result
    ))

    conn.commit()


print("\n" + "=" * 30)
print("Interview Completed")
print("Candidate:", username)
print("Final Score:", score, "/10")
print("=" * 30)

print("\nQuestions to Review")

for q in wrong_questions:

    print("\nQuestion:")
    print(q[0])

    print("\nYour Answer:")
    print(q[1])

    print("\nCorrect Answer:")
    print(q[2])

    print("\nExplanation:")
    print(q[3])

    print("\n" + "-" * 30)


wrong_text = ""

for q in wrong_questions:

    wrong_text += f"""
Question: {q[0]}
Your Answer: {q[1]}
Correct Answer: {q[2]}
Explanation: {q[3]}

"""


print("\nCalling AI...")

from ollama_analysis import analyze_interview

report = analyze_interview(
    score,
    wrong_text
)

print("\nAI ANALYSIS")
print("=" * 30)
print(report)

conn.close()