from app.agents.registry import get_agent
from app.llm.provider import LLMProvider

class AgentOrchestrator:
    def __init__(self):
        self.llm = LLMProvider()

    async def run(self, agent_id: str, task: str) -> dict:
        agent = get_agent(agent_id)
        if not agent:
            raise ValueError("Unknown agent")
        prompt = (
            f"You are {agent.name}. Role: {agent.description}. "
            "Do not claim to have performed external actions. "
            "Return a concise, structured result for this task:\n" + task
        )
        result = await self.llm.complete([{"role": "user", "content": prompt}])
        return {"agent_id": agent.id, "agent_name": agent.name, "result": result}
        
