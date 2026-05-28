from autogen_agentchat.agents import AssistantAgent

from app.core.model_client import model_client


debate_evaluator_agent = AssistantAgent(
    name="DebateEvaluatorAgent",

    model_client=model_client,

    system_message="""
You are a Debate Evaluation Agent.

Responsibilities:
- Compare Analyst A and Analyst B conclusions.
- Identify agreements.
- Identify contradictions.
- Determine which interpretation is better supported by retrieved evidence.
- Produce a concise consensus evaluation.

Rules:
- Use retrieved evidence only.
- Do NOT speculate.
- Keep responses concise.
- If both analysts agree, explicitly confirm consensus.
"""
)