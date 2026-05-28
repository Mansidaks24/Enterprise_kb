class CostTracker:

    def __init__(self):

        self.agent_costs = []

        # simulated enterprise pricing
        self.cost_per_1k_tokens = 0.0025

    def calculate_cost(
        self,
        agent,
        tokens
    ):

        cost = (
            tokens / 1000
        ) * self.cost_per_1k_tokens

        self.agent_costs.append({
            "agent": agent,
            "tokens": tokens,
            "cost": round(cost, 6)
        })

    def report(self):

        total_cost = sum(
            a["cost"]
            for a in self.agent_costs
        )

        total_tokens = sum(
            a["tokens"]
            for a in self.agent_costs
        )

        most_expensive = max(
            self.agent_costs,
            key=lambda x: x["cost"],
            default=None
        )

        return {
            "total_cost": round(total_cost, 6),
            "total_tokens": total_tokens,
            "most_expensive_agent": (
                most_expensive["agent"]
                if most_expensive else None
            ),
            "agent_costs": self.agent_costs
        }