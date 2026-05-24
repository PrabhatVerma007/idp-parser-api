import pdfplumber
from io import BytesIO

from .ocr_parser import parse_image


async def parse_pdf(file_bytes):

    text = ""
    ocr_used = False

    with pdfplumber.open(BytesIO(file_bytes)) as pdf:

        total_pages = len(pdf.pages)

        for page in pdf.pages:

            try:
                extracted = page.extract_text()

                if extracted:
                    text += extracted + "\n"

            except Exception as e:

                print(f"Page extraction failed: {e}")

    # OCR FALLBACK
    if not text.strip():

        print("No text found. Running OCR...")

        text = await run_ocr(file_bytes)

        ocr_used = True

    return {
        "raw_text": text,

        "tables": [],

        "metadata": {
            "parser": "pdfplumber",
            "ocr_used": ocr_used,
            "page_count": total_pages
        }
    }