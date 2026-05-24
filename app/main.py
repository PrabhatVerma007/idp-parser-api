from fastapi import FastAPI
from pydantic import BaseModel

import base64

from app.parsers.router import parse_document

app = FastAPI()


class FilePayload(BaseModel):

    file_name: str
    content_type: str
    file_base64: str


@app.post("/parse")
async def parse(payload: FilePayload):

    file_bytes = base64.b64decode(
        payload.file_base64
    )

    result = await parse_document(
        payload.file_name,
        file_bytes
    )

    return result