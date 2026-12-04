# n8n proof of concept: inquiry triage (use case 3)

**File:** `n8n/workflow.json` (export from n8n) + `n8n/screenshot_workflow.png`

## What it does
One incoming inquiry goes in; a category, an urgency level, a document checklist and a draft reply for the lawyer come out.

```
[1 Trigger: one inquiry row] → [2 AI: classify + extract dismissal date] → [3 Code: deadline, urgency, checklist, draft] → [4 Output for lawyer approval]
```

| Node | Type | Role |
|---|---|---|
| 1 | Manual Trigger + Edit Fields (or Google Sheets row from `inquiries.csv`) | One synthetic inquiry: `text`, `received_date` |
| 2 | Basic LLM Chain + Google Gemini Chat Model + Structured Output Parser (in the 1 Dec run: a stand-in with a fixed answer, see Test) | Returns `{category, dismissal_date}`. The AI does nothing else |
| 3 | Code (`n8n/triage_code_node.js`) | Deterministic rules: 20-business-day deadline, days left, urgency (< 5 days = URGENT), checklist, draft reply with a disclaimer |
| 4 | Edit Fields / Google Sheets append | Shows the result; nothing is sent to the client automatically |

## Why it fits the use case
It shows Chleo exactly where the AI acts (node 2) and where it does not (node 3: dates and urgency are rules she can read). It answers the "black box" fear in four boxes.

## Test
**Run of 1 Dec 2026 in n8n Cloud.** The Gemini key returned HTTP 401 that day. Node 2 was therefore replaced by a stand-in ("AI classify (MOCK)") that returns a fixed category and date in the same format. This run tests the flow and the code node (node 3), not the AI's accuracy. The real Gemini extraction was proven later in LangSmith (2 Dec, 3/3 cases correct) and in the MVP (3 Dec, case_04). The same node code was also run offline: `node n8n/run_workflow_offline.js` → `n8n/test_run_output.json`.

| Inquiry (received 1 Dec 2026) | Expected | Got | Urgency | Correct? |
|---|---|---|---|---|
| INQ-01 · dismissed on 6 Nov | dismissal, 3 business days left (deadline 4 Dec) | dismissal, 3 days left | URGENT | Yes |
| INQ-02 · unpaid overtime | wage claim, no deadline | wage_claim | normal | Yes |
| INQ-03 · dismissal, no date given | dismissal, ask the date today | dismissal, date null | URGENT: ask the dismissal date today (fail-safe) | Yes |

**Next test (pilot):** run it with the real Gemini node on at least 5 of the 40 synthetic inquiries, and compare the category with `expected_category` in `inquiries.csv`.

## Limits vs. production
- Simplified holiday calendar (national holidays only); production needs the court calendar.
- No real channel connection (email/WhatsApp) and nothing is sent: the lawyer copies or approves the draft.
- The LLM can misclassify: in production, low-confidence or "other" inquiries go to a human queue, and accuracy is monitored in LangSmith.
- Personal data in real inquiries requires the GDPR measures described in Round 2.
