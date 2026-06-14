import ollama

def analyze_interview(score, wrong_questions):

    prompt = f"""
You are an interview coach.

Candidate Score: {score}/10

Wrong Questions:

{wrong_questions}

Provide:

1. Interview Readiness Score (out of 10)
2. Strengths
3. Weaknesses
4. Topics to Revise
5. Short Study Plan
6. Motivational Conclusion
"""

    response = ollama.chat(
        model="llama3.2",
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ]
    )

    return response["message"]["content"]