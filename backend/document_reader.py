import os
from pypdf import PdfReader
from docx import Document
from pptx import Presentation


def extract_pdf(file_path):
    text = ""

    reader = PdfReader(file_path)

    for page in reader.pages:
        page_text = page.extract_text()
        if page_text:
            text += page_text + "\n"

    return text


def extract_docx(file_path):
    text = ""

    doc = Document(file_path)

    for para in doc.paragraphs:
        text += para.text + "\n"

    return text


def extract_pptx(file_path):
    text = ""
    print("\n===== PPT CONTENT =====\n")
    print(text[:3000])
    print("\n=======================\n")

    prs = Presentation(file_path)

    for slide in prs.slides:

        for shape in slide.shapes:

            if hasattr(shape, "text"):
                text += shape.text + "\n"

    return text


def extract_txt(file_path):

    with open(
        file_path,
        "r",
        encoding="utf-8",
        errors="ignore"
    ) as file:

        return file.read()


def extract_text(file_path):

    extension = os.path.splitext(
        file_path
    )[1].lower()

    try:

        if extension == ".pdf":
            return extract_pdf(file_path)

        elif extension == ".docx":
            return extract_docx(file_path)

        elif extension == ".pptx":
            return extract_pptx(file_path)

        elif extension == ".txt":
            return extract_txt(file_path)

        elif extension == ".md":
            return extract_txt(file_path)

        else:
            raise Exception(
                f"Unsupported file format: {extension}"
            )

    except Exception as e:

        raise Exception(
            f"Document Extraction Error: {str(e)}"
        )