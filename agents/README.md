# Local Agent Workspace

This folder keeps each agent isolated so you can run, edit, and evolve agents independently.

## Structure

- `agents/<agent-name>/`:
  - `AGENTS.md`: Agent-specific instructions and behavior.
  - `memory/`: Optional persistent notes for that agent.
  - `skills/`: Optional skills available only to that agent.
- `agents/run_local_agent.py`: Runner that loads one agent by name.
- `agents/templates/local_ollama_agent.py`: Minimal template for local-model usage.

## Why this avoids cross-agent interference

Each run uses `LocalShellBackend(root_dir=agents/<agent-name>)`, so file tools (`read_file`, `write_file`, `edit_file`, `glob`, `grep`, `ls`) stay scoped to that agent directory by default.

## Local model setup (free, on your machine)

This setup uses Ollama with open-source models.

1. Install Ollama:
   - https://ollama.com/download
2. Pull a model (example):
   - `ollama pull qwen2.5-coder:7b`
3. Install Python deps in your environment:
   - `uv add deepagents langchain-ollama`

## Run an agent

From repository root:

```bash
uv run agents/run_local_agent.py --agent example-local-coder --prompt "Create a README and a TODO plan for this agent"
```

Optional model override:

```bash
uv run agents/run_local_agent.py --agent example-local-coder --model ollama:llama3.2 --prompt "List files and summarize this workspace"
```

## Create a new isolated agent

1. Create a folder:
   - `agents/my-new-agent/`
2. Add `agents/my-new-agent/AGENTS.md`
3. Run it with:
   - `uv run agents/run_local_agent.py --agent my-new-agent --prompt "..."`
