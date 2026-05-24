from fastapi import FastAPI
from pydantic import BaseModel

import base64
import json

from app.services.parser_service import (
    process_document
)

from app.utils.s3_uploader import (
    upload_file_bytes
)

from app.utils.helpers import (
    generate_document_id,
    current_timestamp
)

from app.utils.logger import logger

app = FastAPI()

MAX_FILE_SIZE = 20 * 1024 * 1024


class FilePayload(BaseModel):

    file_name: str
    content_type: str
    file_base64: str

    subject: str
    sender: str
    body: str
    timestamp: str


@app.get("/")
async def home():

    return {
        "message": "IDP Parser Running"
    }


@app.post("/parse")
async def parse(payload: FilePayload):

    try:

        # GENERATE DOCUMENT ID
        document_id = generate_document_id()

        logger.info(
            f"Document Received: {document_id}"
        )

        # SAFE FILENAME
        safe_filename = (
            payload.file_name
            .replace(" ", "_")
        )

        # BASE64 DECODE
        file_bytes = base64.b64decode(
            payload.file_base64
        )

        # FILE SIZE VALIDATION
        if len(file_bytes) > MAX_FILE_SIZE:

            logger.error(
                f"File Too Large: {safe_filename}"
            )

            return {
                "error":
                    "File exceeds 20MB limit"
            }

        # STORE ORIGINAL FILE
        upload_file_bytes(
            file_bytes,

            f"raw-files/{safe_filename}_{document_id}",

            payload.content_type
        )

        # PROCESS DOCUMENT
        result = await process_document(
            payload.file_name,
            file_bytes
        )

        # HANDLE FAILED FILES
        if "error" in result:

            upload_file_bytes(
                file_bytes,

                f"failed/{safe_filename}_{document_id}",

                payload.content_type
            )

            logger.error(
                f"Parsing Failed: {safe_filename}"
            )

            return result

        # EXTRACT DOCUMENT DATA
        document_data = result["document"]

        # EXTRACT CLASSIFICATION DATA
        classification_data = result["classification"]

        # STORE PARSED TEXT
        parsed_text_bytes = (
            document_data["raw_text"]
            .encode("utf-8")
        )

        upload_file_bytes(
            parsed_text_bytes,

            f"parsed-text/{safe_filename}_{document_id}.txt",

            "text/plain"
        )

        # METADATA OBJECT
        metadata_json = {

            "document_id":
                document_id,

            "filename":
                payload.file_name,

            "safe_filename":
                safe_filename,

            "timestamp":
                current_timestamp(),

            "parser":
                document_data["metadata"].get(
                    "parser",
                    ""
                ),

            "status":
                "success"
        }

        # FINAL JSON OUTPUT
        json_output = {

            "document_id":
                document_id,

            "email": {

                "subject":
                    payload.subject,

                "sender":
                    payload.sender,

                "body":
                    payload.body,

                "timestamp":
                    payload.timestamp
            },

            "document":
                document_data,

            "classification":
                classification_data,

            "metadata":
                metadata_json
        }

        # CONVERT JSON TO BYTES
        json_bytes = json.dumps(
            json_output,
            indent=2
        ).encode("utf-8")

        # STORE FINAL JSON
        upload_file_bytes(
            json_bytes,

            f"json-output/{safe_filename}_{document_id}.json",

            "application/json"
        )

        # STORE LOG JSON
        log_bytes = json.dumps(
            metadata_json,
            indent=2
        ).encode("utf-8")

        upload_file_bytes(
            log_bytes,

            f"logs/{safe_filename}_{document_id}.json",

            "application/json"
        )

        logger.info(
            f"Document Processed Successfully: {document_id}"
        )

        return json_output

    except Exception as e:

        logger.error(
            f"API Failure: {str(e)}"
        )

        return {
            "error": str(e)
        }