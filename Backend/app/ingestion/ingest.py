import os

from pypdf import PdfReader

from app.database.db import (
    load_csv_to_db
)

from app.retrieval.vector_store import (
    documents,
    document_chunks,
    chunk_metadata,
    chunk_documents,
    create_vector_store,
)

# =====================================================
# INGEST CSV
# =====================================================

def ingest_csv(file_path):

    filename = os.path.basename(
        file_path
    )

    table_name = filename.replace(
        ".csv",
        ""
    )

    load_csv_to_db(
        file_path,
        table_name
    )

    return (
        f"CSV ingested into table: "
        f"{table_name}"
    )

# =====================================================
# INGEST TEXT
# =====================================================

def ingest_text(file_path):

    filename = os.path.basename(
        file_path
    )

    with open(
        file_path,
        "r",
        encoding="utf-8"
    ) as f:

        text = f.read()

    documents.append({

        "filename": filename,

        "content": text
    })

    return (
        f"Text document ingested: "
        f"{filename}"
    )

# =====================================================
# INGEST PDF
# =====================================================

def ingest_pdf(file_path):

    filename = os.path.basename(
        file_path
    )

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

    return (
        f"PDF document ingested: "
        f"{filename}"
    )

# =====================================================
# REBUILD VECTOR STORE
# =====================================================

def rebuild_vector_store():

    document_chunks.clear()

    chunk_metadata.clear()

    chunk_documents()

    create_vector_store()

    return (
        "Vector store rebuilt successfully."
    )

# =====================================================
# MAIN INGEST FUNCTION
# =====================================================

def ingest_file(file_path):

    extension = (
        file_path.split(".")[-1]
        .lower()
    )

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

        return (
            "Unsupported file format."
        )