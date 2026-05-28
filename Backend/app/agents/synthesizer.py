from autogen_agentchat.agents import AssistantAgent
from app.core.model_client import model_client
from app.core.prompts import SYNTHESIZER_PROMPT

synthesizer_agent = AssistantAgent(
    name="SynthesizerAgent",
    model_client=model_client,
    system_message=SYNTHESIZER_PROMPT,
)