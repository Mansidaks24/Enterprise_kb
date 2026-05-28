from fastapi import (
    FastAPI,
    UploadFile,
    File
)

from pydantic import BaseModel

import os

from app.core.query_pipeline import (
    run_enterprise_query_stream
)

from app.memory.memory_manager import (
    load_conversation_history
)

from app.benchmarking.benchmark_runner import (
    BenchmarkRunner
)

from app.benchmarking.benchmark_metrics import (
    summarize_benchmarks
)

from app.ingestion.ingest import (
    ingest_file
)

# =========================================================
# FASTAPI APP
# =========================================================

app = FastAPI(

    title="Enterprise Knowledge Base API",

    version="1.0.0"
)

# =========================================================
# UPLOAD FOLDER
# =========================================================

UPLOAD_FOLDER = "uploads"

os.makedirs(
    UPLOAD_FOLDER,
    exist_ok=True
)

# =========================================================
# REQUEST MODEL
# =========================================================

class QueryRequest(BaseModel):

    query: str

# =========================================================
# ROOT ENDPOINT
# =========================================================

@app.get("/")
async def root():

    return {

        "message":
        "Enterprise Knowledge Base API Running"
    }

# =========================================================
# HEALTH CHECK
# =========================================================

@app.get("/health")
async def health():

    return {

        "status": "healthy"
    }

# =========================================================
# ENTERPRISE QUERY API
# =========================================================

@app.post("/query")
async def run_query(request: QueryRequest):

    final_result = None

    try:

        async for result in (
            run_enterprise_query_stream(
                request.query
            )
        ):

            final_result = result

        if final_result is None:

            return {

                "workflow": [],

                "generated_sql": "",

                "retrieved_chunks": [],

                "final_response":
                "No response generated.",

                "validation": {},

                "metrics": {},

                "performance_report": {},

                "cost_report": {},
            }

        return final_result

    except Exception as e:

        return {

            "error": str(e),

            "workflow": [],

            "generated_sql": "",

            "retrieved_chunks": [],

            "final_response":
            "Enterprise query failed.",

            "validation": {},

            "metrics": {},

            "performance_report": {},

            "cost_report": {},
        }

# =========================================================
# FILE UPLOAD API
# =========================================================

@app.post("/upload")

async def upload_file(

    file: UploadFile = File(...)
):

    try:

        # =============================================
        # SAVE FILE
        # =============================================

        file_path = os.path.join(
            UPLOAD_FOLDER,
            file.filename
        )

        with open(file_path, "wb") as f:

            f.write(
                await file.read()
            )

        # =============================================
        # INGEST FILE
        # =============================================

        result = ingest_file(
            file_path
        )

        return {

            "status": "success",

            "filename": file.filename,

            "message": result
        }

    except Exception as e:

        return {

            "status": "error",

            "error": str(e)
        }

# =========================================================
# CONVERSATION HISTORY
# =========================================================

@app.get("/history")
async def history():

    try:

        history = load_conversation_history(
            "enterprise_user"
        )

        if history is None:

            return []

        return history

    except Exception as e:

        print(
            f"History API Error: {e}"
        )

        return []

# =========================================================
# BENCHMARK API
# =========================================================

@app.get("/benchmarks")
async def benchmarks():

    try:

        runner = BenchmarkRunner()

        reports = await runner.run_benchmarks()

        summary = summarize_benchmarks(
            reports
        )

        return {

            "summary": summary,

            "reports": reports
        }

    except Exception as e:

        return {

            "summary": {},

            "reports": [],

            "error": str(e)
        }

# =========================================================
# STARTUP EVENT
# =========================================================

@app.on_event("startup")
async def startup_event():

    print(
        "Enterprise Knowledge Base API Started"
    )

# =========================================================
# SHUTDOWN EVENT
# =========================================================

@app.on_event("shutdown")
async def shutdown_event():

    print(
        "Enterprise Knowledge Base API Stopped"
    )