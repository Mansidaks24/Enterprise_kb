# =====================================================
# DEVELOPMENT BENCHMARKS
# =====================================================

development_benchmarks = [

    {
        "query": "average salary",

        "expected_keywords": [
            "average",
            "salary"
        ]
    },

    {
        "query": "highest salary",

        "expected_keywords": [
            "highest",
            "salary"
        ]
    },

    {
        "query": "count employees",

        "expected_keywords": [
            "employees",
            "count"
        ]
    },
]


# =====================================================
# PRODUCTION BENCHMARKS
# =====================================================

production_benchmarks = [

    {
        "query": "average salary in AI department",

        "expected_keywords": [
            "average",
            "salary",
            "AI"
        ]
    },

    {
        "query": "highest salary in Finance department",

        "expected_keywords": [
            "highest",
            "salary",
            "Finance"
        ]
    },

    {
        "query": "enterprise AI policy",

        "expected_keywords": [
            "AI",
            "policy"
        ]
    },

    {
        "query": "healthcare misinformation",

        "expected_keywords": [
            "healthcare",
            "misinformation"
        ]
    },
]