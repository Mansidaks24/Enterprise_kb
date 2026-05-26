from app.ingestion.doc_ingestion import ingest_file


result1 = ingest_file(
    "data/unstructured/healthcare.txt"
)

result2 = ingest_file(
    "data/structured/employees.csv"
)

print("\nINGESTION RESULTS:\n")

print(result1)
print(result2)