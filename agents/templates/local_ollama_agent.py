from __future__ import annotations

from deepagents import create_deep_agent
from deepagents.backends import LocalShellBackend

# Requires local runtime and provider package:
# 1) ollama pull qwen2.5-coder:7b
# 2) uv add deepagents langchain-ollama

backend = LocalShellBackend(root_dir="./agents/example-local-coder", virtual_mode=True, inherit_env=True)

agent = create_deep_agent(
    model="ollama:qwen2.5-coder:7b",
    backend=backend,
    memory=["/AGENTS.md"],
    interrupt_on={"execute": True, "write_file": True, "edit_file": True},
)

response = agent.invoke(
    {
        "messages": [
            {
                "role": "user",
                "content": "Create a TODO plan and a short project README in this agent workspace.",
            }
        ]
    }
)

print(response["messages"][-1].content)
