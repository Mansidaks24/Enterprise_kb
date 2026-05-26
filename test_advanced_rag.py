from app.tools.vector_tools import retrieve_context

query = """
Explain healthcare misinformation detection
"""

result = retrieve_context(query)

print("\nRETRIEVED CONTEXT:\n")

print(result)