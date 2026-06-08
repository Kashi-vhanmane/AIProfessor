import ollama


def evaluate_answer(question, answer):

    prompt = f"""
You are a teacher.

Question:
{question}

Student Answer:
{answer}

Provide:

1. Score out of 10
2. Feedback
3. Correct Answer

Keep it simple.
"""

    response = ollama.chat(
        model="llama3",
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ]
    )

    return response["message"]["content"]