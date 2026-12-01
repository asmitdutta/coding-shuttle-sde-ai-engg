"""The Kaveri research desk as built in Part 1 (reference implementation).

Part 2 starts here. Import what you need:   from desk_baseline import *
Nothing in this file needs editing. Read it first: Part 2 extends every piece of it.
"""
from __future__ import annotations

import json
import os
import re
import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))   # makes hw_common importable

from deepagents import FilesystemPermission, create_deep_agent
from deepagents.backends import CompositeBackend, FilesystemBackend
from langchain.agents.middleware import TodoListMiddleware
from langchain.agents.middleware.todo import WRITE_TODOS_SYSTEM_PROMPT, WRITE_TODOS_TOOL_DESCRIPTION
from langchain_core.tools import tool
from tavily import TavilyClient

from hw_common import BRIEF, COMPANY_PROFILE, make_model, require_keys

require_keys("TAVILY_API_KEY")
MODEL = make_model()
WORKSPACE = Path(__file__).resolve().parent / "workspace"
tavily = TavilyClient(api_key=os.environ["TAVILY_API_KEY"])
MAX_PAGE_CHARS = 6000

SCHOLARLY_DOMAINS = [
    "arxiv.org", "ssrn.com", "nber.org", "semanticscholar.org", "doi.org", "sciencedirect.com", "springer.com",
    "nature.com", "acm.org", "ieee.org", "researchgate.net", "repec.org", "oecd.org", "worldbank.org", "iea.org", "theicct.org",
]


def _format(r: dict) -> dict:
    return {"title": r.get("title"), "url": r.get("url"), "snippet": r.get("content")}


@tool
def search_web(query: str, max_results: int = 5) -> str:
    """Search the web for credible sources. Returns title, url and a snippet per result."""
    try:
        res = tavily.search(query=query, max_results=max_results)
    except Exception as e:
        return json.dumps({"error": f"search failed: {e}"})
    return json.dumps([_format(r) for r in res.get("results", [])])


@tool
def extract_pages(urls: list[str]) -> str:
    """Extract readable text from up to 5 URLs. Text is truncated per page."""
    try:
        res = tavily.extract(urls=urls[:5])
    except Exception as e:
        return json.dumps({"error": f"extract failed: {e}"})
    return json.dumps({
        "pages": [{"url": r["url"], "text": r["raw_content"][:MAX_PAGE_CHARS]} for r in res.get("results", [])],
        "failed": [f.get("url") for f in res.get("failed_results", [])],
    })


@tool
def search_scholarly(query: str, max_results: int = 5) -> str:
    """Search scholarly and institutional research (papers, working papers, reports)."""
    try:
        res = tavily.search(query=query, max_results=max_results, include_domains=SCHOLARLY_DOMAINS)
    except Exception as e:
        return json.dumps({"error": f"search failed: {e}"})
    return json.dumps([_format(r) for r in res.get("results", [])])


# ---- planning
TODO_RULES = """

## Keeping the list reliable

- Every `write_todos` call must contain the COMPLETE list: keep finished items and change only their status.
- Do not remove completed items; the list is the record of the work.
- Mark an item `in_progress` before starting it and `completed` as soon as it is done.
- Before your final answer, every item must be `completed`."""
_old = "Remove tasks that are no longer relevant from the list entirely"
assert _old in WRITE_TODOS_TOOL_DESCRIPTION


def make_todo_middleware() -> TodoListMiddleware:
    return TodoListMiddleware(
        system_prompt=WRITE_TODOS_SYSTEM_PROMPT + TODO_RULES,
        tool_description=WRITE_TODOS_TOOL_DESCRIPTION.replace(
            _old, "Keep completed tasks in the list; only remove tasks that turned out to be irrelevant"),
    )


# ---- specialists
REGION_RULE = """Prefer sources specific to India. If only global or other-region data exists, use it only as context and
label it "global" or "not region-specific" in your files and reply. Never present global figures as if they described India."""

WEB_RESEARCH_PROMPT = f"""You are a web researcher for Kaveri ColdChain.
Find credible web sources for the topic you are given and extract the most useful pages.
Save detailed evidence to files (paths are given in your task). Keep your reply short:
main findings, limitations, source count, and the saved file paths. Do not paste raw search output into your reply.
{REGION_RULE}"""

ACADEMIC_RESEARCH_PROMPT = f"""You are an academic researcher for Kaveri ColdChain.
Find scholarly papers, working papers and institutional studies on the topic you are given.
Label each as peer-reviewed, preprint or institutional report. Save detailed evidence to files (paths are given in your task).
Reply with main findings, evidence strength, source count and file paths.
{REGION_RULE}"""

RESEARCHER_PERMISSIONS = [
    FilesystemPermission(operations=["write"], paths=["/sources/**", "/findings/**"], mode="allow"),
    FilesystemPermission(operations=["write"], paths=["/**"], mode="deny"),
]


def file_rules(kind: str) -> str:
    return f"""
File rules (mandatory):
- Your task starts with a line "Slug: <slug>" (lowercase letters, digits, hyphens). The slug makes your file names
  unique, so you never overwrite another agent's work. If no slug is given, derive one from the topic and say so.
- Write exactly these two files with `write_file` BEFORE you reply, and nowhere else:
  - /sources/{kind}_<slug>.json
  - /findings/{kind}_<slug>.md
- The sources file is a JSON list of {{"title", "url", "publisher", "scope"}} where scope is "region-specific" or "global".
- The findings file is bullet findings, each followed by its source URL.
- Your reply must be short: 5 bullets at most, limitations, source count, and the two file paths.
- If you could not find usable evidence, still write the files and say so inside them."""


fs_subagents = [
    {"name": "web_researcher",
     "description": "Research a topic using credible web sources: news, company reports, industry data.",
     "system_prompt": WEB_RESEARCH_PROMPT + file_rules("web"), "tools": [search_web, extract_pages],
     "permissions": RESEARCHER_PERMISSIONS},
    {"name": "academic_researcher",
     "description": "Find and summarize scholarly research, working papers and institutional studies.",
     "system_prompt": ACADEMIC_RESEARCH_PROMPT + file_rules("academic"), "tools": [search_scholarly],
     "permissions": RESEARCHER_PERMISSIONS},
]


# ---- workspace
def make_research_id(brief: str) -> str:
    words = re.sub(r"[^a-z0-9 ]+", "", brief.lower()).split()
    slug = "-".join(words[:6])[:40].strip("-") or "research"
    return f"{slug}-{time.strftime('%m%d-%H%M')}"


def start_run(brief: str, research_id: str | None = None) -> str:
    research_id = research_id or make_research_id(brief)
    run = WORKSPACE / "research" / research_id
    for sub in ["sources", "findings", "claims", "reviews", "reports"]:
        (run / sub).mkdir(parents=True, exist_ok=True)
    (run / "request.md").write_text(f"# Research request\n\n{brief}\n")
    (run / "company_profile.md").write_text(COMPANY_PROFILE.read_text())
    return research_id


def build_backend(research_id: str) -> CompositeBackend:
    return CompositeBackend(
        default=FilesystemBackend(root_dir=WORKSPACE / "research" / research_id, virtual_mode=True),
        routes={
            "/skills/": FilesystemBackend(root_dir=WORKSPACE / "skills", virtual_mode=True),
            "/memory/": FilesystemBackend(root_dir=WORKSPACE / "memory", virtual_mode=True),
        },
    )


PROTECTED = [FilesystemPermission(operations=["write"], paths=["/skills/**", "/memory/**"], mode="deny")]

MANAGER_PROMPT = """You are the Research Manager of the Kaveri ColdChain research desk.
Your workspace root is `/`. The brief is at /request.md and the client profile is at /company_profile.md (internal, fictional client data).
Folders: /sources, /findings, /claims, /reviews, /reports.

Follow these steps in order:
1. Write a todo list that splits the brief into independent research dimensions.
2. Write /plan.md (dimensions, who researches each, what evidence you need).
3. Delegate with the `task` tool to `web_researcher` and `academic_researcher`. Each task description MUST start with a line
   `Slug: <slug>`, a short unique name for that sub-topic. Every slug must be unique across the whole run. After the slug line
   give the topic, the specific question and the scope (India, 2023 onward). Start independent delegations in the same step.
4. Run `ls /findings` and read EVERY findings file with `read_file`.
5. Write /claims/claims_and_evidence.json: a JSON list of {"claim", "source_url", "source_title"} for every claim you plan to make.
6. Write /reports/draft.md as a board memo in prose paragraphs: `# Title`, `## Executive summary` (answer: yes / no / not yet),
   one `## ` section per dimension with inline [n] citations, `## Evidence gaps and caveats`, `## Sources` (numbered, with URL).
7. Keep the todo list complete and every item `completed` before your final answer.

Never do heavy searching yourself. Always cite sources. Do not invent facts or URLs."""


def build_fs_agent(research_id: str):
    return create_deep_agent(
        name="research-manager", model=MODEL, middleware=[make_todo_middleware()], subagents=fs_subagents,
        backend=build_backend(research_id), permissions=PROTECTED, system_prompt=MANAGER_PROMPT,
    )
