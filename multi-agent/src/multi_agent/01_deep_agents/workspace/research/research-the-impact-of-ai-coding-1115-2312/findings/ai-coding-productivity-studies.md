# AI Coding Assistants, Coding Agents and Developer Labour: Evidence File

Slug: ai-coding-productivity-studies
Compiled from searches restricted to scholarly/institutional domains (arXiv, SSRN, NBER, DOI, World Bank, ACM, etc.).
**Reading note:** entries marked **[PRIMARY-EXTRACTED]** were read directly from the abstract/paper page.
Entries marked **[SECONDARY]** are reported only as cited by another paper in the corpus; their effect sizes are
quoted *as reported by the citing source* and were not independently verified by extracting the original.

---

## 1. Peng, Kalliamvakou, Cihon & Demirer (2023) — GitHub Copilot RCT **[PRIMARY-EXTRACTED]**
- **Claim supported:** AI pair programming substantially reduces time on a well-scoped, greenfield task; effects are
  largest for less-experienced developers (heterogeneity, Q1/Q2).
- **Full citation:** Peng, S., Kalliamvakou, E., Cihon, P., & Demirer, M. (2023). *The Impact of AI on Developer
  Productivity: Evidence from GitHub Copilot.* arXiv:2302.06590.
- **Venue & peer-review status:** arXiv preprint (not peer-reviewed). **VENDOR-CONFLICTED:** authors affiliated with
  GitHub/Microsoft; the tool studied is the authors' employer's product.
- **Sample & setting:** controlled experiment, Spring 2022; 95 recruited software developers asked to implement an HTTP
  server in JavaScript as quickly as possible; treatment = access to GitHub Copilot.
- **Reported effect sizes:** treated group completed the task **55.8% faster** (95% CI **21%–89%**); mean completion
  time **71.17 min** (treated) vs **160.89 min** (control) conditional on completion; t-test p = **0.0017**.
  No statistically significant difference in task *completion rate*. Heterogeneity: developers with **less programming
  experience, older programmers, and those who program more hours per day benefited the most**. Four outliers >300 min,
  all in the control group.
- **URL/DOI:** https://arxiv.org/abs/2302.06590
- **Caveats (author-stated / evident):** short, artificial single task; self-selected volunteers; completion-rate null
  suggests speed gains partly reflect abandonment/quality trade-offs; vendor authorship; not a workplace field setting.
  Note: several secondary sources mis-state the language as "Java" — the paper says JavaScript.

## 2. Becker, Rush, Barnes & Rein (2025) — METR RCT on experienced OSS developers **[PRIMARY-EXTRACTED]**
- **Claim supported:** On mature codebases by developers who know them well, early-2025 AI tools **slowed** developers
  down, contradicting forecasts (Q1, Q2, Q5). Key evidence for the "perception–reality gap".
- **Full citation:** Becker, J., Rush, N., Barnes, E., & Rein, D. (2025). *Measuring the Impact of Early-2025 AI on
  Experienced Open-Source Developer Productivity.* arXiv:2507.09089 (METR).
- **Venue & peer-review status:** arXiv preprint (v1 12 Jul 2025, v2 25 Jul 2025); **non-vendor, non-profit research
  lab (METR)** — no tool-vendor funding disclosed on the page.
- **Sample & setting:** RCT; **16 experienced open-source developers**, **246 tasks**, in **mature projects** where they
  had on average **5 years** prior experience; AI tools at the Feb–Jun 2025 frontier (mainly Cursor Pro with
  Claude 3.5/3.7 Sonnet). Randomisation at task level (allow/disallow AI).
- **Reported effect sizes:** AI **increased** completion time by **19%** (a slowdown). Developers *forecast* a
  **24% reduction** in completion time; after the study they estimated AI had reduced their time by **20%**.
  Expert predictions contradicted: economists forecast **39% shorter**, ML experts **38% shorter**. The authors test
  **20 properties** of the setting as candidate explanations and report the slowdown is robust.
- **URL/DOI:** https://arxiv.org/abs/2507.09089
- **Caveats (author-stated):** small N (16 developers); selected population of highly expert maintainers in repos they
  know deeply; early-2025 tool generation; authors concede "the influence of experimental artifacts cannot be entirely
  ruled out"; cannot generalise to less-experienced developers, unfamiliar codebases, or later tools.

## 3. Cui, Demirer, Jaffe, Musolff, Peng & Salz (2025) — Three field experiments (Microsoft, Accenture, Fortune 100) **[PRIMARY-EXTRACTED]**
- **Claim supported:** In real workplace settings AI coding assistants raise throughput; **less-experienced developers
  adopt more and gain more** — the strongest large-scale field evidence on heterogeneity (Q1, Q2).
- **Full citation:** Cui, Z., Demirer, M., Jaffe, S., Musolff, L., Peng, S., & Salz, T. (2025). *The Effects of
  Generative AI on High-Skilled Work: Evidence from Three Field Experiments with Software Developers.* SSRN Working
  Paper No. 4945566 (written 20 Aug 2025; posted 5 Sep 2024, revised 21 Aug 2025).
- **Venue & peer-review status:** SSRN working paper — **not peer-reviewed**. **VENDOR/EMPLOYER-CONFLICTED:** co-authors
  affiliated with Microsoft Research and Microsoft; the trials were *run by the companies as part of their ordinary
  course of business* (not designed by independent researchers).
- **Sample & setting:** RCTs at **Microsoft, Accenture, and an anonymous Fortune 100 company**; combined **4,867
  developers**; random subset given access to an AI code-completion assistant.
- **Reported effect sizes:** **26.08% increase in completed tasks** (SE: **10.3%**) pooled across the three
  experiments; the paper explicitly says "each experiment is noisy and results vary across experiments". Less
  experienced developers had **higher adoption rates and greater productivity gains**. A review in the corpus reports
  additional outcomes from the same paper — **14% increase in code updates**, **38% increase in times code compiled**,
  "no quality loss reported" — **[SECONDARY]**, quoted as cited, not verified.
- **URL/DOI:** https://doi.org/10.2139/ssrn.4945566 (abstract: https://papers.ssrn.com/abstract=4945566)
- **Caveats:** pooled SE is large relative to the point estimate (26.08% ± 10.3%); heterogeneity across the three
  experiments; employer-run designs with possible contamination/anticipation; short observation windows; publication
  status not peer-reviewed; SSRN page reported 0 citations at time of access.

## 4. Google enterprise RCT — Paradis et al. (2025) **[SECONDARY]**
- **Claim supported:** A ~21% time saving on a complex, enterprise-grade task — intermediate between the Copilot lab
  result and METR's slowdown, consistent with task-complexity heterogeneity (Q1).
- **Full citation (as cited):** Paradis et al. (2025), reported in *Developer Productivity with GenAI* (arXiv:2510.24265).
- **Venue & peer-review status:** unknown/unverified here; cited via a secondary review. **[NOT verified]**
- **Sample & setting (as cited):** RCT with **96 full-time Google engineers**; a complex, enterprise-grade coding task.
- **Reported effect size (as cited):** AI assistance reduced time spent on the task by **approximately 21%**.
- **URL/DOI:** https://arxiv.org/html/2510.24265v1 (secondary source)
- **Caveats:** primary paper not extracted in this pass; treat the 21% figure as second-hand; single firm, single task.

## 5. Chatterjee et al. — ANZ Bank Copilot field study **[SECONDARY]**
- **Claim supported:** A bank setting also finds a positive but smaller-than-lab effect, consistent with
  context dependence (Q1).
- **Full citation (as cited):** Chatterjee et al., discussed in *Dear Diary* (arXiv:2410.18334) as a study of GitHub
  Copilot with programmers at ANZ bank.
- **Venue & peer-review status:** unknown/unverified here (secondary citation).
- **Sample & setting (as cited):** programmers at ANZ bank completing programming tasks.
- **Reported effect size (as cited):** developers with Copilot spent statistically significantly less time, "average
  productivity boost of **42.36%**".
- **URL/DOI:** https://arxiv.org/html/2410.18334v1 (secondary source)
- **Caveats:** figure is quoted from a citing paper; primary design, N and quality measures unverified.

## 6. "Dear Diary" RCT + diary study (2024) **[PRIMARY-EXTRACTED]**
- **Claim supported:** AI coding tools change developers' *beliefs* and work practices more reliably than they change
  trust in output — relevant to task composition and to "what work remains" (Q3), and to deskilling/scrutiny (Q2).
- **Full citation:** *Dear Diary: A randomized controlled trial of Generative AI coding tools in the workplace* (2024),
  arXiv:2410.18334. (Author list not captured in the extracted abstract.)
- **Venue & peer-review status:** arXiv preprint (not peer-reviewed). Corporate co-authorship likely (study run inside
  "a large multinational software company") — potential vendor/employer interest; flag as conflicted-adjacent.
- **Sample & setting:** mixed methods — surveys, an RCT, and a **three-week diary study** inside a large multinational
  software company (N not stated in the abstract).
- **Reported effect sizes:** introduction and sustained use **significantly increased** perceived usefulness and
  enjoyment of the tools, but **views on trustworthiness of AI-generated code remained unchanged**; **84%** of
  participants reported positive changes in daily work practices; **66%** reported shifts in feelings about their work
  (from increased enthusiasm to heightened awareness of needing to stay current). Also documents unexpected uses:
  **replacing web searches** and **creative ideation**.
- **URL/DOI:** https://arxiv.org/abs/2410.18334
- **Caveats:** self-reported/perception outcomes, not objective productivity; 3-week horizon; single firm; small-N RCT
  component; selection into a novel-tool trial.

## 7. Vaithilingam et al. (2022) and Tong (2025) — null/negative replications **[SECONDARY]**
- **Claim supported:** Not all controlled studies find gains: one finds higher task-failure rates and no significant
  time improvement; METR's result is attributed as a 19% slowdown (Q1).
- **Full citation (as cited):** Vaithilingam et al. (2022) and Tong (2025), as summarised in *Developer Productivity with
  GenAI* (arXiv:2510.24265).
- **Venue & peer-review status:** Vaithilingam et al. (2022) appears in a peer-reviewed ACM venue (CHI EA per the
  evidence table in arXiv:2606.12986); Tong (2025) = METR study (preprint). Cite with care.
- **Sample & setting (as cited):** Vaithilingam et al. — controlled user study of Copilot usability; Tong (2025) —
  METR RCT (see entry 2).
- **Reported effect sizes (as cited):** "higher task-failure rates and no significant improvement in completion time";
  developers "completed tasks **19% slower** when using AI" in the METR setting.
- **URL/DOI:** https://arxiv.org/html/2510.24265v1
- **Caveats:** second-hand summaries; the 19% figure duplicates entry 2.

## 8. Code-quality / churn and stability evidence: DORA (2024), GitClear/Harding & Kloster (2024) **[SECONDARY]**
- **Claim supported:** Throughput gains may be offset by rework and instability — central to the "net effect" question
  and to quality caveats (Q1, Q5).
- **Full citation (as cited):** DORA (2024) *Accelerate State of DevOps* survey; Harding & Kloster (2024) GitClear
  analysis — both as tabulated in arXiv:2605.01160.
- **Venue & peer-review status:** DORA = industry research programme (survey-based, not peer-reviewed);
  GitClear = **vendor-adjacent** code-analytics firm report (not peer-reviewed).
- **Sample & setting (as cited):** DORA ~**3,000** survey respondents; GitClear **153 million changed lines** of code.
- **Reported effect sizes (as cited):** **25% increase in AI adoption ↔ 7.2% decrease in delivery stability** and
  **1.5% decrease in throughput** (DORA); code churn **projected to double by 2024** with decreased code reuse
  (GitClear). Satellite-telemetry claim also cited in the corpus: **98% increase in merged pull requests with 91%
  increase in review time** across 10,000+ developers **[SECONDARY, source not identified — do not cite]**.
- **URL/DOI:** https://arxiv.org/html/2605.01160v1 (secondary); https://arxiv.org/html/2606.12986v1
- **Caveats:** survey correlations, not causal; GitClear is a commercial code-analytics vendor with an interest in
  churn metrics; the pull-request/review-time figure has no traceable primary source in this corpus.

## 9. Security/quality of AI-generated code **[SECONDARY]**
- **Claim supported:** Quality risk is material: roughly **40% of generated programs in security-sensitive scenarios were
  vulnerable**, and users with AI assistance wrote *less secure* code while feeling *more confident* (Q2 deskilling,
  Q5).
- **Full citation (as cited):** summarised in *The Rise of AI-Native Software Engineering* (arXiv:2606.12986); primary
  studies not identified in this pass.
- **Venue & peer-review status:** unknown/unverified — cite the underlying papers before relying on this.
- **Sample & setting:** not captured.
- **Reported effect sizes (as cited):** ~**40%** vulnerable programs in security-sensitive scenarios; overconfidence
  effect.
- **URL/DOI:** https://arxiv.org/html/2606.12986v1
- **Caveats:** second-hand, no primary citation captured; "40%" should be treated as indicative only.

## 10. World Bank — AI and Services-Led Growth: Evidence from Indian Job Adverts (India-specific) **[PRIMARY-EXTRACTED]**
- **Claim supported:** India-specific labour-demand evidence. India shows rapid growth in AI-skill demand, concentrated in
  professional services/IT; AI-skill growth is associated with *negative* establishment-level growth in non-routine task
  intensity — an equalising-but-possibly-adverse force for high-skill Indian services work (Q4).
- **Full citation:** World Bank policy research paper, *AI and Services-Led Growth: Evidence from Indian Job Adverts*
  (authors not captured on the extracted page; year ≈2023 from the document path).
- **Venue & peer-review status:** **World Bank institutional working paper** — institutional report, not peer-reviewed.
- **Sample & setting:** large-scale Indian online **job-advert** corpus; establishment-level analysis of AI-related
  hiring and task content. (Exact N not captured in the extracted passage.)
- **Reported effect sizes:** "A **1% higher growth rate in AI hiring** at the establishment level leads to a reduction
  in the growth rate of **non-routine task intensity of 6–7 standard deviations**" (as stated in the paper — note this
  unusually large magnitude is worth scrutiny). Also: India's AI-skill demand took off around **2016**, similar to or
  faster than advanced economies; AI role titles dominated by "Software Developer", "Data Analyst", "Technical Lead",
  "Technical Architect"; result "could be consistent with a rise in outsourcing of AI work to India".
- **URL/DOI:** https://thedocs.worldbank.org/en/doc/79e00908bd79275e6c22be34483dd91b-0050022023/original/akai.pdf
- **Caveats:** job adverts measure *demand postings*, not employment or productivity; AI-hiring proxies are noisy;
  the SD-sized coefficient is implausibly large and suggests scaling/interpretation issues; authors themselves say it
  "remains to be seen" whether effects are transition costs or persistent.

## 11. World Bank — Co-Worker, Coach, or Competitor: AI and Digitally Delivered Services (offshore/outsourcing) **[PRIMARY-EXTRACTED]**
- **Claim supported:** The clearest institutional statement on **offshore/outsourcing** implications: AI disproportionately
  helps lower-skilled workers, making offshore teams *more* competitive; but net software-engineering gains are modest
  once rework is counted (Q1, Q3, Q4).
- **Full citation:** World Bank institutional report, *Co-Worker, Coach, or Competitor: How AI Is Transforming the
  Future of Digitally Delivered Services* (includes **Box CS3.7 "Upskilling software developers for outsourcing in an
  AI-enabled world"** and **Box CS3.1 "AI and productivity of software engineers"**).
- **Venue & peer-review status:** **World Bank institutional report** — not peer-reviewed; synthesises others' studies.
- **Sample & setting:** global policy analysis; global outsourcing sector revenue **>US$700bn**; Accenture, TCS, Infosys
  and Capgemini together ≈**US$135bn** revenue and **2 million** employees worldwide in 2024.
- **Reported effect sizes:**
  - AI increases new code generation by **30%–40%**, raises rework by **15%–25%** (figure labels also show 20%–30% in
    the box text), giving **net software-engineering productivity gains of ~15%** (figure band 15%–20%).
  - Task complexity breakdown: low-complexity **+35%–40%**; high-complexity **+0%–10%**; legacy/constrained
    **+10%–15%**; complex new projects **+15%–20%**.
  - Attribution: "According to a **Stanford study of 100,000 software engineers in 500 companies across the globe**" —
    note the report does *not* give a primary citation, so this must be traced before external use.
  - Stated mechanism for offshore: AI "disproportionately improves the performance of lower-skilled workers on tasks
    such as coding and customer service… making offshore teams even more competitive as productivity goes up and human
    labor costs remain low". Also: GenAI coding tools "shown to increase the number of developers in a country"
    (citing Quispe and Grijalba 2023); predicts that AI will replace developers within 1–2 years are **not** supported.
- **URL/DOI:** http://documents1.worldbank.org/curated/en/099112525160528750/txt/P505350-7fe90098-b82b-47a4-9f4f-7048c70ead40.txt
- **Caveats:** institutional synthesis, no own identification strategy; internal inconsistency between the box text
  (rework 20–30%) and the figure (15–25%) for the same claim; the "Stanford 100,000 engineers" source is uncited;
  rework and net-gain bands are presented without confidence intervals.

## 12. World Bank — World Development Report 2026 Concept Note **[PRIMARY-EXTRACTED]**
- **Claim supported:** Framing only: parts of the AI value chain "can be produced offshore in countries with abundant and
  lower-cost STEM workers, like India, raising demand for labor in these countries"; India has one of the highest shares
  of new jobs demanding AI skills; but "the evidence so far is mixed" (Q4).
- **Full citation:** World Bank, *World Development Report 2026 — Concept Note* (2026).
- **Venue & peer-review status:** **institutional concept note**, not a study; not peer-reviewed.
- **Sample & setting:** none (agenda document).
- **Reported effect sizes:** none quantitative; cites Stapleton and O'Kane (2021) that ML deployment increased offshoring
  of services from the UK to lower-income countries **[SECONDARY]**.
- **URL/DOI:** https://thedocs.worldbank.org/en/doc/1e4e52502104a331fb42cba0d4afa995-0050062026/original/WDR2026-Concept-Note.pdf
- **Caveats:** not evidence of effects; use only for framing/agenda-setting.

## 13. Review — "AI and jobs. A review of theory, estimates, and evidence" **[PRIMARY-EXTRACTED, SECONDARY numbers]**
- **Claim supported:** Synthesises the coding-task literature into a pattern: **significant speed gains, mixed/neutral
  quality effects, disproportionate benefit to less-experienced users** — the best single cross-study summary (Q1–Q3).
- **Full citation:** *AI and jobs. A review of theory, estimates, and evidence* (arXiv:2509.15265). (Author not captured.)
- **Venue & peer-review status:** arXiv preprint review — not peer-reviewed, but independent (non-vendor).
- **Sample & setting:** literature review.
- **Reported effect sizes (as reported in the review):** for Cui et al. (2025): "increase of **26% in weekly number of
  completed tasks** by developer; **14% increase in code updates** and **38% increase in times code compiled**"; no
  quality loss reported; "less-experienced gained more, **narrowing experience gaps**". For Peng et al.: "**55% faster**"
  and "no significant difference" in completion/quality. Note: the review describes the Peng et al. task as "HTTP server
  in **Java**" — the primary paper says **JavaScript** (an error in the review).
- **URL/DOI:** https://arxiv.org/html/2509.15265v1
- **Caveats:** review, not new data; contains at least one factual error on the Peng et al. task language, so treat its
  secondary details with caution.

## 14. Review — "Developer Productivity with GenAI" (arXiv:2510.24265) **[PRIMARY-EXTRACTED, SECONDARY numbers]**
- **Claim supported:** Explicitly frames "the evidence of GenAI's impact on productivity remains mixed"; useful for the
  limits section (Q5) and for juxtaposing 55.8% / ~21% / 19% / null results.
- **Full citation:** *Developer Productivity with GenAI* (arXiv:2510.24265). (Author not captured.)
- **Venue & peer-review status:** arXiv preprint review; non-vendor.
- **Sample & setting:** literature review.
- **Reported effect sizes (as reported):** Peng et al. "up to **55.8% faster**"; Paradis et al. (Google) "approximately
  **21%**" reduction in time; Tong (METR) "**19% slower**"; Vaithilingam et al. — higher failure rates, no significant
  time improvement.
- **URL/DOI:** https://arxiv.org/html/2510.24265v1
- **Caveats:** review only; "up to 55.8%" slightly misstates Peng et al., which reports 55.8% as the *average* reduction.

## 15. Review — "The Rise of AI-Native Software Engineering: Implications for Practice, Education, and the Future Workforce" **[PRIMARY-EXTRACTED, SECONDARY numbers]**
- **Claim supported:** The only corpus source that systematically tabulates *workforce/labour* findings alongside
  productivity and quality; useful for Q3 but not itself an employment study (Q3, Q5).
- **Full citation:** *The Rise of AI-Native Software Engineering: Implications for Practice, Education, and the Future
  Workforce* (arXiv:2606.12986).
- **Venue & peer-review status:** arXiv preprint review; identifier format indicates a 2026 submission — **date not
  independently verified**.
- **Sample & setting:** systematic-style evidence table (~23+ studies).
- **Reported effect sizes (as reported):** METR "experienced devs ~**19% slower** on mature repos yet believed they were
  faster"; "no reliable time/success improvement in some settings"; "large hidden verification and editing costs";
  Vaithilingam et al. (2022, ACM CHI EA) — "Copilot did not improve time/success, yet most preferred it as a starting
  point"; ~**40%** of generated programs vulnerable in security-sensitive scenarios.
- **URL/DOI:** https://arxiv.org/html/2606.12986v1
- **Caveats:** review; 2026-dated identifier unverified; its "Workforce, Labor & Roles" rows did **not** surface any
  India- or offshore-specific quantitative study — itself a finding.

## 16. Review — "The Productivity-Reliability Paradox" (arXiv:2605.01160) and "Pre-AI Baseline" (arXiv:2603.06050) **[PRIMARY-EXTRACTED, SECONDARY numbers]**
- **Claim supported:** Reinforces the perception–reality gap and the throughput-vs-stability trade-off; explicitly warns
  against comparing the 26.08% pooled estimate with METR's 19% slowdown as if they were one experiment (Q1, Q5).
- **Full citation:** *The Productivity-Reliability Paradox: Specification-Driven Governance for AI-Augmented Software
  Development* (arXiv:2605.01160); *Pre-AI Baseline: Developer IDE Satisfaction and Tool Autonomy in 2022*
  (arXiv:2603.06050).
- **Venue & peer-review status:** arXiv preprints; identifiers indicate 2026 — **dates unverified**; non-vendor.
- **Sample & setting:** reviews/position papers.
- **Reported effect sizes (as reported):** "individual-level productivity gains of **20–56%** on well-scoped tasks"
  versus a **19%** slowdown in the most rigorous RCT; METR developers forecast **24%** speedup but measured **19%**
  slower; multi-firm SSRN study **26%** more tasks with larger gains for less-experienced engineers.
- **URL/DOI:** https://arxiv.org/html/2605.01160v1 ; https://arxiv.org/html/2603.06050v1
- **Caveats:** secondary; the "20–56%" range is a synthesised band, not a reported estimate from any single study.

## 17. ACM commentary on METR (2025/2026) **[PRIMARY-EXTRACTED]**
- **Claim supported:** Accessible confirmation of the METR perception–reality gap from a professional-society venue (Q5).
- **Full citation:** "The Real Cost of AI Code Shows Up 30 Days Later", *Communications of the ACM* blog.
- **Venue & peer-review status:** **editorial blog commentary** — not peer-reviewed research.
- **Sample & setting:** commentary on the 16-developer METR RCT.
- **Reported effect sizes:** expected **~24%** faster; measured **19% slower**.
- **URL/DOI:** https://cacm.acm.org/blogcacm/the-real-cost-of-ai-code-shows-up-30-days-later
- **Caveats:** commentary; itself notes "The study is small and the authors list real caveats."
  **Caution:** the CACM blog is outside the strict domain allow-list used for search; it surfaced as a result and is
  labelled here as commentary, not as scholarly evidence.

## 18. Adoption baseline, incl. India **[PRIMARY-EXTRACTED via secondary]**
- **Claim supported:** Adoption is near-universal among large-firm developers, including in India — so labour-market
  effects are about *intensity and task reallocation*, not diffusion (Q3, Q4).
- **Full citation:** GitHub 2024 developer survey as cited in *DevLicOps: A Framework for Mitigating Licensing Risks in
  AI-Generated Code* (arXiv:2508.16853).
- **Venue & peer-review status:** arXiv preprint, practitioner-oriented; the underlying figure is a **vendor survey
  (GitHub)** — conflicted and not peer-reviewed.
- **Sample & setting:** developers at large corporations in the **US, Brazil, Germany and India**.
- **Reported effect sizes:** **97%** of developers working in large corporations in those four countries now use AI
  coding assistants at work (as cited).
- **URL/DOI:** https://arxiv.org/html/2508.16853v1
- **Caveats:** vendor survey, self-reported, no sampling frame disclosed in the citing page; India is one of four named
  countries, which is the *only* India-specific adoption datapoint found.

---

# Evidence gaps

1. **No India-specific, peer-reviewed study of AI coding assistants and Indian IT-services employment was found.**
   Two differently worded searches (one explicitly India/outsourcing-focused) returned only (a) the World Bank
   *Indian Job Adverts* working paper, which measures AI-*skill demand* in postings rather than coding-assistant
   productivity or employment, and (b) World Bank report boxes that discuss outsourcing qualitatively. There is **no**
   RCT, quasi-experiment or firm-level study on Indian developer productivity, TCS/Infosys/Cognizant-type employers,
   or offshore delivery-centre task composition. This absence is itself a substantive finding.
2. **No study in this corpus measures actual employment, hiring or wage outcomes from AI coding assistants.** All
   labour-demand statements are either (i) extrapolations from productivity point estimates, (ii) survey perceptions,
   or (iii) World Bank/analyst projections. The "MIT/NBER production-hierarchy event study on 100,000+ GitHub
   developers" is mentioned repeatedly in the corpus but its primary citation was **not** captured — trace before use.
3. **Entry-level/junior evidence is indirect.** The heterogeneity finding is consistently that *less-experienced
   developers gain more* (Peng et al.; Cui et al.), which cuts both ways for juniors: higher relative productivity vs.
   reduced need to hire them. No paper here models that trade-off, and no study measures skill formation or deskilling
   longitudinally — the deskilling case rests on quality/security findings (~40% vulnerable programs, unchanged trust)
   rather than direct learning-outcome measurement.
4. **Vendor and employer conflicts are pervasive in the headline numbers.** The 55.8% figure is from a GitHub/Microsoft
   preprint; the 26.08% figure comes from employer-run trials with Microsoft co-authors and a pooled SE of 10.3%; the
   DORA and GitClear figures are industry/vendor analyses. The only non-vendor RCT in the corpus (METR) points the
   opposite direction. None of the top five studies is peer-reviewed.
5. **Horizons are short and tasks narrow.** Every RCT here covers hours-to-weeks on isolated tasks or tickets; none
   captures multi-month project effects, rework arriving 30+ days later, or equilibrium effects on team composition.
6. **Several corpus items carry unverified 2026 arXiv identifiers** (2603.06050, 2605.01160, 2606.12986, 2609.04681)
   and were used only as secondary summaries; their dates and provenance should be checked before citation.
