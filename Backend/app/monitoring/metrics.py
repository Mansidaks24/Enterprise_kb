import random
import time


def generate_agent_metrics(workflow):

 total_latency = sum(
    item.get("latency", 0)
    for item in workflow
)

 total_tokens = sum(
    item.get("tokens", 0)
    for item in workflow
)

 successful_steps = len([
    item for item in workflow
    if item.get("content")
])

 total_steps = len(workflow)

 if total_steps > 0:

    success_rate = (
        successful_steps
        / total_steps
    ) * 100

 else:

    success_rate = 0

 return {

    "agent_metrics": workflow,

    "total_latency_ms": round(
        total_latency,
        2
    ),

    "total_tokens": total_tokens,

    "success_rate": round(
        success_rate,
        2
    ),
}

