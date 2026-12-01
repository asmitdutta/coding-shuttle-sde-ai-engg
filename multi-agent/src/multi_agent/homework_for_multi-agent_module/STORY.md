# Homework story — The Research Desk at Kaveri ColdChain

## Who they are
**Kaveri ColdChain** is a (fictional) Bengaluru logistics company with 640 refrigerated trucks. They move vaccines for
pharma distributors, milk for dairy co-operatives, and groceries for quick-commerce dark stores. Diesel is 38% of their
operating cost, so when the government started subsidising electric trucks the founder's inbox filled up with vendor pitches.

## What happened
Priya Raman, the COO, has six weeks until the board meets. The board wants a yes/no/maybe on converting about 100
trucks to electric refrigerated vehicles by FY2028. Her small strategy team cannot read hundreds of reports, so she
has hired **you** as an AI engineer to build a **research desk**: a team of AI agents that investigates the question,
keeps its evidence in files she can audit, and produces a cited board memo.

Her requirements, in her own words:

1. *"Show me your sources. Every number needs a URL I can click."*
2. *"Do not mix up India with the rest of the world. Last year an analyst quoted a European study as if it were ours."*
3. *"I do not want a surprise cloud bill. Put hard limits on what the agents can spend."*
4. *"If the agents want to do extra research after a review, I approve it first."*
5. *"Our pharma customers audit us. I need to see what the agents did, step by step."* (that is why you trace with Langfuse)

## The two homework parts

| | Part 1 — Build the desk | Part 2 — Make it production-grade |
|---|---|---|
| Story beat | Week 1: a working prototype that researches and saves evidence | Weeks 2–5: governance, quality control and integrations |
| Topics | Tools, a first Deep Agent, todo planning, subagent delegation, the research workspace filesystem | Skills and memory, checkpointer and budgets, summarization, a critic agent, human approval, MCP servers |
| Folder | `part1/` | `part2/` |

Part 2 starts from a working desk (`part2/desk_baseline.py`), so you can start it even if you did not finish Part 1.

## The brief the desk must answer (used in both parts)

> Should Kaveri ColdChain electrify about 15% of its refrigerated fleet by FY2028?
> Dimension A (web): Indian market evidence — electric reefer truck prices, total cost of ownership versus diesel,
> subsidies (PM E-DRIVE and state EV policies), charging availability.
> Dimension B (scholarly): technical feasibility — range under refrigeration load, battery performance in 40 °C+ heat,
> refrigeration energy draw, and compliance for 2–8 °C pharma transport.
