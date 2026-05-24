from io import BytesIO
from docx import Document

async def parse_docx(file_bytes):

    doc = Document(BytesIO(file_bytes))

    full_text = []

    for para in doc.paragraphs:
        full_text.append(para.text)

    return {
        "raw_text": "\n".join(full_text),
        "tables": [],
        "metadata": {
            "parser": "python-docx"
        }
    }