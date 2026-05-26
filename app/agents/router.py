def classify_query(query: str):

    structured_keywords = [
        "average",
        "count",
        "sum",
        "salary",
        "employee",
        "department",
        "database",
    ]

    query_lower = query.lower()

    for keyword in structured_keywords:

        if keyword in query_lower:
            return "structured"

    return "unstructured"