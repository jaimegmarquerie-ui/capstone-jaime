# Use case definition (Round 2)

## 1. Client and problem
**Client (fictitious):** Chleo, managing partner of *Lexora Laboral*, a 6-person employment-law firm in Madrid, ~21 new dismissal cases a month. Her fear: AI is a black box, and a wrong fact or a missed deadline can lose a case.

**Problem:** a typical dismissal file has 15–25 documents and 60–90 pages (dismissal letter, contract, 12 payslips, employment history, collective agreement, emails). A lawyer spends **2.3–2.9 h (central 2.6 h)** reading and cross-checking it. Errors are costly: the deadline to challenge a dismissal is only 20 business days, and salary mistakes change the compensation. Spanish courts have already sanctioned lawyers for AI-invented content, and the Bar Council (CGAE, Circular 3/2026) reminds them they must verify AI output. Sources: `research/case_file_volume_and_time.md`, `research/sector_research.md`, `data/raw/`.

## 2. The use case: verified case file
**Principle:** the AI reads and proposes → code checks → the lawyer reviews what is red and approves.

| Step | Who | What |
|---|---|---|
| 1 | Lawyer | Selects the client's case file |
| 2 | AI (Gemini) | Extracts key facts, each with the literal quote and page |
| 3 | Code | Checks each quote exists on that page and contains the value; cross-checks payslip vs. contract and contract vs. collective agreement (finds salary differences: money for the client); calculates the 20-business-day deadline; reports which pages were used |
| 4 | Lawyer | Reviews only red items (and greens marked as doubtful), writes their name, approves |
| 5 | Output | Approved case file (Markdown) with fields, quotes, pages, status, coverage, reviewer, date |

## 3. Users and value
| User | Value |
|---|---|
| Lawyers | From 2.6 h to ~0.75 h per file (central; range 0.5–1.0 h, to be measured in the pilot) |
| Chleo | Every fact traceable to its source; record of who approved; no missed deadlines |
| Client (worker) | Faster first advice; salary differences detected (e.g. €700/year in case_04) |

## 4. Proof of concept and MVP (what exists and works)
| Piece | Evidence |
|---|---|
| **n8n POC** (inquiry triage, Round 1) | `n8n/workflow.json`, screenshots, offline run `n8n/test_run_output.json`. In the 1 Dec run the AI step returned a fixed answer (Gemini key error); the real Gemini call is proven in LangSmith and the MVP |
| **LangSmith** (traced AI extraction) | Real Gemini run, 3/3 cases correct on 2 Dec 2026 (`langsmith/screenshot_real_run.png`) |
| **MVP** (Streamlit app) | `mvp/`; **25/25 automated tests passed on the student's laptop** (2 Dec 2026); documentation `mvp/mvp_documentation.md` |
| **Demo case** | `case_04`: 28 pages, two traps (payslip 1,540 vs. contract 1,600; salary below the agreement minimum → €700/year difference) and one distractor (letter date vs. effect date); deadline 11/12/2026, URGENT |
| **Video** | [`demo_video.mp4`](../demo_video.mp4) in the repo root: 2:18, no sound. Part 1 (0:00) is the POC: n8n, LangSmith and the real Gemini run. Part 2 (1:17) is the MVP captured live on 4 Dec 2026: case_04, page-19 quote, approval locked until both red items are reviewed |

## 5. Success metrics (for the pilot)
| Metric | Target |
|---|---|
| Preparation time per file | ≤ 1 h (central target 0.75 h) |
| Mandatory fields correct (vs. answers written by a lawyer blind to the AI output) | ≥ 90 % |
| Invented data accepted | 0 |
| Missed deadlines | 0 |
| False alarms (red items that were correct) | ≤ 20 % |
| Weekly use in week 6 | All dismissal files of the pilot lawyer |

## 6. Out of scope (decisions, not omissions)
- **Legal research** (laws and case law): other tools already do it; we integrate with them instead of rebuilding it (see `strategic_plan.md`, growth annex, phase 3).
- Legal advice to clients; filing anything without a lawyer's approval; deciding whether to take a case.
- PDF/OCR, regional holidays and part-time comparisons: phase 1 of the growth annex.

## 7. Positioning
Tools from €20–100/month (Maite.ai, LAIER, Iberley, Lexis+ AI) already organise files and extract dates. This use case does not compete with them: it adds the **verification layer** (every fact checked against its source by code, exact cross-document calculations, fail-safe deadline, coverage report, mandatory approval with a record). A Stanford study found leading legal research tools hallucinate 17–33 % of the time (Magesh et al., *Journal of Empirical Legal Studies*, 2025), which shows why checking matters even with expensive tools (note: it measured legal research in the US, not data extraction from files).
