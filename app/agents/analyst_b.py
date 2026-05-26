from autogen_agentchat.agents import AssistantAgent

from app.core.model_client import model_client


analyst_agent_b = AssistantAgent(
    name="AnalystAgentB",

    model_client=model_client,

    system_message="""
    You are a second enterprise analyst agent.

    Your role is to:
    - provide alternative interpretations,
    - challenge assumptions,
    - identify counterarguments,
    - explore other explanations,
    - think critically.

    Always provide:
    - a different perspective,
    - alternative reasoning,
    - possible uncertainties.
    """
)