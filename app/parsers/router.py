import os

from app.parsers.pdf_parser import parse_pdf
from app.parsers.docx_parser import parse_docx
from app.parsers.excel_parser import parse_excel
from app.parsers.ocr_parser import parse_image

from app.utils.logger import logger


SUPPORTED_MIME_TYPES = {

    ".pdf": "application/pdf",

    ".docx":
        "application/vnd.openxmlformats-officedocument.wordprocessingml.document",

    ".xlsx":
        "application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",

    ".png": "image/png",

    ".jpg": "image/jpeg",

    ".jpeg": "image/jpeg"
}


async def parse_document(
    filename,
    file_bytes
):

    extension = os.path.splitext(
        filename
    )[1].lower()

    logger.info(
        f"Routing File: {filename}"
    )

    try:

        if extension == ".pdf":

            return await parse_pdf(
                file_bytes
            )

        elif extension == ".docx":

            return await parse_docx(
                file_bytes
            )

        elif extension == ".xlsx":

            return await parse_excel(
                file_bytes
            )

        elif extension in [
            ".png",
            ".jpg",
            ".jpeg"
        ]:

            return await parse_image(
                file_bytes
            )

        logger.error(
            f"Unsupported File Type: {extension}"
        )

        return {
            "error":
                f"Unsupported file type: {extension}"
        }

    except Exception as e:

        logger.error(
            f"Parser Failure: {str(e)}"
        )

        return {

            "error": str(e),

            "metadata": {
                "failed_file": filename,
                "parser": extension
            }
        }