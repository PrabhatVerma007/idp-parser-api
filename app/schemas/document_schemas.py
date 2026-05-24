from pydantic import BaseModel
from typing import List, Dict, Any


class ParsedDocumentSchema(BaseModel):

    raw_text: str

    tables: List = []

    metadata: Dict[str, Any] = {}