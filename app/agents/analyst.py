from autogen_agentchat.agents import AssistantAgent
from app.core.model_client import model_client
from app.core.prompts import ANALYST_PROMPT

analyst_agent = AssistantAgent(
    name="AnalystAgent",
    model_client=model_client,
    system_message=ANALYST_PROMPT,
)