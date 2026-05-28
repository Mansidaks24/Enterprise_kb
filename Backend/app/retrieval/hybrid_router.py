from app.agents.router import classify_query

from app.tools.sql_tools import query_database
from app.tools.vector_tools import retrieve_context


def route_query(user_query: str):

    query_type = classify_query(user_query)

    if query_type == "structured":

        # temporary SQL mapping
        
        sql_query = """
        SELECT AVG(salary)
        FROM company_data
        """

        result = query_database(sql_query)

        return {
            "type": "structured",
            "result": result,
        }

    else:

        result = retrieve_context(user_query)

        return {
            "type": "unstructured",
            "result": result,
        }