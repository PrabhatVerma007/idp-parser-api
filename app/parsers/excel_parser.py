from io import BytesIO
import openpyxl

async def parse_excel(file_bytes):

    workbook = openpyxl.load_workbook(
        BytesIO(file_bytes)
    )

    combined_text = ""
    tables = []

    for sheet in workbook.sheetnames:

        ws = workbook[sheet]

        rows = []

        for row in ws.iter_rows(values_only=True):

            row_data = list(row)

            rows.append(row_data)

            combined_text += " ".join(
                [str(cell) for cell in row_data if cell]
            )

        tables.append({
            "sheet_name": sheet,
            "data": rows
        })

    return {
        "raw_text": combined_text,
        "tables": tables,
        "metadata": {
            "parser": "openpyxl"
        }
    }