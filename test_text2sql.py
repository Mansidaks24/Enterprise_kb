import asyncio

from app.retrieval.text2sql import generate_sql


async def main():

    query = """
What is the average salary in the AI department?
"""

    sql = await generate_sql(query)

    print("\nGENERATED SQL:\n")

    print(sql)


asyncio.run(main())