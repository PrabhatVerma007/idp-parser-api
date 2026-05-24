import os

from .pdf_parser import parse_pdf
from .docx_parser import parse_docx
from .excel_parser import parse_excel
from .ocr_parser import parse_image


async def parse_document(filename, file_bytes):

    extension = os.path.splitext(filename)[1].lower()

    if extension == ".pdf":
        return await parse_pdf(file_bytes)

    elif extension == ".docx":
        return await parse_docx(file_bytes)

    elif extension == ".xlsx":
        return await parse_excel(file_bytes)

    elif extension in [".png", ".jpg", ".jpeg"]:
        return await parse_image(file_bytes)

    return {
        "error": f"Unsupported file type: {extension}"
    }