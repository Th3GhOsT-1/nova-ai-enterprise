from app.agents.orchestrator import AgentOrchestrator

async def run_workflow(goal: str) -> dict:
    orchestrator = AgentOrchestrator()
    plan = await orchestrator.run("planner", goal)
    draft = await orchestrator.run(
        "writer",
        "Create an initial output based on this plan. Goal: " + goal +
        "\nPlan: " + plan["result"]
    )
    return {"status": "completed", "steps": [plan, draft]}
