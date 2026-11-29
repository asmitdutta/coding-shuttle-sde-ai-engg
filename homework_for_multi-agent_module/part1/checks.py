"""Self-checks for Part 1. Run the check cell under each task; fix your code until it prints ✅.
These checks catch the common mistakes; the instructor also reads your answers and your traces."""
import json
import re
from pathlib import Path


def _ok(msg): print(f"✅ {msg}")


def check_tools(search_web, extract_pages, search_scholarly):
    out = json.loads(search_web.invoke({"query": "electric refrigerated truck India price", "max_results": 3}))
    assert isinstance(out, list) and out, f"search_web should return a JSON list of results, got {str(out)[:120]}"
    assert set(out[0]) == {"title", "url", "snippet"}, f"each result needs exactly title/url/snippet, got {set(out[0])}"
    _ok("search_web returns [{title, url, snippet}]")
    pages = json.loads(extract_pages.invoke({"urls": [out[0]["url"]]}))
    assert "pages" in pages and "failed" in pages, "extract_pages must return {'pages': [...], 'failed': [...]}"
    for p in pages["pages"]:
        assert len(p["text"]) <= 6000, "page text must be truncated to MAX_PAGE_CHARS (6000)"
    _ok("extract_pages returns pages/failed and truncates text")
    sch = json.loads(search_scholarly.invoke({"query": "electric truck battery temperature range study", "max_results": 3}))
    assert isinstance(sch, list)
    allowed = ("arxiv.org", "ssrn.com", "nber.org", "semanticscholar.org", "doi.org", "sciencedirect.com", "springer.com", "nature.com",
               "acm.org", "ieee.org", "researchgate.net", "repec.org", "oecd.org", "worldbank.org", "iea.org", "theicct.org")
    bad = [r["url"] for r in sch if not any(d in r["url"] for d in allowed)]
    assert not bad, f"search_scholarly leaked non-scholarly domains: {bad}"
    _ok("search_scholarly stays on scholarly domains")
    bad_call = search_web.invoke({"query": "x", "max_results": -5})
    assert isinstance(bad_call, str), "tools must return strings, even on errors"
    _ok("tools return strings (errors are returned, not raised)")


def check_todo_middleware(mw):
    from langchain.agents.middleware import TodoListMiddleware
    assert isinstance(mw, TodoListMiddleware), "return a TodoListMiddleware"
    assert "Remove tasks that are no longer relevant from the list entirely" not in mw.tool_description, \
        "the default 'delete finished tasks' sentence is still in the tool description"
    assert "completed" in mw.system_prompt and "COMPLETE list" in mw.system_prompt, "system prompt must add the keep-the-full-list rules"
    _ok("todo middleware keeps completed items")


def check_todos_done(result):
    todos = result.get("todos") or []
    assert todos, "the agent never wrote a todo list"
    open_items = [t["content"] for t in todos if t["status"] != "completed"]
    assert not open_items, f"items not completed at the end: {open_items}"
    _ok(f"{len(todos)} todos, all completed")


def check_subagents(specs):
    names = {s["name"] for s in specs}
    assert {"web_researcher", "academic_researcher"} <= names, f"need web_researcher and academic_researcher, got {names}"
    for s in specs:
        for key in ("name", "description", "system_prompt", "tools"):
            assert s.get(key), f"{s.get('name')}: missing {key}"
        low = s["system_prompt"].lower()
        assert "india" in low or "region" in low, f"{s['name']}: prompt must tell the specialist to prefer region-specific sources"
        assert "global" in low, f"{s['name']}: prompt must say to label non-region data as global"
    _ok("both specialists are well formed and region-aware")


def check_delegation(result):
    calls = [c for m in result["messages"] if m.type == "ai" for c in m.tool_calls if c["name"] == "task"]
    text = json.dumps([c["args"] for c in calls])
    assert calls, "the manager never used the `task` tool"
    assert "web_researcher" in text and "academic_researcher" in text, "both specialists should receive a task"
    _ok(f"manager delegated {len(calls)} task(s) to both specialists")


def check_manager_prompt(prompt: str):
    for needle in ["Slug:", "task", "/findings", "claims_and_evidence.json", "draft.md", "/plan.md"]:
        assert needle in prompt, f"manager prompt should mention {needle!r}"
    _ok("manager prompt covers plan, delegation with slugs, findings, claims and draft")


def check_permissions(perms):
    from deepagents import FilesystemPermission
    assert perms and all(isinstance(p, FilesystemPermission) for p in perms)
    modes = [(p.mode, tuple(p.paths)) for p in perms]
    allow = [m for m in modes if m[0] == "allow"]
    deny = [m for m in modes if m[0] == "deny"]
    assert allow and deny, "you need one allow rule and one deny rule"
    assert modes.index(allow[0]) < modes.index(deny[0]), "order matters: the narrow allow rule must come BEFORE the broad deny"
    _ok("permissions: narrow allow first, broad deny after")


def check_file_rules(fn):
    text = fn("web")
    for needle in ["Slug:", "/sources/web_<slug>.json", "/findings/web_<slug>.md", "region-specific", "global"]:
        assert needle in text, f"file_rules('web') should mention {needle!r}"
    assert "/sources/academic_<slug>.json" in fn("academic"), "file_rules must use `kind` in the paths"
    _ok("file_rules gives each specialist unique, slugged file names")


def check_run_folder(workspace: Path, research_id: str):
    run = Path(workspace) / "research" / research_id
    problems, notes = [], []
    for must in ["request.md", "company_profile.md", "plan.md", "reports/draft.md", "claims/claims_and_evidence.json"]:
        if not (run / must).exists():
            problems.append(f"missing {must}")
    src_files = sorted((run / "sources").glob("*.json"))
    fnd_files = sorted((run / "findings").glob("*.md"))
    if len(src_files) < 2 or len(fnd_files) < 2:
        problems.append("expected at least 2 sources files and 2 findings files (one per specialist)")
    known_urls = set()
    for f in src_files:
        if not re.fullmatch(r"(web|academic)_[a-z0-9_-]+\.json", f.name):
            problems.append(f"bad file name {f.name}")
        try:
            rows = json.loads(f.read_text())
            for r in rows:
                if set(r) != {"title", "url", "publisher", "scope"}:
                    problems.append(f"{f.name}: keys must be title/url/publisher/scope, got {sorted(r)}")
                elif r["scope"] not in ("region-specific", "global"):
                    problems.append(f"{f.name}: scope must be region-specific or global")
                known_urls.add(r.get("url"))
        except Exception as e:
            problems.append(f"{f.name}: not valid JSON ({e})")
    for f in fnd_files:
        if "http" not in f.read_text():
            problems.append(f"{f.name}: findings must carry source URLs")
    claims_path = run / "claims" / "claims_and_evidence.json"
    if claims_path.exists():
        try:
            claims = json.loads(claims_path.read_text())
            orphans = [c.get("source_url") for c in claims if c.get("source_url") not in known_urls]
            if orphans:
                notes.append(f"{len(orphans)} claim URL(s) are not in any sources file (traceability gap): {orphans[:3]}")
        except Exception as e:
            problems.append(f"claims file is not valid JSON ({e})")
    for n in notes:
        print("⚠️ ", n)
    assert not problems, "\n".join("❌ " + p for p in problems)
    _ok(f"run folder looks right: {len(src_files)} sources files, {len(fnd_files)} findings files")
