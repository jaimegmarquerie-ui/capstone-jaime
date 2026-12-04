# EU AI Act compliance (Round 2)

**System assessed:** the verified case file (MVP) and the inquiry triage workflow (n8n) for *Lexora Laboral*, a fictitious 6-person employment-law firm in Madrid.
**Regulation:** Regulation (EU) 2024/1689 (AI Act), as amended by the *digital omnibus* (Regulation (EU) 2026/1744, published in the Official Journal on 24 July 2026, in force since 27 July 2026).
**Conclusion in one line:** neither system is prohibited or high-risk under the AI Act as designed; the triage workflow has to respect the transparency rules if it ever replies to people directly; we apply high-risk-style good practices voluntarily because they are also what the client buys.

> This is a consultant's assessment for a fictitious case, not legal advice. Points marked *to verify* must be checked against the final consolidated text before a real deployment.

## 1. What the systems do
| System | Input | AI does | Code does | Human does |
|---|---|---|---|---|
| Verified case file (MVP) | A dismissal case file (28–90 pages) | Extracts key facts with a literal quote and page | Checks every quote exists and contains the value; cross-checks payslip, contract and collective agreement; calculates the filing deadline; coverage report | The lawyer reviews red items and approves; nothing leaves the firm without approval |
| Inquiry triage (n8n) | One client inquiry | Classifies it and extracts the dismissal date | Urgency, document checklist, draft reply | A lawyer approves or edits the reply before it is sent |

## 2. Roles
| Actor | Role under the AI Act | Why |
|---|---|---|
| The consultant (Jaime) | **Provider** of the AI system: he offers it as a hosted service under his name (pricing decision of 3 Dec 2026) | He develops it and places it on the market (art. 3(3)) |
| Lexora Laboral and every client firm | **Deployer** (art. 3(4)) | Uses the system under its authority in its professional activity |
| Google (Gemini) | **Provider of a general-purpose AI model** | GPAI obligations (technical documentation, copyright policy, training-data summary) apply to Google since 2 Aug 2025, not to us |
| LangSmith, n8n | Suppliers of tools | Not AI-system providers for this use; relevant for GDPR (processors) |

## 3. Step 1 · Prohibited practices (art. 5)
None apply. The systems do not manipulate people, exploit vulnerabilities, score people socially, predict crimes, recognise emotions at work or in education, scrape faces or use biometric categorisation.

## 4. Step 2 · Is it high-risk? (art. 6 and Annex III)
| Annex III area | Does it apply? | Reasoning |
|---|---|---|
| **Point 8(a): administration of justice** | **No** | Covers AI *intended to be used by a judicial authority or on its behalf* (or in a similar way in alternative dispute resolution) to research and interpret facts and law. Lexora is a private firm preparing its client's case; it is not a court and does not decide disputes. It would apply if a court or the SMAC conciliation service used the system |
| **Point 4: employment** | **No** | Covers AI used *by employers* to recruit, decide on promotion or termination, allocate tasks or monitor workers. Here the workers are the firm's **clients**: the system helps defend them and makes no decision about their employment. It would apply if Lexora used it to evaluate its own staff |
| Other points (biometrics, education, essential services, credit, insurance, migration, elections) | No | Not related |

**Extra safeguard: art. 6(3).** Even if an assessor considered the system to fall under Annex III, it would not be high-risk because it performs a **preparatory task** (extracting facts for the lawyer's assessment) and does not replace or influence the human assessment without proper review: the lawyer reviews and approves every file. It does not profile people (it extracts documented facts; it does not evaluate personal aspects such as performance or reliability). This document records that assessment, as art. 6(4) asks.

**Dates (verified on 2 Dec 2026):** after the digital omnibus, the high-risk obligations for Annex III systems apply from **2 Dec 2027**; prohibitions since 2 Feb 2025; GPAI obligations since 2 Aug 2025; transparency obligations (art. 50) since **2 Aug 2026**.

## 5. Step 3 · Transparency (art. 50)
- **Art. 50(1), systems that interact with people:** the triage workflow does **not** talk to clients directly: it produces a draft that a lawyer approves. So art. 50(1) does not apply as designed. **If the firm ever automates replies or adds a chatbot on its website, it must tell people they are talking to an AI**, in a clear way, at the first interaction.
- **Art. 50(4), AI-generated text published to inform the public:** not applicable (internal documents, under human editorial responsibility).
- **Good practice we apply anyway:** the firm tells its clients, in the engagement letter, that AI tools help prepare the file and that a lawyer checks everything. The MVP footer and the approved file both state "AI draft verified by code; reviewed and approved by a lawyer".

## 6. AI literacy (art. 4)
Since 2 Feb 2025, providers and deployers have had to take AI-literacy measures for their staff. The digital omnibus (Regulation (EU) 2026/1744) kept the duty in a softer form: providers and deployers must take measures to **support** the AI literacy of the people who operate the system, without a required level for any individual (verified on 4 Dec 2026). **What we do:** 3 hours of training per person (included in the ROI) on what the system does, what it cannot do, why greens must be spot-checked and how to report an error.

## 7. Voluntary good practices (high-risk style)
| Practice | How the MVP does it today | Production |
|---|---|---|
| Human oversight (like art. 14) | Approval blocked until every red item is reviewed; reviewer name; "mark as doubtful" on greens | Random spot-check of 1–2 greens; user roles (only lawyers approve) |
| Record-keeping (like art. 12) | LangSmith traces of every AI call; approved file with reviewer, date and time; cached results with model, date and file hash | Log retention policy; EU deployment or masked inputs |
| Accuracy and robustness (like art. 15) | 25 automated tests; verification by code; fail-safe deadline (missing date → URGENT); fallback models | Test set of 20–30 real anonymised files with answers written by a lawyer blind to the AI output; re-test on every model change |
| Data governance (like art. 10) | Fictitious data only | Paid AI tier with a data-processing agreement; see `gdpr_documentation.md` |
| Transparency to users (like art. 13) | Each field shows quote, page and reason; coverage report; written limitations | User guide for the firm |
| Risk management (like art. 9) | 26-risk register with mitigations | Reviewed every quarter and after every incident |

## 8. What would change the classification
- A **court, the SMAC or an arbitrator** uses the system → Annex III point 8 → high-risk.
- The firm uses it to **evaluate or decide about its own employees** → Annex III point 4 → high-risk.
- The system **decides on its own** (e.g. sends advice or files documents without a lawyer) → the art. 6(3) argument falls; also professional-conduct problems.
- A **client-facing chatbot** → art. 50(1) transparency notice mandatory.
- Emotion recognition from client calls or videos → prohibited at work (art. 5(1)(f)) or high-risk.

## 9. Link with professional rules and the market
The AI Act is not the only rule: the Spanish Bar Council (CGAE, Circular 3/2026) reminds lawyers that they must verify AI output. The MVP turns that duty into a workflow step. Competing tools (Maite.ai, LAIER, Lexis+ AI and others) face the same analysis; part of our service is to deliver this assessment, the training and the review procedure for whichever tool the firm uses.
