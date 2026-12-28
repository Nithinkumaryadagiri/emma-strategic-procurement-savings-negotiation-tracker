# Strategic Procurement Savings and Negotiation Tracker

Synthetic learning project built in December 2026 to practise Emma The Sleep Company Supply and Procurement Intern themes. All data are synthetic and generated in code. This is not Emma, client or production work, and it does not claim procurement employment experience.

## Purpose
Tracks synthetic cost saving initiatives from baseline to negotiated outcome, separates realised savings from pipeline value, and simulates negotiation scenarios for buying managers.

## Technologies
Python, Excel, VBA, Savings Tracking, Negotiation Analysis

## Architecture
```mermaid
flowchart LR
    A[Synthetic data generation] --> B[Validation and cleaning]
    B --> C[Procurement analysis logic]
    C --> D[Scores, KPIs and scenarios]
    D --> E[Decision output for review]
    C --> F[Unit tests]
```

## Run
```bash
python3 main.py
python3 -m unittest -v
```

## Design notes
- Deterministic synthetic data with fixed seeds, so results are reproducible.
- Pure Python standard library, no external data, credentials or supplier information needed.
- Outputs are printed as JSON for review in Excel, Power BI or Tableau workflows where relevant.
- Assumptions, limitations and extension steps are documented in ARCHITECTURE.md.

## What this demonstrates
Applying data analysis, Excel thinking, dashboard KPI design and AI automation evaluation to strategic procurement, supplier sourcing, cost saving, product implementation and supply chain risk questions.
