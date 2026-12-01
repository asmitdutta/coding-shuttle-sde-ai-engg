# Deep Agents Homework — The Kaveri ColdChain Research Desk

A two-part practical homework based on `01_deep_agents/deep_agents.ipynb`. You build, then harden, a multi-agent **research desk** for a
fictional Bengaluru cold-chain logistics company that must decide whether to electrify part of its refrigerated truck fleet.
Read **`STORY.md`** first: it is the client brief and the five requirements the desk must satisfy.

## Folder map

```
homework/
├── README.md                     this file
├── STORY.md                      the company, the problem, the requirements (shared by both parts)
├── hw_common.py                  provided helpers: model, Langfuse tracing, readable run printing, the shared BRIEF
├── data/kaveri_company_profile.md   the client's (fictional) internal data; copied into every run folder
├── part1/                        PART 1 — build the desk
│   ├── part1_foundations.ipynb   notebook with stubs, check cells and written questions
│   └── checks.py                 self-checks used by the notebook (do not edit)
├── part2/                        PART 2 — make it production-grade
│   ├── part2_production.ipynb
│   ├── checks.py
│   ├── desk_baseline.py          the Part 1 desk, working: Part 2's starting point
│   └── workspace/
│       ├── skills/               4 provided skills (students write 2 more)
│       ├── memory/               students write AGENTS.md here
│       └── research/sample-kaveri-draft/   synthetic draft with 4 planted flaws, for the critic exercise
└── instructor/                   NOT FOR STUDENTS: solutions and grading notes
```

## What each part covers

| | Topics from `deep_agents.ipynb` | Tasks |
|---|---|---|
| **Part 1** | tools · first Deep Agent · todo planning · subagent delegation · research workspace filesystem (backend, virtual root, permissions, file contracts) | 1 Tools · 2 First agent · 3 Todos · 4 Subagents · 5 Workspace filesystem · 6 Reflection |
| **Part 2** | skills and memory · checkpointer and budgets · summarization · critic with structured output · human approval · MCP servers | 1 Skills+memory · 2 Checkpointer+budgets · 3 Summarization · 4 Critic · 5 Approval · 6 MCP · 7 Capstone |

Each part is graded out of 100 (task points are in the notebook's first cell).

## Setup

From the repository root (the same environment as the lecture notebook):

```bash
uv sync                      # deepagents, langchain, langchain-openai, langgraph, tavily-python, langfuse, mcp adapters ...
```

Create `.env` (the notebooks find it by walking up from the notebook's folder):

```
OPENROUTER_API_KEY=...       # required
OPENROUTER_MODEL=openai/gpt-4o-mini   # optional
TAVILY_API_KEY=...           # required
LANGFUSE_PUBLIC_KEY=...      # recommended (tracing); without it the notebooks run untraced
LANGFUSE_SECRET_KEY=...
LANGFUSE_BASE_URL=...
DATABASE_URL=postgresql://...   # Part 2 Task 2 only; optional, falls back to an in-memory checkpointer
```

Open each notebook with its **own folder as the working directory** (the notebooks use paths relative to it): run Jupyter/VS Code on `part1/` or `part2/`.

## Working rules for students
- Replace every `# TODO` and `raise NotImplementedError`; do not edit check cells or `checks.py`.
- Run the check cell under each task; a `✅` is required before moving on.
- Written answers go in the markdown cell under each question, in your own words, 2–4 sentences.
- Submit the notebook with outputs, your `workspace/` folder (Part 1: `part1/workspace/research/<id>`; Part 2: `skills/`, `memory/`, and `research/<id>`), and a Langfuse trace link.
- Cost: a full Part 1 run is typically a few cents on `gpt-4o-mini`; Part 2 about 5–10× that. The notebooks keep briefs small and use the call limits students build.
