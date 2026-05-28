from app.tools.sql_tools import query_database

result = query_database(
    "SELECT AVG(salary) FROM employees"
)

print(result)