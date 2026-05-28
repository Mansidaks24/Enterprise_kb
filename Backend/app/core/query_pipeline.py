from app.core.team import create_team

from app.monitoring.performance_tracker import (
    PerformanceTracker,
)

from app.core.consensus_engine import (
    calculate_consensus
)

from app.monitoring.cost_tracker import (
    CostTracker,
)

from app.memory.memory_manager import (
    save_conversation,
)

from app.validation.response_validator import (
    validate_response,
)

from app.monitoring.metrics import (
    generate_agent_metrics,
)


# =====================================================
# MAIN ENTERPRISE QUERY PIPELINE
# =====================================================

async def run_enterprise_query_stream(
    user_query: str
):

    # =================================================
    # CREATE TEAM
    # =================================================

    team = create_team()

    # =================================================
    # TRACKERS
    # =================================================

    tracker = PerformanceTracker()

    cost_tracker = CostTracker()

    # =================================================
    # PIPELINE VARIABLES
    # =================================================

    workflow = []

    generated_sql = None

    retrieved_chunks = []

    final_response = ""

    analyst_response = ""

    consensus = {}

    validation = {}

    performance_report = {}

    cost_report = {}

    metrics = {}

    # =================================================
    # STREAM AGENT WORKFLOW
    # =================================================

    async for message in team.run_stream(
        task=user_query
    ):

        # =============================================
        # START TIMER
        # =============================================

        start = tracker.start_timer()

        # =============================================
        # VALID MESSAGE CHECK
        # =============================================

        if (
            hasattr(message, "source")
            and hasattr(message, "content")
        ):

            content = str(message.content)

            # =========================================
            # STOP TIMER
            # =========================================

            latency = tracker.stop_timer(
                start
            )

            # =========================================
            # TOKEN COUNT
            # =========================================

            tokens = len(
                content.split()
            )

            # =========================================
            # PERFORMANCE TRACKING
            # =========================================

            tracker.add_agent_metric(

                agent=message.source,

                latency=latency,

                tokens=tokens,
            )

            # =========================================
            # COST TRACKING
            # =========================================

            cost_tracker.calculate_cost(

                agent=message.source,

                tokens=tokens,
            )

            # =========================================
            # WORKFLOW STORAGE
            # =========================================

            workflow.append({

                "agent": message.source,

                "content": content,

                "latency": latency,

                "tokens": tokens,
            })

            # =========================================
            # CONSENSUS
            # =========================================

            consensus = (
                calculate_consensus(
                    workflow
                )
            )

            # =========================================
            # SQL DETECTION
            # =========================================

            if (
                "SELECT"
                in content.upper()
            ):

                generated_sql = content

            # =========================================
            # RETRIEVED CHUNKS
            # =========================================

            if "SOURCE:" in content:

                retrieved_chunks.append(
                    content
                )

            # =========================================
            # ANALYST RESPONSE
            # =========================================

            if (
                message.source
                == "AnalystAgent"
            ):

                analyst_response = (
                    content
                )

            # =========================================
            # FINAL RESPONSE
            # =========================================

            if (

                message.source
                == "AnalystAgent"

                and content.strip()
            ):

                final_response = content

            # =========================================
            # VALIDATION
            # =========================================

            validation = validate_response(

                analyst_response=
                analyst_response,

                retrieved_content=
                "\n".join(
                    retrieved_chunks
                )
            )

            # =========================================
            # PERFORMANCE REPORT
            # =========================================

            performance_report = (
                tracker.generate_report()
            )

            # =========================================
            # COST REPORT
            # =========================================

            cost_report = (
                cost_tracker.report()
            )

            # =========================================
            # METRICS
            # =========================================

            metrics = (
                generate_agent_metrics(
                    workflow
                )
            )

            # =========================================
            # STREAM RESPONSE
            # =========================================

            yield {

                "workflow":
                workflow,

                "generated_sql":
                generated_sql,

                "retrieved_chunks":
                retrieved_chunks,

                "final_response":
                final_response,

                "validation":
                validation,

                "metrics":
                metrics,

                "performance_report":
                performance_report,

                "cost_report":
                cost_report,

                "consensus":
                consensus,
            }

    # =================================================
    # SAVE CONVERSATION
    # =================================================

    save_conversation(

        user_id="enterprise_user",

        query=user_query,

        response=final_response
    )