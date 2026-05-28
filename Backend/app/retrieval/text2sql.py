from autogen_core.models import UserMessage

from app.core.model_client import (
    model_client
)

from app.database.schema_manager import (
    get_database_schema
)

# =====================================================
# GENERATE SQL
# =====================================================

async def generate_sql(user_query: str):

    # =================================================
    # DYNAMIC DATABASE SCHEMA
    # =================================================

    schema = get_database_schema()

    # =================================================
    # PROMPT
    # =================================================

    prompt = f"""
You are an enterprise Text2SQL system.

DATABASE SCHEMA:

{schema}

STRICT RULES:

- ONLY use tables from schema
- NEVER invent tables
- NEVER invent columns
- ONLY generate SQL
- NO explanations
- NO markdown
- Use valid SQLite syntax

EXAMPLES:

User Query:
count employees

SQL:
SELECT COUNT(*) FROM employees;

User Query:
highest salary

SQL:
SELECT MAX(salary) FROM employees;

User Query:
average salary

SQL:
SELECT AVG(salary) FROM employees;

Now generate SQL for:

User Query:
{user_query}
"""

    # =================================================
    # MODEL CALL
    # =================================================

    response = await model_client.create(

        messages=[

            UserMessage(

                content=prompt,

                source="user"
            )
        ]
    )

    sql_query = response.content.strip()

    return sql_query