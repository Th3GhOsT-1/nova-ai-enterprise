from dataclasses import dataclass

@dataclass(frozen=True)
class Agent:
    id: str
    name: str
    description: str
    capabilities: list[str]

AGENTS = [
    Agent("researcher", "Research Agent", "Structures research questions and summarizes supplied context.", ["research", "summarization"]),
    Agent("planner", "Planner Agent", "Breaks goals into ordered, reviewable steps.", ["planning", "task_decomposition"]),
    Agent("writer", "Writer Agent", "Drafts clear content from approved context.", ["writing", "editing"]),
]

def list_agents():
    return [agent.__dict__ for agent in AGENTS]

def get_agent(agent_id: str):
    return next((a for a in AGENTS if a.id == agent_id), None)
