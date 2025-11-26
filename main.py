from dotenv import load_dotenv
from agents.analytics_agent import AnalyticsAgent
from agents.lastfm_agent import LastFMAgent
from agents.web_search_agent import WebSearchAgent
from agno.agent import Agent
from agno.models.google import Gemini
from agno.os import AgentOS
from agno.team.team import Team

import os
load_dotenv()

GEMINI_API_KEY = os.getenv("GEMINI_API_KEY2")
LASTFM_API_KEY = os.getenv("LASTFM_API_KEY")
model = Gemini(id="gemini-2.5-flash", api_key=GEMINI_API_KEY)

lastfm_agent = LastFMAgent(model, LASTFM_API_KEY).build_agent()
web_agent = WebSearchAgent(model).build_agent()
analytics_agent = AnalyticsAgent(model).build_analytics_agent()
team_leader = Team(
    name="Reasoning Music Team",
    model=model,
    members=[
        web_agent,
        lastfm_agent,
        analytics_agent
    ],
    instructions=[
        "Only output the final answer, no other text.",
        "Use tables to display data",
    ],
    markdown=True,
    show_members_responses=True,
    add_datetime_to_context=True,
)
agent_os = AgentOS(
    id="my-first-os",
    description="My first AgentOS",
    teams=[team_leader],
)

app = agent_os.get_app()

if __name__ == "__main__":
    # Default port is 7777; change with port=...
    agent_os.serve(app="main:app", reload=True)