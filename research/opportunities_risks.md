# Opportunities and risks of AI at Lexora Laboral

Design principle that answers Chleo's fear: **the AI reads and proposes → code calculates and checks → the lawyer reviews only what is flagged.** Every step is recorded in LangSmith.

## Opportunity and risk map
| # | Opportunity (where AI helps) | Value for the firm | Risk (where AI could hurt) | Mitigation |
|---|---|---|---|---|
| 1 | Read the client's documents and build the case file (facts, dates, salary, seniority) | 2–3 lawyer hours saved per new case (assumption) | **AI invents a fact or a quote** (hallucination) | Every extracted item must come with a literal quote and page; code checks the quote exists in the document; anything unverified is shown in red |
| 2 | Calculate the filing deadline and an estimated severance | No missed deadlines; faster first advice | **Wrong date or amount** if an LLM does the arithmetic | Deterministic code does all calculations; the LLM only extracts the inputs; court calendar maintained by the firm |
| 3 | Sort incoming inquiries and draft a first reply | Faster response; urgent dismissals detected the same day | **Wrong category or urgency**; the reply sounds like legal advice | The lawyer approves every reply; urgency rule based on dates, not on the LLM's opinion; fixed disclaimer |
| 4 | One shared, traceable way of using AI in the firm | Replaces personal chatbot accounts; supervision by the partner | **Confidential client data sent to a provider** (professional secrecy, GDPR) | Provider with a data-processing agreement, no training on client data, EU hosting where possible; data minimisation; GDPR documentation |
| 5 | Measure the hours saved | Chleo sees the business value; better pricing | **Over-reliance**: lawyers stop checking the AI's work | Review step cannot be skipped; spot checks; the dashboard tracks verified vs. flagged items |
| 6 | Consistent quality across lawyers | Same checklist for every case | **Bias or omissions**: a relevant fact is missed and nobody notices | Checklist of mandatory fields (empty field = red); the lawyer keeps full responsibility (CGAE Circular 3/2026) |

## Risk types covered
- **Technical:** hallucinations, wrong calculations, provider outages, model changes.
- **Legal / regulatory:** professional secrecy, GDPR, EU AI Act transparency duties, duty to verify (CGAE).
- **Ethical:** over-reliance, the client not knowing AI was used, fairness in triage.
- **Operational:** staff adoption (the SilverTrust interview showed a tool used by 60 % of staff at first and by 4 people a month later), maintenance of the court calendar.

## What AI will NOT do (scope boundaries)
- It does not give legal advice to clients.
- It does not file anything with a court or send anything without a lawyer's approval.
- It does not decide whether to take a case.
