from app.retrieval.hybrid_router import route_query


query1 = "What is the average employee salary?"

query2 = "Explain healthcare misinformation detection"


result1 = route_query(query1)
result2 = route_query(query2)


print("\nSTRUCTURED QUERY RESULT:\n")
print(result1)

print("\n" + "=" * 70)

print("\nUNSTRUCTURED QUERY RESULT:\n")
print(result2)