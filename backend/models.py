from pydantic import BaseModel


class TopicRequest(BaseModel):
    topic_name: str
    topic_content: str


class QuestionRequest(BaseModel):
    question: str


class EvaluationRequest(BaseModel):
    question: str
    student_answer: str