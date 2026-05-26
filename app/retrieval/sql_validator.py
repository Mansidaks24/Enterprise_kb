FORBIDDEN_KEYWORDS = [
    "DROP",
    "DELETE",
    "UPDATE",
    "INSERT",
    "ALTER",
]


def validate_sql(sql_query: str):

    upper_query = sql_query.upper()

    for keyword in FORBIDDEN_KEYWORDS:

        if keyword in upper_query:

            return False

    return True