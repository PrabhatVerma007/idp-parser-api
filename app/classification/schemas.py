from pydantic import BaseModel
from typing import Literal


class DocumentClassification(BaseModel):
    document_type: Literal[
        "invoice",
        "resume",
        "receipt",
        "contract",
        "bank_statement",
        "purchase_order",
        "unknown"
    ]

    confidence: float