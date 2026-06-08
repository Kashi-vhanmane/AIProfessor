import ollama


def teach_topic(topic_name, topic_content):

    prompt = f"""
You are an experienced college professor.

Teach the following topic to a complete beginner.

Topic:
{topic_name}

Reference Notes:
{topic_content}

Return ONLY JSON.

Format:

{{
  "topic":"",
  "simple_explanation":"",
  "real_life_example":"",
  "key_points":[
    "",
    "",
    ""
  ],
  "quiz_question":"",
  "correct_answer":""
}}

Rules:

1. Explain in very simple language.
2. Use a real-world example.
3. Generate at least 3 key points.
4. Generate one quiz question.
5. Generate the correct answer.
6. Do not leave any field empty.
7. Return JSON only.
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