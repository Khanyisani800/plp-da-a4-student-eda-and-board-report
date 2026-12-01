# Duka Electronics H1 2026 — Looker Studio Dashboard Plan

## Overview
This Looker Studio blueprint presents Duka Electronics' H1 2026 (January–June 2026) performance across sales branches, sales channels, product lines, and mobile-money agent operations.

## Target Audience & Business Questions
- **Audience:** Duka Electronics Board of Directors and Executive Leadership
- **Key Questions:**
  1. How did monthly revenue track from January to June 2026?
  2. Which branches, channels, and products contribute the largest share of revenue?
  3. Which mobile-money agent transactions require compliance or finance review (unregistered IDs, suspended agents, or high-value outliers)?

## Scorecards (KPIs)
- **Total Revenue (H1 2026):** Sum of `revenue` across `duka_sales.csv`
- **Total Orders:** Count of order records
- **Total Units Sold:** Sum of `quantity`
- **Average Order Value (AOV):** Average `revenue` per order
- **Top Branch & Top Product:** Highest-revenue `branch` and `product`

## Recommended Visuals
1. **Monthly Revenue Trend (Time Series Line Chart):** `order_date` (by Month) vs. Sum of `revenue`
2. **Revenue by Branch (Horizontal Bar Chart):** `branch` vs. Sum of `revenue` and revenue share (%)
3. **Channel & Product Mix (Bar / Stacked Bar Charts):** `channel` and `product` vs. Sum of `revenue`
4. **Agent Exceptions Table (Summary Table):** Flagged transactions involving unregistered agent IDs (`AGT-999`, `AGT-888`), `Suspended` agents, or IQR high-value outliers

## Interactive Controls & Filters
- Date range selector (`order_date` within H1 2026)
- Branch filter (`branch`)
- Channel filter (`channel`)
- Product filter (`product`)

## Data & Governance Notes
- Generated via `generate_duka_data(seed=2026)` in `generate_data.py`.
- Transaction dates (`txn_date`) have mixed formats in raw data and should be standardized to ISO `YYYY-MM-DD` before dashboard ingestion; duplicate rows, missing amounts, and agent-status exceptions should be reviewed before executive sign-off.
