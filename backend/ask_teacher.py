import ollama


def ask_teacher(question):

    prompt = f"""
You are an expert professor.

Answer the student's question in simple language.

Question:
{question}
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