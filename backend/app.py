import json

from fastapi import FastAPI, UploadFile, File, HTTPException
import os

from document_reader import extract_text
from ai_teacher import teach_notes
from models import (
    TopicRequest,
    QuestionRequest,
    EvaluationRequest
)

from topic_teacher import teach_topic
from ask_teacher import ask_teacher
from evaluate_teacher import evaluate_answer

from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()
COURSE_FOLDER = "generated_courses"

@app.get("/topic/{course_name}/{topic_name}")
def get_topic(course_name: str, topic_name: str):

    # build correct file path
    file_path = os.path.join(
        COURSE_FOLDER,
        course_name,
        f"{topic_name}.json"
    )

    if not os.path.exists(file_path):
        return {
            "success": False,
            "message": "Topic file not found",
            "file_path": file_path
        }

    with open(file_path, "r", encoding="utf-8") as f:
        data = json.load(f)

    return {
        "success": True,
        "data": data
    }

@app.get("/courses")
def get_courses():
    courses = []

    if not os.path.exists(COURSE_FOLDER):
        return courses

    for folder in os.listdir(COURSE_FOLDER):

        course_json = os.path.join(
            COURSE_FOLDER,
            folder,
            "course.json"
        )

        if os.path.exists(course_json):

            with open(course_json, "r", encoding="utf-8") as f:
                course = json.load(f)

                courses.append({
                    "course_name": course.get("course_name", folder),
                    "topics": [
                        t["topic"] for t in course.get("topics", [])
                    ]
                })

    return courses
app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:3000"
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

UPLOAD_FOLDER = "uploads"

os.makedirs(UPLOAD_FOLDER, exist_ok=True)


@app.get("/")
def home():
    return {
        "message": "AI Professor API Running"
    }




@app.post("/teach")
async def teach(file: UploadFile = File(...)):

    try:

        allowed_extensions = [
            ".pdf",
            ".docx",
            ".pptx",
            ".txt",
            ".md"
        ]

        extension = os.path.splitext(
            file.filename
        )[1].lower()

        if extension not in allowed_extensions:

            return {
                "success": False,
                "message":
                f"Unsupported file format {extension}"
            }

        file_path = os.path.join(
            UPLOAD_FOLDER,
            file.filename
        )

        with open(file_path, "wb") as f:

            content = await file.read()

            if len(content) == 0:

                return {
                    "success": False,
                    "message":
                    "Uploaded file is empty."
                }

            f.write(content)

        notes = extract_text(file_path)

        if not notes.strip():

            return {
                "success": False,
                "message":
                "No text found in document."
            }
        teaching_content = teach_notes(notes)

        return {
    "success": True,
    "filename": file.filename,
    "characters": len(notes),
    "course": teaching_content
}

        

    except Exception as e:

        return {
            "success": False,
            "message": str(e)
        }
    

@app.post("/teach-topic")
async def teach_selected_topic(
    request: TopicRequest
):

    try:

        result = teach_topic(
            request.topic_name,
            request.topic_content
        )

        return {
            "success": True,
            "topic": request.topic_name,
            "teaching_content": result
        }

    except Exception as e:

        return {
            "success": False,
            "message": str(e)
        }
    
@app.post("/ask")
async def ask_question(
    request: QuestionRequest
):

    try:

        answer = ask_teacher(
            request.question
        )

        return {
            "success": True,
            "answer": answer
        }

    except Exception as e:

        return {
            "success": False,
            "message": str(e)
        }

@app.post("/evaluate")
async def evaluate_student_answer(
    request: EvaluationRequest
):

    try:

        result = evaluate_answer(
            request.question,
            request.student_answer
        )

        return {
            "success": True,
            "evaluation": result
        }

    except Exception as e:

        return {
            "success": False,
            "message": str(e)
        }