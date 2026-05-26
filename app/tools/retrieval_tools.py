from app.tools.vector_tools import retrieve_context
from app.tools.sql_tools import query_database

from app.retrieval.text2sql import generate_sql
from app.retrieval.sql_validator import validate_sql

import asyncio


def retrieve_rag_context(query: str):

    return retrieve_context(query)


def retrieve_sql_context(query: str):

    sql_query = asyncio.run(
        generate_sql(query)
    )

    print("\nGENERATED SQL:\n")
    print(sql_query)

    is_valid = validate_sql(sql_query)

    if not is_valid:

        return "Unsafe SQL query detected."

    result = query_database(sql_query)

    return result