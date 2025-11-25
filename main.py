from agents.web_search_agent import WebSearchAgent
from agno.agent import Agent
from agno.models.openai import OpenAIChat
from agno.os import AgentOS

model = 
assistant = WebSearchAgent()

agent_os = AgentOS(
    id="my-first-os",
    description="My first AgentOS",
    agents=[assistant],
)

app = agent_os.get_app()

if __name__ == "__main__":
    # Default port is 7777; change with port=...
    agent_os.serve(app="main:app", reload=True)