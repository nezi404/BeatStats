from agno.agent import Agent
from agno.tools.duckduckgo import DuckDuckGoTools
from agno.knowledge.embedder.google import GeminiEmbedder
from agno.knowledge.knowledge import Knowledge
from agno.vectordb.chroma import ChromaDb

class WebSearchAgent:
    def __init__(self, model):
        self.model = model

        self.description = (
            "You are an assistant that answers questions about music. "
            "You may only search for and answer about music-related items such as tracks, "
            "artists, and albums. If a request is not music-related, inform the user that "
            "you can only answer music topics."
        )

        self.instructions = """
        If the request returns multiple artists/tracks/albums, format the answer
        with one result per line, using indentation. Example:
            * The Ready Set - Loose Change
            * The Walkmen - Blue as Your Blood
            * Gravity's Rainbow - Klaxons
            * K-Pop Demon Hunter's Cast - Golden

        For complex requests, break them into smaller tasks and run them in sequence.
        Always try to complete a request before asking the user for clarification.
        If a request cannot be completed with the current information, ask for more
        details or propose alternatives.
        """

        self.knowledge = Knowledge(
            name="Popular Music Key Concepts",
            description=(
                "A comprehensive A–Z glossary of the main terms and concepts used in "
                "the study of popular music."
            ),
            vector_db=ChromaDb(
                collection="vectors",
                path="tmp/chromadb",
                persistent_client=True,
                embedder=GeminiEmbedder(),
            )
        )

        self.tools =[DuckDuckGoTools()]

    def build_agent(self):
        
        return Agent(
            name="Web Search Agent",
            role="Handle web search requests",
            model=self.model,
            tools=self.tools,
            description=self.description,
            knowledge=self.knowledge,
            search_knowledge=True,
            instructions="Always include sources.\n" + self.instructions,
            add_datetime_to_context=True,
        )
