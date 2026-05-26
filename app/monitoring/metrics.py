import random
import time


def generate_agent_metrics(workflow):

    metrics = []

    total_latency = 0

    total_tokens = 0

    for step in workflow:

        latency = random.randint(150, 700)

        tokens = random.randint(200, 1200)

        total_latency += latency

        total_tokens += tokens

        metrics.append({
            "agent": step["agent"],
            "latency": latency,
            "tokens": tokens
        })

    return {
        "agent_metrics": metrics,
        "total_latency": total_latency,
        "total_tokens": total_tokens,
        "retrieval_accuracy": random.randint(88, 98),
    }