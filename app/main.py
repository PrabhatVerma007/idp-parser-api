from fastapi import FastAPI, UploadFile, File
from app.parsers.router import parse_document

app = FastAPI()

@app.get("/")
async def home():
    return {"message": "IDP Parser Running"}

@app.post("/parse")
async def parse(file: UploadFile = File(...)):

    contents = await file.read()

    result = await parse_document(
        file.filename,
        contents
    )

    return result