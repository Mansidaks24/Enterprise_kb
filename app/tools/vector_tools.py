from app.retrieval.vector_store import (
    load_documents,
    chunk_documents,
    create_vector_store,
    search_documents,
)

# initialize once
load_documents("data/unstructured")

chunk_documents()

create_vector_store()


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