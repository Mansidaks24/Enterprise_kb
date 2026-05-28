import time


class PerformanceTracker:

    def __init__(self):

        self.metrics = {
            "agent_metrics": [],
            "total_latency": 0,
            "total_tokens": 0,
            "success_count": 0,
            "failure_count": 0,
        }

    def start_timer(self):

        return time.time()

    def stop_timer(self, start_time):

        return round((time.time() - start_time) * 1000, 2)

    def add_agent_metric(
        self,
        agent,
        latency,
        tokens,
        status="success"
    ):

        self.metrics["agent_metrics"].append({
            "agent": agent,
            "latency": latency,
            "tokens": tokens,
            "status": status
        })

        self.metrics["total_latency"] += latency
        self.metrics["total_tokens"] += tokens

        if status == "success":
            self.metrics["success_count"] += 1
        else:
            self.metrics["failure_count"] += 1

    def generate_report(self):

        total = (
            self.metrics["success_count"] +
            self.metrics["failure_count"]
        )

        success_rate = 0

        if total > 0:
            success_rate = (
                self.metrics["success_count"] / total
            ) * 100

        self.metrics["success_rate"] = round(success_rate, 2)

        return self.metrics