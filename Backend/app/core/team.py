from autogen_agentchat.teams import RoundRobinGroupChat

from app.agents.debate_evaluator import (
    debate_evaluator_agent
)
from app.agents.retriever import retriever_agent
from app.agents.analyst import analyst_agent
from app.agents.analyst_b import analyst_agent_b
from app.agents.fact_checker import fact_checker_agent
from app.agents.synthesizer import synthesizer_agent


def create_team():

    team = RoundRobinGroupChat(
        participants=[
            retriever_agent,
            analyst_agent,
            analyst_agent_b,
            debate_evaluator_agent,
            fact_checker_agent,
            synthesizer_agent,
        ],

        max_turns=3,
    )

    return team