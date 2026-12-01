# Assignment 4: Student Performance EDA & Duka Electronics Board Report

## Project Overview
This repository contains two exploratory data analysis and executive reporting deliverables:
1. **Student Performance EDA (`student_eda.ipynb`):** Evaluates 1,200 simulated student records (`seed=55`) across structure, univariate distributions, bivariate correlations, multivariate pivot tables, and linear trend modeling.
2. **Duka Electronics H1 2026 Board Visual Report (`board_report.ipynb` & `dashboard.md`):** Analyzes H1 2026 sales across branches, channels, and products (`seed=2026`), audits mobile-money agent transaction exceptions, and outlines a Looker Studio executive dashboard.

## Repository Structure
- `generate_data.py` — Deterministic data generator for the student performance dataset (`seed=55`) and Duka Electronics datasets (`seed=2026`).
- `student_eda.ipynb` — Exploratory data analysis notebook for the County Education Office learner support programme.
- `board_report.ipynb` — Executive visual report and agent transaction data-cleaning notebook for Duka Electronics.
- `dashboard.md` — Looker Studio dashboard blueprint, KPI scorecards, visual specifications, and governance notes.
- `requirements.txt` — Python library dependencies (`numpy`, `pandas`, `matplotlib`, `jupyter`).

## How to Run
```bash
pip install -r requirements.txt
python generate_data.py
