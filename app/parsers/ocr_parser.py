import pytesseract

from pdf2image import convert_from_bytes
from PIL import Image
from io import BytesIO


# OCR FOR PDF
async def run_ocr(file_bytes):

    images = convert_from_bytes(file_bytes)

    text = ""

    for image in images:

        extracted = pytesseract.image_to_string(image)

        text += extracted + "\n"

    return text


# OCR FOR IMAGES
async def parse_image(file_bytes):

    image = Image.open(BytesIO(file_bytes))

    extracted_text = pytesseract.image_to_string(image)

    return {
        "raw_text": extracted_text,

        "tables": [],

        "metadata": {
            "parser": "tesseract-image-ocr"
        }
    }