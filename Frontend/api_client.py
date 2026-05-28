import requests
BASE_URL = "http://127.0.0.1:8000"


# =====================================================
# QUERY API
# =====================================================

def run_query(query):

    try:

        response = requests.post(
            f"{BASE_URL}/query",
            json={"query": query}
        )

        return response.json()

    except Exception as e:

        return {
            "error": str(e)
        }

# =====================================================
# BENCHMARK API
# =====================================================

def run_benchmarks():

    try:

        response = requests.get(
            f"{BASE_URL}/benchmarks"
        )

        return response.json()

    except Exception as e:

        return {
            "error": str(e)
        }

# =====================================================
# HISTORY API
# =====================================================

def get_history():

    try:

        response = requests.get(
            f"{BASE_URL}/history"
        )

        if response.status_code != 200:

            return []

        try:

            return response.json()

        except Exception:

            return []

    except Exception as e:

        print(
            f"History API Error: {e}"
        )

        return []