from app.core.team import create_team

from app.memory.memory_manager import (
    save_conversation,
)

from app.validation.response_validator import (
    validate_response,
)

from app.monitoring.metrics import (
    generate_agent_metrics,
)


async def run_enterprise_query_stream(user_query: str):

    team = create_team()

    workflow = []

    generated_sql = None

    retrieved_chunks = []

    final_response = ""

    analyst_response = ""

    async for message in team.run_stream(
        task=user_query
    ):

        if hasattr(message, "source") and hasattr(message, "content"):

            content = str(message.content)

            workflow.append({
                "agent": message.source,
                "content": content
            })

            # SQL Detection
            if "SELECT" in content.upper():

                generated_sql = content

            # Retrieval Detection
            if "SOURCE:" in content:

                retrieved_chunks.append(content)

            # Analyst Detection
            if "ANALYST" in message.source.upper():

                analyst_response = content

            final_response = content

            # =============================================
            # VALIDATION
            # =============================================

            validation = validate_response(
                analyst_response=analyst_response,
                retrieved_content="\n".join(retrieved_chunks)
            )

            # =============================================
            # METRICS
            # =============================================

            metrics = generate_agent_metrics(workflow)

            yield {
                "workflow": workflow,
                "generated_sql": generated_sql,
                "retrieved_chunks": retrieved_chunks,
                "final_response": final_response,
                "validation": validation,
                "metrics": metrics,
            }

    save_conversation(
        user_id="enterprise_user",
        query=user_query,
        response=final_response
    )