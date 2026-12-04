# Capstone · Verifiable AI for a small employment-law firm (Rounds 1 and 2)

**Client (fictitious):** Chleo, managing partner of *Lexora Laboral Abogados*, a 6-person employment-law firm in Madrid. She is afraid AI is a black box.

**Pitch in one line:** *the AI reads and proposes, code calculates and checks, the lawyer reviews only what is flagged, and every step is traced in LangSmith.*

> All firm data in this repository is **synthetic**. Public figures come with their sources. No real client or personal data.

## Round 2 deliverables (final project)
| Rubric item | Where |
|---|---|
| Use case + POC with video | [`docs/use_case_definition.md`](docs/use_case_definition.md) · n8n POC in `n8n/` · LangSmith in `langsmith/` · **demo video:** [`demo_video.mp4`](demo_video.mp4) (2:18, no sound: part 1 POC from 0:00, part 2 MVP captured live from 1:17); the same two clips play full screen inside `presentation.pptx` (slides 4 and 10) |
| MVP that works | `mvp/` · [`mvp/mvp_documentation.md`](mvp/mvp_documentation.md) · 25/25 tests (`python mvp/test_mvp.py`) · real Gemini run of case_04 = simulation (`mvp/screenshot_real_ai_case04.png`) |
| ROI (12 and 36 months, break-even) and risks | [`docs/roi_and_risks.md`](docs/roi_and_risks.md) · model: `python cost_estimation/roi_model.py` · 26-risk register: [`research/edge_cases_risk_register.md`](research/edge_cases_risk_register.md) |
| EU AI Act | [`docs/eu_ai_act_compliance.md`](docs/eu_ai_act_compliance.md) |
| GDPR | [`docs/gdpr_documentation.md`](docs/gdpr_documentation.md) |
| Deployment plan with pilot (+ growth annex) | [`docs/strategic_plan.md`](docs/strategic_plan.md) |
| Presentation | [`presentation.pdf`](presentation.pdf) · speaker script: [`docs/presentation_script.md`](docs/presentation_script.md) |
| What changed after Round 1 | [`feedback/round1_decision.md`](feedback/round1_decision.md) |

## Repository structure
```
capstone-jaime/
├── data/                 public figures (raw/) + synthetic firm data (synthetic/), see data/README.md
├── research/
│   ├── sector_research.md
│   ├── opportunities_risks.md
│   ├── use_cases.md
│   ├── case_file_volume_and_time.md
│   └── edge_cases_risk_register.md
├── dashboard/
│   ├── dashboard.pbix
│   └── dashboard_documentation.md
├── n8n/
│   ├── workflow.json
│   ├── triage_code_node.js
│   └── workflow_documentation.md
├── langsmith/
│   ├── extract_and_verify.py   AI extraction + deterministic checks, traced
│   ├── verify.py               the checks (no AI)
│   ├── sample_cases/           4 fictitious case files (case_04: 28 pages, two traps)
│   ├── expected.json           hand-labelled answers
│   └── langsmith_notes.md
├── cost_estimation/
│   ├── cost_analysis.md
│   ├── timeline_estimate.md
│   └── roi_model.py            Round 2 ROI model
├── mvp/                  Round 2 app (Streamlit), checks, tests, screenshots, cached real-AI result
├── docs/                 Round 2 documents (use case, AI Act, GDPR, ROI and risks, strategic plan, scripts)
├── presentation.pdf      Round 2 slides
├── demo_video.mp4        backup recording of both demos (POC + live MVP)
├── feedback/round1_decision.md
├── scripts/generate_synthetic_data.py
├── requirements.txt
└── .env.example
```

## Setup
```bash
python -m venv .venv && source .venv/bin/activate   # Windows: .venv\Scripts\activate
pip install -r requirements.txt
cp .env.example .env                                  # then fill in your own keys (never commit .env)
```

## How to view or run each piece
| Piece | How |
|---|---|
| Synthetic data | `python scripts/generate_synthetic_data.py` |
| Dashboard | Open `dashboard/dashboard.pbix` in Power BI Desktop (screenshot in `dashboard/`) |
| n8n POC | Import `n8n/workflow.json` into n8n (⋯ → Import from File) and click *Execute workflow*. Offline check of the same node code: `node n8n/run_workflow_offline.js` (output saved in `n8n/test_run_output.json`) |
| LangSmith sample | `python langsmith/extract_and_verify.py` (offline test: `--mock`). Round 1 traces are in the LangSmith project `default` (screenshots in `langsmith/`) |
| **MVP (Round 2)** | `streamlit run mvp/app.py` · tests: `python mvp/test_mvp.py` · see [`mvp/mvp_documentation.md`](mvp/mvp_documentation.md) |

## Round 1 checklist (status on 1 Dec 2026)
- [x] Research pack (`research/`)
- [x] Dashboard: `dashboard/dashboard.pbix` + `screenshot_dashboard.png` + documentation (4 visuals, A–B–C)
- [x] n8n POC: `workflow.json` (4 nodes) + documentation, executed in n8n Cloud on 1 Dec with the AI step mocked, because the Gemini key failed that day (screenshots `screenshot_workflow.png`, `screenshot_output.png`) + offline run of the same node code (`test_run_output.json`)
- [x] LangSmith sample: traced runs + 2 screenshots + notes (`langsmith/`)
- [x] Cost and timeline (`cost_estimation/`)
- [x] `feedback/round1_decision.md`: what was kept and changed after Round 1

## Honest limitations
- **Round 1:** the AI step was mocked on 1 Dec (the Gemini key returned HTTP 401). **Round 2 update:** real Gemini runs on 2 Dec (3/3 cases correct) and 3 Dec (case_04, identical to the simulation, model `gemini-flash-latest`, free tier, fictitious data only).
- The firm data is synthetic (seed 42); the public figures and court sanctions are real and sourced. All benefit figures in the ROI are hypotheses to measure in a pilot.
- Regional/local holidays, the suspension of the deadline during conciliation, part-time workers and PDF/OCR are not modelled yet (growth plan, phase 1).
- Not yet verified: whether commercial tools (LAIER, Iberley, Maite) catch the case_04 errors; whether firms would pay the entry price.

## MVP (Round 2)
Streamlit app for the verified case file: pick a case, see every extracted fact with its literal quote and page, green/red checks, the filing deadline and a coverage report; the lawyer reviews the red items and approves. Run `streamlit run mvp/app.py` from the repo root. Details, modes and limitations: [`mvp/mvp_documentation.md`](mvp/mvp_documentation.md).
