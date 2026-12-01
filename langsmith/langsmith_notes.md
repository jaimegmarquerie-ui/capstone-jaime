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

## Evidence
- LangSmith project link: *(paste shared link)*
- Screenshots: *(add `langsmith/screenshot_traces.png`, `langsmith/screenshot_trace_detail.png`)*
- Results table (from the terminal):

| Case | Green | Red | Flags | Field accuracy |
|---|---|---|---|---|
| case_01 | | | | |
| case_02 | | | | |
| case_03 | | | | |
