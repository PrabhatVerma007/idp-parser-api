from fastapi import FastAPI, Request

from app.parsers.router import parse_document

app = FastAPI()


@app.post("/parse")
async def parse(request: Request):

    form = await request.form()

    uploaded_file = form.get("file")

    if not uploaded_file:
        return {
            "error": "No file uploaded"
        }

    file_bytes = await uploaded_file.read()

    result = await parse_document(
        uploaded_file.filename,
        file_bytes
    )

    return result