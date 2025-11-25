from agno.agent import Agent
from agno.tools.python import PythonTools


class AnalyticsAgent:
    def __init__(self, model):
        self.model = model
        self.description = (
            "You are an assistant that makes graphs about an specific prompt made by the user about music in general."
            "You can only search about musics related itens such as music tracks, artists, and albuns."
            "If a request is not music related, inform you can only answer about music topics."
        )
        self.instructions = (
            """Make a graph based on these informations returned by the user prompt
            If a request seems to be a little complex, try to break it into two separate requests
            and try to execute them in sequence. If a request is possible, always try to conclude
            it before asking the user for any info on how to proceed. If a request cannot be concluded
            with the information given, ask for more info or show some alternatives to the user.
            """
        )
        
    
    def build_analytics_agent(self):
        
        return Agent(
        name="Analytics Agent",
        role="Make graphs about music",
        model=self.model,
        tools=[PythonTools()],
        description = self.description,
        instructions="Always include sources",
        add_datetime_to_context=True,
        )