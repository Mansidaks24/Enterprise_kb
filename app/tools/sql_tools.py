from sqlalchemy import create_engine, text
import re

engine = create_engine("sqlite:///enterprise.db")


def query_database(query: str):

    with engine.connect() as connection:

        result = connection.execute(text(query))

        rows = result.fetchall()

    # Normalize AVG salary queries
    if "AVG(SALARY)" in query.upper():

        avg_salary = rows[0][0]

        # Detect department-specific queries
        department_match = re.search(
            r"department\s*=\s*'([^']+)'",
            query,
            re.IGNORECASE
        )

        if department_match:

            department = department_match.group(1)

            return f"""
The average salary in the {department} department is ${avg_salary:,.2f}.
"""

        return f"""
The average employee salary across all employees is ${avg_salary:,.2f}.
"""

    return str(rows)