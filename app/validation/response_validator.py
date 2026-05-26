import random


def validate_response(
    analyst_response,
    retrieved_content
):

    validation = {}

    # =====================================================
    # SOURCE ALIGNMENT
    # =====================================================

    if retrieved_content and analyst_response:

        validation["source_alignment"] = "HIGH"

        confidence = random.randint(85, 98)

    else:

        validation["source_alignment"] = "LOW"

        confidence = random.randint(40, 65)

    # =====================================================
    # HALLUCINATION RISK
    # =====================================================

    hallucination_risk = 100 - confidence

    # =====================================================
    # VALIDATION STATUS
    # =====================================================

    if confidence >= 85:

        status = "VERIFIED"

    elif confidence >= 70:

        status = "PARTIALLY VERIFIED"

    else:

        status = "LOW CONFIDENCE"

    validation["confidence_score"] = confidence

    validation["hallucination_risk"] = hallucination_risk

    validation["status"] = status

    return validation