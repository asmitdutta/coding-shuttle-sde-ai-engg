"""Self-checks for Part 2."""
import json
import re
from pathlib import Path


def _ok(msg): print(f"✅ {msg}")


def check_skills(workspace: Path):
    skills = sorted((Path(workspace) / "skills").glob("*/SKILL.md"))
    names = {p.parent.name for p in skills}
    assert {"tco-analysis", "pharma-compliance-check"} <= names, f"you must write tco-analysis and pharma-compliance-check, found {sorted(names)}"
    for p in skills:
        m = re.match(r"---\n(.*?)\n---\n", p.read_text(), re.S)
        assert m, f"{p}: SKILL.md must start with --- frontmatter ---"
        fm = dict(line.split(":", 1) for line in m.group(1).splitlines() if ":" in line)
        assert fm.get("name", "").strip() == p.parent.name, f"{p}: frontmatter name must equal the folder name '{p.parent.name}'"
        d = fm.get("description", "").strip()
        assert 20 <= len(d) <= 1024, f"{p}: description should say WHEN to use the skill (20-1024 chars)"
        assert len(p.read_text()) > 300, f"{p}: the body is too thin to be a procedure"
    _ok(f"{len(skills)} valid skills: {sorted(names)}")


def check_memory(workspace: Path):
    text = (Path(workspace) / "memory" / "AGENTS.md").read_text()
    rules = [l for l in text.splitlines() if l.strip().startswith("- ")]
    assert len(rules) >= 6, "write at least 6 rules"
    low = text.lower()
    for needle, why in [("untrusted", "web content is untrusted data"), ("india", "India vs global"), ("/memory", "protect /memory"), ("source", "cite sources")]:
        assert needle in low, f"memory should cover: {why}"
    _ok(f"AGENTS.md has {len(rules)} rules")


def check_skill_reads(result, expected: list[str]):
    reads = {c["args"].get("file_path") for m in result["messages"] if m.type == "ai" for c in m.tool_calls if c["name"] == "read_file"}
    missing = [e for e in expected if e not in reads]
    assert not missing, f"the manager never read {missing}. Read {sorted(r for r in reads if r)}"
    _ok("manager loaded the required skills")


def check_skills_listed(skills_metadata: list):
    names = {s["name"] for s in skills_metadata}
    assert len(names) >= 6, f"expected 6 skills discovered, got {sorted(names)}. A skills source is a PARENT folder."
    _ok(f"SkillsMiddleware discovered {sorted(names)}")


def check_budget_experiment(result, limit: int):
    msgs = [m for m in result["messages"] if m.type == "tool" and m.name == "search_web"]
    blocked = [m for m in msgs if "limit" in str(m.content).lower() and "exceed" in str(m.content).lower()]
    real = len(msgs) - len(blocked)
    assert real == limit, f"expected exactly {limit} real searches, saw {real} (blocked: {len(blocked)})"
    assert blocked, "the agent was asked for more searches than the limit, so some calls must be blocked"
    _ok(f"limit works: {real} real searches, {len(blocked)} blocked")


def check_threshold_fn(fn):
    assert fn(("fraction", 0.85), 128000) == 108800
    assert fn(("tokens", 170000), 128000) == 170000
    assert fn(("messages", 50), 128000) is None, "message-count triggers have no token threshold: return None"
    _ok("summarize_threshold_tokens handles fraction, tokens and messages")


def check_critic(schema, critique):
    fields = set(schema.model_fields)
    for f in ["approved", "quality_score", "missing_topics", "unsupported_claims", "missing_citations", "contradictory_evidence",
              "additional_research_tasks", "feedback"]:
        assert f in fields, f"schema is missing {f}"
    base = dict(approved=False, quality_score=5, missing_topics=[], unsupported_claims=[], missing_citations=[],
                contradictory_evidence=[], additional_research_tasks=[], feedback="x")
    schema(**base)   # a valid object must be accepted
    try:
        schema(**{**base, "quality_score": 55})
    except Exception:
        _ok("schema rejects quality_score outside 1-10")
    else:
        raise AssertionError("quality_score=55 must be rejected: it is a 1-10 whole number, not a percentage")
    assert not critique.approved, "the sample draft is badly flawed; a good critic must not approve it"
    text = json.dumps(critique.model_dump()).lower()
    hits = {
        "global-vs-India (35% EU figure)": "35%" in text or "europe" in text or "global" in text,
        "uncited subsidy claim": "subsid" in text or "e-drive" in text,
        "overstated heat claim (5% vs 15-25%)": "5%" in text or "15" in text,
        "missing charging coverage": "charging" in text,
    }
    for k, v in hits.items():
        print(("✅ " if v else "⚠️  missed: ") + k)
    assert sum(hits.values()) >= 3, "the critic should catch at least 3 of the 4 planted flaws; improve CRITIC_PROMPT"
    assert len(critique.additional_research_tasks) <= 3
    _ok("critic caught the planted flaws")


def check_approval(workspace: Path, research_id: str, mode: str):
    run = Path(workspace) / "research" / research_id
    log = run / "reviews" / "approved_additional_research.json"
    followups = list((run / "findings").glob("*followup-*.md"))
    if mode == "reject":
        assert not log.exists(), "rejected requests must NOT write the approval log"
        assert not followups, f"no follow-up research may run after a rejection, found {[f.name for f in followups]}"
        _ok("reject: tool never ran, no follow-up findings")
    else:
        assert log.exists(), "the approval log was not written, so the tool never ran"
        data = json.loads(log.read_text())
        assert data["tasks"], "no tasks logged"
        if mode == "edit":
            assert data["constraints"], "an edited run should carry reviewer constraints"
        _ok(f"{mode}: tool ran with {len(data['tasks'])} task(s)" + (f" and constraints {data['constraints']!r}" if data["constraints"] else ""))


def check_mcp(mcp_tools: dict, allowed: dict):
    for server, tools in mcp_tools.items():
        names = {t.name for t in tools}
        assert names == set(allowed[server]), f"{server}: expected exactly {sorted(allowed[server])}, got {sorted(names)}"
    _ok("only allow-listed MCP tools reach the agents")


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
