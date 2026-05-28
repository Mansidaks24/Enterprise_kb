import os
import pandas as pd

from pypdf import PdfReader

from app.database.db import load_csv_to_db

from app.retrieval.vector_store import (
    documents,
    document_chunks,
    chunk_metadata,
    load_documents,
    chunk_documents,
    create_vector_store,
)


UNSTRUCTURED_FOLDER = "data/unstructured"


def ingest_csv(file_path):

    filename = os.path.basename(file_path)

    table_name = filename.replace(".csv", "")

    load_csv_to_db(file_path, table_name)

    return f"CSV ingested into table: {table_name}"


def ingest_text(file_path):

    filename = os.path.basename(file_path)

    with open(file_path, "r", encoding="utf-8") as f:

        text = f.read()

    documents.append({
        "filename": filename,
        "content": text
    })

    return f"Text document ingested: {filename}"


def ingest_pdf(file_path):

    filename = os.path.basename(file_path)

    reader = PdfReader(file_path)

    text = ""

    for page in reader.pages:

        extracted = page.extract_text()

        if extracted:

            text += extracted + "\n"

    documents.append({
        "filename": filename,
        "content": text
    })

    return f"PDF document ingested: {filename}"


def rebuild_vector_store():

    # clear old chunks
    document_chunks.clear()
    chunk_metadata.clear()

    chunk_documents()

    create_vector_store()

    return "Vector store rebuilt successfully."


def ingest_file(file_path):

    extension = file_path.split(".")[-1].lower()

    if extension == "csv":

        return ingest_csv(file_path)

    elif extension == "txt":

        result = ingest_text(file_path)

        rebuild_vector_store()

        return result

    elif extension == "pdf":

        result = ingest_pdf(file_path)

        rebuild_vector_store()

        return result

    else:

        return "Unsupported file format."