# BharatTrip – AI Refund Operations Dashboard

An interactive refund operations intelligence prototype developed
for an AI Operations Associate assessment.

## Project Overview

BharatTrip helps operations teams review refund records, identify
reconciliation differences, monitor escalations, and prioritize
cases requiring human investigation.

## Dashboard Modules

1. Executive Overview
2. Refund Reconciliation
3. Exception Intelligence
4. Escalation Control Tower
5. AI Case Review

## Key Capabilities

- Support and Finance record analysis
- Refund reference reconciliation
- Exception identification and categorization
- Escalation monitoring and prioritization
- Rule-based AI-assisted case classification
- Recommended operational actions for human review
- CSV and Excel report exports

## Technology Stack

- Python
- Streamlit
- Pandas
- NumPy
- Plotly
- OpenPyXL

## Project Structure

```text
BharatTrip-AI-Refund-Operations/
├── app.py
├── requirements.txt
├── README.md
└── bharattrip_dashboard_data/
    ├── prototype_support.csv
    ├── prototype_finance.csv
    ├── reconciliation_summary.csv
    ├── exception_details.csv
    └── ... other supporting CSV files
```

## Run Locally

Clone the repository:

```bash
git clone https://github.com/Vinay2004-beep/BharatTrip-AI-Refund-Operations.git
cd BharatTrip-AI-Refund-Operations
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Start the dashboard:

```bash
streamlit run app.py
```

## Reconciliation Snapshot

| Metric | Unique References |
|---|---:|
| Support | 733 |
| Finance | 680 |
| Present in Both | 642 |
| Support Only | 91 |
| Finance Only | 38 |

These figures represent unique normalized refund references.

## AI Prototype Disclaimer

The current case classification and recommended actions use
rule-based logic. They are decision-support suggestions for human
review, not autonomous refund approvals or payment confirmations.

## Data Disclaimer

This repository contains assessment project data and prototype
reports. Figures represent the supplied dataset snapshot and
should not be interpreted as live transaction information.
