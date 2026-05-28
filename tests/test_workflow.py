import pytest

from app.core.query_pipeline import (
    run_enterprise_query_stream
)


# =====================================================
# MULTI-AGENT WORKFLOW TEST
# =====================================================

@pytest.mark.asyncio
async def test_multi_agent_workflow():

    final_result = None

    async for result in (
        run_enterprise_query_stream(
            "average salary"
        )
    ):

        final_result = result

    assert final_result is not None

    assert "workflow" in final_result

    assert len(
        final_result["workflow"]
    ) > 0

    assert "final_response" in final_result


# =====================================================
# VALIDATION TEST
# =====================================================

@pytest.mark.asyncio
async def test_validation():

    final_result = None

    async for result in (
        run_enterprise_query_stream(
            "highest salary"
        )
    ):

        final_result = result

    validation = final_result[
        "validation"
    ]

    assert (
        validation["confidence_score"]
        >= 50
    )


# =====================================================
# CONSENSUS TEST
# =====================================================

@pytest.mark.asyncio
async def test_consensus():

    final_result = None

    async for result in (
        run_enterprise_query_stream(
            "average salary"
        )
    ):

        final_result = result

    consensus = final_result[
        "consensus"
    ]

    assert (
        "consensus_confidence"
        in consensus
    )