def calculate_consensus(messages):

    agreement_score = 0

    contradiction_score = 0

    analyst_messages = [
        m.content.lower()
        for m in messages
        if hasattr(m, "source")
        and "Analyst" in m.source
    ]

    for msg in analyst_messages:

        if "supported" in msg:
            agreement_score += 1

        if "unsupported" in msg:
            contradiction_score += 1

    total = agreement_score + contradiction_score

    if total == 0:
        confidence = 50
    else:
        confidence = (
            agreement_score / total
        ) * 100

    return {
        "agreement_score": agreement_score,
        "contradiction_score": contradiction_score,
        "consensus_confidence": round(confidence, 2)
    }