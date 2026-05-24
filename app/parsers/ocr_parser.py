import pytesseract

from PIL import Image

from io import BytesIO

from app.utils.logger import logger


async def parse_image(
    file_bytes
):

    try:

        image = Image.open(
            BytesIO(file_bytes)
        )

        extracted_text = (
            pytesseract.image_to_string(
                image
            )
        )

        logger.info(
            "OCR Extraction Success"
        )

        return {

            "raw_text":
                extracted_text,

            "tables": [],

            "metadata": {
                "parser": "tesseract-ocr"
            }
        }

    except Exception as e:

        logger.error(
            f"OCR Failure: {str(e)}"
        )

        raise e