from sqlalchemy import text

from app.database.db import engine

# =====================================================
# BLOCKED SQL KEYWORDS
# =====================================================

BLOCKED_KEYWORDS = [

    "DROP",
    "DELETE",
    "UPDATE",
    "INSERT",
    "ALTER",
    "TRUNCATE",
    "CREATE",
    "REPLACE"
]

# =====================================================
# VALIDATE SQL
# =====================================================

def validate_sql(query: str):

    query_upper = query.upper()

    # only SELECT queries allowed
    if not query_upper.strip().startswith(
        "SELECT"
    ):

        return False

    # block dangerous keywords
    for keyword in BLOCKED_KEYWORDS:

        if keyword in query_upper:

            return False

    return True

# =====================================================
# QUERY DATABASE
# =====================================================

def query_database(query: str):

    try:

        # =============================================
        # SQL VALIDATION
        # =============================================

        is_safe = validate_sql(query)

        if not is_safe:

            return {
                "success": False,
                "error": (
                    "Unsafe SQL query blocked."
                )
            }

        # =============================================
        # EXECUTE QUERY
        # =============================================

        with engine.connect() as connection:

            result = connection.execute(
                text(query)
            )

            rows = result.fetchall()

            columns = result.keys()

        # =============================================
        # EMPTY RESULTS
        # =============================================

        if not rows:

            return "No data found."

        # =============================================
        # SINGLE VALUE
        # =============================================

        if len(rows) == 1 and len(columns) == 1:

            return f"""
Result: {rows[0][0]}
"""

        # =============================================
        # TABLE FORMAT
        # =============================================

        output = ""

        output += (
            " | ".join(columns)
        )

        output += "\n"

        output += "-" * 60

        output += "\n"

        for row in rows:

            output += (

                " | ".join(

                    str(item)

                    for item in row
                )
            )

            output += "\n"

        return output

    except Exception as e:

        return {

            "success": False,

            "error": str(e)
        }