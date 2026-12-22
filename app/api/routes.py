from fastapi import APIRouter, HTTPException
from pydantic import BaseModel, Field
from app.llm.provider import LLMProvider
from app.agents.registry import list_agents
from app.agents.orchestrator import AgentOrchestrator
from app.memory.store import add_memory, search_memory
from app.workflows.runner import run_workflow

router = APIRouter()

class ChatRequest(BaseModel):
    message: str = Field(min_length=1, max_length=12000)
    system_prompt: str = "You are NOVA, a helpful AI assistant."

class AgentRequest(BaseModel):
    agent_id: str
    task: str = Field(min_length=1, max_length=12000)

class MemoryRequest(BaseModel):
    user_id: str = Field(min_length=1, max_length=128)
    content: str = Field(min_length=1, max_length=10000)

class MemorySearchRequest(BaseModel):
    user_id: str
    query: str = ""

class WorkflowRequest(BaseModel):
    goal: str = Field(min_length=1, max_length=12000)

@router.post("/chat")
async def chat(body: ChatRequest):
    result = await LLMProvider().complete([
        {"role": "system", "content": body.system_prompt},
        {"role": "user", "content": body.message},
    ])
    return {"reply": result}

@router.get("/agents")
def agents():
    return {"agents": list_agents()}

@router.post("/agents/run")
async def run_agent(body: AgentRequest):
    try:
        return await AgentOrchestrator().run(body.agent_id, body.task)
    except ValueError as exc:
        raise HTTPException(status_code=404, detail=str(exc))

@router.post("/memory")
def create_memory(body: MemoryRequest):
    return add_memory(body.user_id, body.content)

@router.post("/memory/search")
def get_memory(body: MemorySearchRequest):
    return {"items": search_memory(body.user_id, body.query)}

@router.post("/workflows/run")
async def workflow(body: WorkflowRequest):
    return await run_workflow(body.goal)
