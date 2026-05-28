from app.agents.router import classify_query

q1 = "What is the average employee salary?"
q2 = "Explain AI misinformation in healthcare"

print(classify_query(q1))
print(classify_query(q2))