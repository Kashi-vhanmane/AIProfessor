import ollama
import json
import re


def teach_topic(topic_name, topic_content):

    prompt = f"""
You are an experienced college professor.

Teach the following topic in a very practical and beginner-friendly way.

Return ONLY valid JSON.

Format:

{{
  "topic":"",
  "explanation":"",
  "real_life_example":"",
  "step_by_step_learning":[
    "",
    "",
    "",
    "",
    ""
  ],
  "code_example":"",
  "key_points":[
    "",
    "",
    ""
  ],
  "common_mistake":"",
  "quiz_question":"",
  "correct_answer":""
}}

Rules:

1. Explanation must contain 5-8 sentences.
2. Use very simple language.
3. Use real-life examples.
4. Generate at least 5 learning steps.
5. Generate code examples for programming topics.
6. Generate 3-5 key points.
7. Generate one common mistake.
8. Generate one quiz question.
9. Generate the correct answer.
10. Never leave fields empty.
11. Return JSON only.
12. No markdown.
13. No code blocks.

Topic:
{topic_name}

Reference Notes:
{topic_content}
"""

    try:

        response = ollama.chat(
            model="llama3",
            options={
                "temperature": 0
            },
            messages=[
                {
                    "role": "user",
                    "content": prompt
                }
            ]
        )

        content = response["message"]["content"]

        content = content.replace("```json", "")
        content = content.replace("```", "")
        content = content.strip()

        match = re.search(
            r"\{.*\}",
            content,
            re.DOTALL
        )

        if match:
            content = match.group()

        return json.loads(content)

    except Exception as e:

        print("TOPIC ERROR:", str(e))

        return {
            "topic": topic_name,
            "explanation": str(e),
            "real_life_example": "Unable to generate example.",
            "step_by_step_learning": [
                "Generation failed"
            ],
            "code_example": "",
            "key_points": [
                "Generation failed"
            ],
            "common_mistake": "Generation failed",
            "quiz_question": "No quiz generated",
            "correct_answer": ""
        }