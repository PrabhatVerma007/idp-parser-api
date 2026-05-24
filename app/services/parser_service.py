from app.parsers.router import parse_document


async def process_document(
    filename,
    file_bytes
):

    result = await parse_document(
        filename,
        file_bytes
    )

    return result