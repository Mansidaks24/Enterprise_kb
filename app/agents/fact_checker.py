from autogen_agentchat.agents import AssistantAgent
from app.core.model_client import model_client
from app.core.prompts import FACT_CHECKER_PROMPT

fact_checker_agent = AssistantAgent(
    name="FactCheckerAgent",
    model_client=model_client,
    system_message=FACT_CHECKER_PROMPT,
)