from sentence_transformers import SentenceTransformer

from langchain_text_splitters import RecursiveCharacterTextSplitter

import faiss
import numpy as np
import os


model = SentenceTransformer("all-MiniLM-L6-v2")

documents = []
document_chunks = []
chunk_metadata = []

index = None


def load_documents(folder_path):

    global documents

    for filename in os.listdir(folder_path):

        if filename.endswith(".txt"):

            filepath = os.path.join(folder_path, filename)

            with open(filepath, "r", encoding="utf-8") as f:

                text = f.read()

                documents.append({
                    "filename": filename,
                    "content": text
                })


def chunk_documents():

    global document_chunks
    global chunk_metadata

    splitter = RecursiveCharacterTextSplitter(
        chunk_size=300,
        chunk_overlap=50
    )

    for doc in documents:

        chunks = splitter.split_text(doc["content"])

        for i, chunk in enumerate(chunks):

            document_chunks.append(chunk)

            chunk_metadata.append({
                "source": doc["filename"],
                "chunk_id": i
            })


def create_vector_store():

    global index

    embeddings = model.encode(document_chunks)

    dimension = embeddings.shape[1]

    index = faiss.IndexFlatL2(dimension)

    index.add(np.array(embeddings))


def search_documents(query, top_k=3):

    query_embedding = model.encode([query])

    distances, indices = index.search(
        np.array(query_embedding),
        top_k
    )

    results = []

    for idx in indices[0]:

        results.append({
            "content": document_chunks[idx],
            "metadata": chunk_metadata[idx]
        })

    return results