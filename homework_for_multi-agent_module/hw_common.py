"""Shared helpers for both homework parts. You do NOT need to edit this file.

It gives you: the model, a tracing-aware run config, readable printing of agent runs (sync and async), and the brief.
"""
from __future__ import annotations

import json
import os
import re
import time
from pathlib import Path

from dotenv import find_dotenv, load_dotenv
from langchain_openai import ChatOpenAI

HOMEWORK_DIR = Path(__file__).resolve().parent
COMPANY_PROFILE = HOMEWORK_DIR / "data" / "kaveri_company_profile.md"

BRIEF = (
    "Should Kaveri ColdChain electrify about 15% of its refrigerated fleet by FY2028? "
    "Dimension A (web): Indian market evidence on electric reefer truck prices, total cost of ownership versus diesel, "
    "subsidies (PM E-DRIVE and state EV policies) and charging availability. "
    "Dimension B (scholarly): technical feasibility, meaning range under refrigeration load, battery performance in 40C+ heat, "
    "refrigeration energy draw, and 2-8C pharma compliance."
)

load_dotenv(find_dotenv(usecwd=True), override=True)


def require_keys(*names: str) -> None:
    missing = [n for n in names if not os.environ.get(n)]
    assert not missing, f"Set {missing} in your .env file"


def make_model() -> ChatOpenAI:
    """One OpenRouter chat model for the whole homework. Change OPENROUTER_MODEL in .env to try another."""
    require_keys("OPENROUTER_API_KEY")
    return ChatOpenAI(
        model=os.environ.get("OPENROUTER_MODEL", "openai/gpt-4o-mini"),
        base_url="https://openrouter.ai/api/v1",
        api_key=os.environ["OPENROUTER_API_KEY"],
        temperature=0,
        # OpenRouter names have no built-in profile; without one Deep Agents assumes a 170k-token window.
        profile={"max_input_tokens": 128000},
    )


# ---------------------------------------------------------------- tracing (Langfuse, optional but recommended)
_handler = None
SESSION = f"kaveri-homework-{time.strftime('%m%d-%H%M')}"


def tracing_on() -> bool:
    global _handler
    if _handler is not None:
        return True
    if not (os.environ.get("LANGFUSE_PUBLIC_KEY") and os.environ.get("LANGFUSE_SECRET_KEY")):
        print("Langfuse keys not set: running without tracing.")
        return False
    from langfuse import get_client
    from langfuse.langchain import CallbackHandler
    print("Langfuse auth OK:", get_client().auth_check())
    _handler = CallbackHandler()
    return True


def run_config(name: str, thread_id: str | None = None, session_id: str | None = None) -> dict:
    """Config for one run: trace name, session, optional thread id (needed once you add a checkpointer)."""
    cfg: dict = {"run_name": name, "metadata": {"langfuse_session_id": session_id or SESSION, "langfuse_tags": ["kaveri-homework"]}}
    if _handler is not None:
        cfg["callbacks"] = [_handler]
    if thread_id:
        cfg["configurable"] = {"thread_id": thread_id}
    return cfg


# ---------------------------------------------------------------- readable printing
ICON = {"completed": "✅", "in_progress": "🔄", "pending": "⬜"}


def _short(x, n=150) -> str:
    s = " ".join(str(x).split())
    return s if len(s) <= n else s[:n] + "…"


def print_message(m, who="manager", result_chars=150, answer_chars=2500) -> None:
    tag = f"[{who}] " if who != "manager" else ""
    if m.type == "human":
        print(f"👤 USER: {_short(m.content, 300)}\n")
    elif m.type == "ai":
        if m.tool_calls:
            for c in m.tool_calls:
                if c["name"] == "write_todos":
                    print(f"📝 {tag}write_todos")
                    for t in c["args"]["todos"]:
                        print(f"     {ICON.get(t['status'], '•')} {_short(t['content'], 100)}")
                elif c["name"] == "read_file" and str(c["args"].get("file_path", "")).startswith("/skills/"):
                    print(f"📖 {tag}loaded skill: {c['args']['file_path']}")
                else:
                    print(f"🔧 {tag}{c['name']}  {_short(json.dumps(c['args']), 130)}")
        elif m.content:
            print(f"\n🤖 {tag}ANSWER\n{'-' * 60}\n{str(m.content)[:answer_chars]}")
    elif m.type == "tool" and m.name != "write_todos":
        print(f"   ↳ {m.name}: {_short(m.content, result_chars)}  ({len(str(m.content)):,} chars)")


def show_trace(result: dict, answer_chars=2500) -> None:
    """Timeline of a finished `invoke` result, with token totals."""
    tokens = calls = 0
    for m in result["messages"]:
        print_message(m, answer_chars=answer_chars)
        if m.type == "ai":
            tokens += m.response_metadata.get("token_usage", {}).get("total_tokens", 0)
            calls += 1
    if result.get("todos"):
        print("\n📋 Final todos")
        for t in result["todos"]:
            print(f"   {ICON.get(t['status'], '•')} {t['content']}")
    print(f"\n— {calls} model calls · {tokens:,} tokens (manager only)")


def _handle_update(namespace, update, seen, interrupts, answer_chars):
    who = "manager" if not namespace else "subagent"
    for node, content in update.items():
        if node == "__interrupt__":
            interrupts.extend(content)
            continue
        if not isinstance(content, dict):
            continue
        msgs = content.get("messages")
        msgs = getattr(msgs, "value", msgs)  # unwrap Overwrite
        for m in msgs or []:
            if getattr(m, "id", None) in seen:
                continue
            seen.add(getattr(m, "id", None))
            print_message(m, who=who, answer_chars=answer_chars if who == "manager" else 400)


def stream_events(agent, payload, config=None, answer_chars=1500) -> list:
    """Stream a run live, including subagent steps. Returns any interrupts (approval requests)."""
    seen, interrupts = set(), []
    for namespace, update in agent.stream(payload, config=config or run_config("live-run"), stream_mode="updates", subgraphs=True):
        _handle_update(namespace, update, seen, interrupts, answer_chars)
    return list({getattr(i, "id", id(i)): i for i in interrupts}.values())


async def astream_events(agent, payload, config=None, answer_chars=1500) -> list:
    """Async version of stream_events (MCP tools are async)."""
    seen, interrupts = set(), []
    async for namespace, update in agent.astream(payload, config=config or run_config("live-run"), stream_mode="updates", subgraphs=True):
        _handle_update(namespace, update, seen, interrupts, answer_chars)
    return list({getattr(i, "id", id(i)): i for i in interrupts}.values())


def run_live(agent, text, config=None):
    return stream_events(agent, {"messages": [{"role": "user", "content": text}]}, config)


async def arun_live(agent, text, config=None):
    return await astream_events(agent, {"messages": [{"role": "user", "content": text}]}, config)


def list_run_files(workspace: Path, research_id: str) -> None:
    for p in sorted((workspace / "research" / research_id).rglob("*")):
        if p.is_file():
            print(p.relative_to(workspace), f"({p.stat().st_size} bytes)")


def tool_calls_in(result: dict) -> list[dict]:
    """All tool calls made by the manager in an `invoke` result (handy for checks)."""
    return [c for m in result["messages"] if m.type == "ai" for c in m.tool_calls]
