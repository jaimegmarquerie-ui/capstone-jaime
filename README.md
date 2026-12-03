# Capstone Round 1 · Verifiable AI for a small employment-law firm

**Client (fictitious):** Chleo, managing partner of *Lexora Laboral Abogados*, a 6-person employment-law firm in Madrid. She is afraid AI is a black box.

**Pitch in one line:** *the AI reads and proposes, code calculates and checks, the lawyer reviews only what is flagged, and every step is traced in LangSmith.*

> All firm data in this repository is **synthetic**. Public figures come with their sources. No real client or personal data.

## Repository structure
```
capstone-jaime/
├── data/                 public figures (raw/) + synthetic firm data (synthetic/), see data/README.md
├── research/
│   ├── sector_research.md
│   ├── opportunities_risks.md
│   └── use_cases.md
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
│   ├── sample_cases/           3 fictitious case files
│   ├── expected.json           hand-labelled answers
│   └── langsmith_notes.md
├── cost_estimation/
│   ├── cost_analysis.md
│   └── timeline_estimate.md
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
- [x] n8n POC: `workflow.json` (4 nodes) + documentation, executed in n8n Cloud on 1 Dec (screenshots `screenshot_workflow.png`, `screenshot_output.png`) + offline run of the same node code (`test_run_output.json`)
- [x] LangSmith sample: traced runs + 2 screenshots + notes (`langsmith/`)
- [x] Cost and timeline (`cost_estimation/`)
- [ ] `feedback/round1_decision.md` (after the instructor's feedback)

## Honest limitations of this round
- **The AI step is mocked in the LangSmith evidence and in the n8n workflow.** The Gemini API key returned HTTP 401 on 1 Dec (the key's Google Cloud project had been deleted; the new key was not active yet). The mocked step returns the output the AI is expected to produce; **the deterministic checks and the deadline calculation are real** and are what the system relies on. The real Gemini run is planned for Round 2.
- The firm data is synthetic (seed 42); the public figures and court sanctions are real and sourced.
- Regional/local holidays and the suspension of the deadline during conciliation are not modelled.

## MVP (Round 2)
Streamlit app for the verified case file: pick a case, see every extracted fact with its literal quote and page, green/red checks, the filing deadline and a coverage report; the lawyer reviews the red items and approves. Run `streamlit run mvp/app.py` from the repo root. Details, modes and limitations: [`mvp/mvp_documentation.md`](mvp/mvp_documentation.md).
