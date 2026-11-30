---
name: web-research
description: Use when gathering evidence from the open web - choosing queries, picking credible sources, extracting pages and saving findings.
---

# Web Research

1. Break the topic into 3-5 narrow queries. Vary wording; include a year when recency matters.
2. Run `search_web`. Shortlist results from primary or reputable publishers.
3. Run `extract_pages` on at most 3-4 URLs per query. Skip pages that only repeat other sources.
4. Save to the research folder before replying:
   - `sources/web_sources.json`: list of `{title, url, publisher, why_relevant}`
   - `findings/web_findings.md`: bullet findings, each followed by its source URL
5. Reply with: main findings (max 8 bullets), limitations, source count, file paths.
