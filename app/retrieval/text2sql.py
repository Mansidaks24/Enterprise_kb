from autogen_core.models import UserMessage

from app.core.model_client import model_client
from app.database.schema import DATABASE_SCHEMA


async def generate_sql(user_query: str):

    prompt = f"""
You are an enterprise Text2SQL system.

Database Schema:
{DATABASE_SCHEMA}

Convert the following natural language query into SQL.

Rules:
- ONLY generate SQL
- No explanation
- No markdown
- Use valid SQLite syntax

User Query:
{user_query}
"""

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