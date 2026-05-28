import os

from app.retrieval.vector_store import (
    load_documents,
    chunk_documents,
    create_vector_store,
    search_documents,
)

BASE_DIR = os.path.dirname(
    os.path.dirname(
        os.path.dirname(__file__)
    )
)

DATA_PATH = os.path.join(
    BASE_DIR,
    "data",
    "unstructured"
)

if not os.path.exists(DATA_PATH):

    os.makedirs(
        DATA_PATH,
        exist_ok=True
    )

    print(
        f"Created missing directory: {DATA_PATH}"
    )

try:

    load_documents(DATA_PATH)

    chunk_documents()

    create_vector_store()

    print(
        "Vector store initialized successfully."
    )

except Exception as e:

    print(
        f"Vector store initialization failed: {e}"
    )

def retrieve_context(query: str):

    results = search_documents(query)

    formatted_results = []

    for result in results:

        formatted_results.append(
            f"""
SOURCE: {result['metadata']['source']}
CHUNK: {result['metadata']['chunk_id']}

CONTENT:
{result['content']}
"""
        )

    return "\n\n".join(formatted_results)