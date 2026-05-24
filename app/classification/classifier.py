import os
import json

from dotenv import load_dotenv

from langchain_nvidia_ai_endpoints import ChatNVIDIA

from app.classification.prompts import CLASSIFICATION_PROMPT
from app.classification.schemas import DocumentClassification

load_dotenv()

llm = ChatNVIDIA(
    model="meta/llama-3.1-70b-instruct",
    api_key=os.getenv("NVIDIA_API_KEY"),
    temperature=0
)


def classify_document(text: str):

    try:

        prompt = CLASSIFICATION_PROMPT.format(
            text=text[:12000]
        )

        response = llm.invoke(prompt)

        content = response.content

        cleaned = (
            content
            .replace("```json", "")
            .replace("```", "")
            .strip()
        )

        start = cleaned.find("{")
        end = cleaned.rfind("}") + 1

        json_string = cleaned[start:end]

        parsed = json.loads(json_string)

        validated = DocumentClassification(**parsed)

        print("Classification:", validated.dict())

        return validated.dict()

    except Exception as e:

        print("Classification Error:", str(e))

        return {
            "document_type": "unknown",
            "confidence": 0.0
        }