from app.retrieval.vector_store import (
    load_documents,
    create_vector_store,
    search_documents,
)

load_documents("data/unstructured")

create_vector_store()

results = search_documents(
    "How is AI used in healthcare misinformation?"
)

print("\nRETRIEVED DOCUMENTS:\n")

for r in results:
    print(r)
    print("\n------------------\n")