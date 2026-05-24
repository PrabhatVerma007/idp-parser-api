CLASSIFICATION_PROMPT = """
You are an intelligent document classification system.

Classify the document into ONE category only:

- invoice
- resume
- receipt
- contract
- bank_statement
- purchase_order
- unknown

RULES:
- Return ONLY valid JSON
- Do NOT explain
- Do NOT add markdown
- Do NOT add extra text
- Do NOT use ```json
- Confidence must be between 0 and 1

Document Text:
{text}

Expected Output Format:

{{
    "document_type": "invoice",
    "confidence": 0.95
}}
"""