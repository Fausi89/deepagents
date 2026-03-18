from __future__ import annotations

import argparse
from pathlib import Path

from deepagents import create_deep_agent
from deepagents.backends import LocalShellBackend


def parse_args() -> argparse.Namespace:
    """Parse command-line arguments for local isolated agent runs."""
    parser = argparse.ArgumentParser(description="Run an isolated Deep Agent with a local model.")
    parser.add_argument("--agent", required=True, help="Agent folder name under agents/.")
    parser.add_argument("--prompt", required=True, help="User prompt to execute.")
    parser.add_argument(
        "--model",
        default="ollama:qwen2.5-coder:7b",
        help="Local model spec, for example ollama:qwen2.5-coder:7b",
    )
    parser.add_argument(
        "--inherit-env",
        action="store_true",
        help="Inherit host environment variables for shell tool execution.",
    )
    return parser.parse_args()


def build_agent_dir(agent_name: str) -> Path:
    """Return the isolated workspace path for a named agent."""
    base_dir = Path(__file__).resolve().parent
    agent_dir = base_dir / agent_name
    agent_dir.mkdir(parents=True, exist_ok=True)

    instructions_path = agent_dir / "AGENTS.md"
    if not instructions_path.exists():
        instructions_path.write_text(
            "# Agent instructions\n\nDefine this agent's goals, limits, and style here.\n",
            encoding="utf-8",
        )

    return agent_dir


def run() -> None:
    """Create and run an isolated deep agent backed by a local model."""
    args = parse_args()
    agent_dir = build_agent_dir(args.agent)

    backend = LocalShellBackend(
        root_dir=agent_dir,
        virtual_mode=True,
        inherit_env=args.inherit_env,
    )

    agent = create_deep_agent(
        model=args.model,
        backend=backend,
        memory=["/AGENTS.md"],
        interrupt_on={"execute": True, "write_file": True, "edit_file": True},
    )

    result = agent.invoke({
        "messages": [{"role": "user", "content": args.prompt}],
    })
    print(result["messages"][-1].content)


if __name__ == "__main__":
    run()
