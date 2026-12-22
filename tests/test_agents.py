from app.agents.registry import get_agent, list_agents

def test_agent_registry_has_core_agents():
    ids = {item["id"] for item in list_agents()}
    assert {"researcher", "planner", "writer"} <= ids

def test_unknown_agent_is_none():
    assert get_agent("not-real") is None
