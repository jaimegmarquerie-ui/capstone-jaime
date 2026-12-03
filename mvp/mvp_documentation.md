# MVP · Verified case file (Round 2)

**What it does.** A lawyer at Lexora Laboral (fictitious 6-person employment-law firm, Madrid) picks a dismissal case file. The app shows every key fact extracted by the AI **with its literal quote and page**, re-checks everything with deterministic code, computes the filing deadline, reports which pages were used, and only lets the lawyer approve once every red item has been reviewed.

**Principle:** the AI reads and proposes → code checks → the lawyer reviews what is red and approves.

## How to run
```bash
pip install -r requirements.txt
streamlit run mvp/app.py        # from the repo root; opens in the browser
python mvp/test_mvp.py          # acceptance tests (mock mode, no AI calls, no keys)
```

## The three modes
| Mode | What it does | Internet / keys |
|---|---|---|
| **Resultados guardados** (default) | Shows the last **real** AI analysis of the case, with model, date and time. | Not needed |
| **Simulado (solo pruebas, sin IA)** | Offline simulation used by the tests. Clearly labelled; never presented as AI output. | Not needed |
| **IA real (Gemini)** | Calls Gemini through `langsmith/extract_and_verify.py` (LangSmith tracing kept) and saves the result for "Resultados guardados". | Gemini + LangSmith keys in `.env` |

**Honesty rules for cached results**
- Only real AI results are cached (`mvp/cached_results/<case>.json`); trying to cache a mock result raises an error.
- The cache stores the AI extraction, the model, the timestamp and a SHA-256 hash of the case file. If the file changes, the cached result is rejected ("El expediente ha cambiado…").
- The checks are **always re-run** on the cached extraction: a cached result is never trusted blindly.
- No keys or URLs are stored. Errors show only the model name and HTTP status.

## What the code checks (no AI)
1. **Quote exists** on the page it claims (`langsmith/verify.py`, unchanged since Round 1).
2. **Cross-document checks:** payslip vs. contract salary (2 % tolerance); dismissal after start date.
3. **Anti false-green** (`mvp/extra_checks.py`): a green field turns red if its quote is shorter than 10 characters or does not contain the extracted value (amount, date or text).
4. **Collective agreement** (only if the file has a salary table): the quoted table row must belong to the employee's group/level; red flag if the contract salary is below the minimum, with the **annual difference** (possible wage claim).
5. **Deadline** (`mvp/deadline.py`): 20 business days from the day after the dismissal takes effect (art. 59.3 ET), using the same holiday list as the n8n flow. States: Plazo normal (≥ 5 days), URGENTE (1–4), VENCE HOY, PLAZO VENCIDO; missing dismissal date → URGENTE fail-safe; warning if the client arrives before the dismissal takes effect.
6. **Coverage report:** pages received, sent to the AI, cited in the case file, and the list of non-cited pages for the lawyer to check.

## case_04 · a "typical" file
28 pages, fully fictitious: detailed disciplinary dismissal letter (letter dated 10/11/2026, effect 11/11/2026), contract and annex, 12 payslips, employment history, settlement, 3 emails and a **fictitious** 2026 salary table inspired by the Madrid office-sector agreement. Two traps, both caught by code:
- payslip base salary 1,540 € vs. contract 22,400 € / 14 = 1,600 € → `salary_mismatch`;
- contract 22,400 € below the table minimum of 23,100 € for Group C, Level 2 → `below_agreement_minimum`, annual difference 700 €.
A third, deliberate distractor (letter date vs. effect date) must stay green. With the client arriving on 04/12/2026 the deadline is 11/12/2026: **3 business days left, URGENTE**.

Why it matters: a typical dismissal file has 60–90 pages; see the time-saving scenarios in [`../research/case_file_volume_and_time.md`](../research/case_file_volume_and_time.md).

## Approval
Red items (and any green item the lawyer marks as "dudoso") need a "Revisado por el abogado" tick, plus the reviewer's name. Then the approved case file can be downloaded as Markdown (fields, quotes, pages, status, coverage, reviewer, date/time, pending items). This turns the duty to verify (CGAE Circular 3/2026) into a step of the workflow.

## Honest limitations
- Text files with `[PAGE n]` markers only (no PDF/OCR yet); fictitious documents only.
- National holidays only (no Madrid regional/local holidays); the suspension of the deadline when the SMAC conciliation request is filed is not modelled.
- Full-time only: a part-time salary would need a proportional comparison with the agreement table. The table year is not checked automatically.
- One AI run per analysis (no double-run consistency check). Prompt injection inside documents is mitigated by the prompt and by quote verification, not eliminated.
- The free Gemini tier is not suitable for client data; production needs a paid tier with a data-processing agreement. LangSmith traces contain the document text (fine for fictitious data; production must mask it or use an EU deployment).
- The expected answers (`langsmith/expected.json`) were written by the builder; the pilot must use answers written by a lawyer who does not see the AI output.

## Screenshots
Taken on the student's laptop on 3 Dec 2026 (case_04, mode "Simulado", client arrival 04/12/2026):
- `screenshot_summary.png`: 5 verified · 2 to review, URGENT deadline 11/12/2026 (3 business days), coverage report (28 pages, 6 cited).
- `screenshot_red_page.png`: the payslip red flag with page 19 open and the quote highlighted.
- `screenshot_approval.png`: approval button disabled before review; enabled after ticking the 2 red fields and writing the reviewer's name.

- `screenshot_real_ai_case04.png`: **real AI run of case_04** (Gemini, model `gemini-flash-latest`, 3 Dec 2026 10:56, free tier, fictitious data): **same result as the simulation**: 5 verified, 2 to review (payslip 1,540 vs. 1,600; contract below the agreement minimum, €700/year), effect date 11/11/2026 correctly used instead of the letter date (10/11). Saved for the "Resultados guardados" mode, so the demo works without internet.
