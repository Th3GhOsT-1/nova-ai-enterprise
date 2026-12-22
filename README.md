# NOVA AI Enterprise

An open-source foundation for an autonomous AI platform: multi-agent orchestration, long-term memory, tool execution, workflow automation, and a clean API-first architecture.

> Status: MVP scaffold. Provider integrations and production hardening are intentionally modular.

## Features
- FastAPI backend with versioned API
- Agent registry and task orchestration
- Tool permission boundary (allow-list)
- Memory interface with a local SQLite implementation
- Workflow definitions and execution
- OpenAI-compatible chat provider interface (bring your own endpoint/API key)
- Docker Compose for local development
- Health checks, configuration via environment variables, and tests

## Quick start
cp .env.example .env then docker compose up --build. API http://localhost:8000 Swagger http://localhost:8000/docs. Without Docker: python -m venv .venv, activate, pip install -r requirements.txt, uvicorn app.main:app --reload.

## Configuration
See .env.example. Demo mode by default. Set LLM_BASE_URL, LLM_API_KEY, LLM_MODEL for an OpenAI-compatible endpoint.

## API overview
GET /health; POST /api/v1/chat; POST /api/v1/agents/run; GET /api/v1/agents; POST /api/v1/memory; GET /api/v1/memory; POST /api/v1/workflows/run

## Security notes
This scaffold does not execute arbitrary shell commands or arbitrary code. Tools must be explicitly registered in the allow-list. Before public production use, add user authentication, tenant isolation, rate limits, audit logging, secret management, backups, monitoring, and human approval for consequential actions. Never expose provider keys in frontend code.

## License
MIT. See LICENSE.
