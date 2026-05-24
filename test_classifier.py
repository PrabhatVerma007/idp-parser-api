from app.classification.classifier import classify_document

sample_text = """
INVOICE

Invoice Number: INV-1001
Customer: ABC Technologies
Total Amount: $1200
"""

result = classify_document(sample_text)

print(result)