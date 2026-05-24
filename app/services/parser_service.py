from app.parsers.router import parse_document

from app.classification.classifier import classify_document


async def process_document(
    filename,
    file_bytes
):

    # STEP 1 — Parse document
    parsed_document = await parse_document(
        filename,
        file_bytes
    )


    # STEP 2 — Extract raw text
    raw_text = parsed_document.get(
        "raw_text",
        ""
    )

    # STEP 3 — Classify document
    classification_result = classify_document(
        raw_text
    )

    # STEP 4 — Combine final output
    final_result = {
        "document": parsed_document,

        "classification": classification_result
    }

    return final_result