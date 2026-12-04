# LangSmith monitoring sample

**What runs:** `langsmith/extract_and_verify.py` processes 3 fictitious case files. Each run is one trace with two child steps:
1. `ai_extract`: the LLM call (input documents, output JSON, tokens, latency, cost).
2. `code_verify`: the deterministic checks (no AI): quote found on the page, salary contract vs payslip, mandatory fields, dates.

**What the 3 cases are designed to show**
| Case | Designed situation | Expected result |
|---|---|---|
| case_01 | Clean documents | All green |
| case_02 | Payslip salary does not match the contract | Red: `salary_mismatch` |
| case_03 | No effective dismissal date, no payslip | Red: `missing_dismissal_date`, `missing_payslip` |

**What it shows about transparency:** for every case Chleo can open the trace and see the exact input, what the AI answered, which checks passed or failed and what it cost.

**Known limit to say out loud:** the checks prove a quote *exists*, not that the AI *interpreted* it correctly. Example: in case_03 a model could take the letter date (20 November) as the dismissal date and quote it correctly; the quote check passes. That is why the lawyer reviews and signs.

**Tokens and cost:** the script sends the token counts of every Gemini call to LangSmith. If LangSmith does not show a cost for the Gemini model automatically, calculate it from the tokens: input tokens × $0.30 / 1M + output tokens × $2.50 / 1M (Gemini 2.5 Flash, paid tier).

## Evidence (1 Dec 2026)
**Run type: `--mock --trace`.** The Gemini call could not be made on 1 Dec: every request returned HTTP 401 (the API key belonged to a Google Cloud project that had been deleted; a new key in a new project was not yet active). The traced runs therefore use a **simulated AI step** (fixed extraction) with the **real deterministic checks**, and are tagged `mock-llm`. **Update (Round 2):** the real Gemini runs were done on 2 Dec (3/3 cases correct, `screenshot_real_run.png`) and on 3 Dec (case_04 in the MVP, identical to the simulation).

The 4 failed traces in the project are the real Gemini attempts that returned 401: failures are visible too, which is part of the observability story.

| Screenshot | What it shows |
|---|---|
| `screenshot_traces.png` | Project overview: 6 succeeded / 4 failed traces, latency, cost $0.00 |
| `screenshot_trace_detail.png` | case_02 output: `salary_mismatch` flag, 4 green / 1 red |

Results (terminal):
| Case | Green | Red | Flags |
|---|---|---|---|
| case_01 | 5 | 0 | none |
| case_02 | 4 | 1 | salary_mismatch |
| case_03 | 3 | 2 | missing_dismissal_date, missing_payslip |
