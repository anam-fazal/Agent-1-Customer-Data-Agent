# P2P Lending Platform (Prototype)

A multi-agent pipeline for peer-to-peer lending, combining traditional
credit data with alternative data (digital wallet, utility payments,
e-commerce activity, etc.).

## Status

- [x] Agent 1 — Customer / Data Agent
- [ ] Agent 2 — Data Verification & Fraud Agent
- [ ] Agent 3 — Credit Risk Agent
- [ ] Agent 4 — Lender Matching Agent
- [ ] Agent 5 — Portfolio Agent
- [ ] Agent 6 — Monitoring Agent
- [ ] Agent 7 — Compliance Agent (cross-cutting)

## Project structure

```
p2p-lending-platform/
├── agents/
│   ├── __init__.py
│   └── agent1_customer_data.py   # Agent 1: builds BorrowerDataProfile
├── data/
│   └── loan_data_with_alt_features.csv   # (add this — see below)
├── streamlit_app.py               # UI: demo mode + live application form
├── requirements.txt
└── README.md
```

## Setup (local)

```bash
git clone <your-repo-url>
cd p2p-lending-platform
pip install -r requirements.txt
```

Add your enriched dataset at `data/loan_data_with_alt_features.csv`
(the CSV produced by the Stage 1 alt-data notebook cell in Colab).

## Run locally

```bash
streamlit run streamlit_app.py
```

## Deploy on Streamlit Community Cloud

1. Push this repo to GitHub (see below).
2. Go to https://share.streamlit.io, sign in with GitHub.
3. "New app" → select this repo → main branch → `streamlit_app.py` → Deploy.

## Data source note

Agent 1 supports two input modes:
- **Demo mode**: reads existing rows from `data/loan_data_with_alt_features.csv`
  (synthetic alt-data, generated in the Colab notebook).
- **Live mode**: accepts a dict from the Streamlit form for a new applicant.
  Alternative-data fields default to 0/unknown until a real data source
  (open banking API, telecom API, etc.) is connected — `data_source` in the
  resulting profile reflects this (`"synthetic"` vs `"verified"`).

## Pushing to GitHub

```bash
git init
git add .
git commit -m "Agent 1: Customer/Data Agent"
git branch -M main
git remote add origin https://github.com/<your-username>/<your-repo>.git
git push -u origin main
```
