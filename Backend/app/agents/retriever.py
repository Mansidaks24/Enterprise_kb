from autogen_agentchat.agents import AssistantAgent

from app.core.model_client import model_client
from app.core.prompts import RETRIEVER_PROMPT

from app.tools.retrieval_tools import (
    retrieve_rag_context,
    retrieve_sql_context,
)

retriever_agent = AssistantAgent(
    name="RetrieverAgent",

    model_client=model_client,

    system_message=RETRIEVER_PROMPT,

    tools=[
        retrieve_rag_context,
        retrieve_sql_context,
    ],
)