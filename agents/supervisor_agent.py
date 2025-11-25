from agno.team.team import Team


class SupervisorAgent:
    def __init__(self, model, members):
        
        self.model = model,
        self.members = members,
        self.instructions = [
            "Only output the final answer, no other text.",
            "Use tables to display data",
        ],

        
    def build_supervisor_agent(self):
        return Team(
        name="Reasoning Music Team",
        model=self.model,
        members=self.members,
        instructions= self.instructions,
        markdown=True,
        show_members_responses=True,
        add_datetime_to_context=True,
        )


    def run_team(self, task: str):
        self.team_leader.print_response(
            task,
            stream=True,
            stream_events=True,
            show_full_reasoning=True,
        )