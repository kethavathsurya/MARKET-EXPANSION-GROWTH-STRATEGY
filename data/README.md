# Data Architecture & Dictionary

## Overview & Synthetic Data Disclosure
> **Educational & Portfolio Disclosure:**
> This dataset is synthetic and was compiled specifically for educational and portfolio demonstration purposes for **Apex Roast Co.**, a fictional premium specialty coffee and craft beverage retail brand expanding across U.S. Metropolitan Statistical Areas (MSAs).

The data incorporates realistic macroeconomic baselines (such as MSA population figures and median household income estimates patterned after US Census & BEA open data) combined with simulated market-level customer demand indicators, competitor density indexes, and unit economics metrics.

---

## Dataset Schema (`markets_raw.csv` & `markets_clean.csv`)

| Column Name | Data Type | Description | Dimension | Unit / Scale |
| :--- | :--- | :--- | :--- | :--- |
| `market_id` | String | Unique MSA Identifier | Primary Key | Format: `M01` to `M15` |
| `market_name` | String | Metropolitan Statistical Area Name | Market Profile | City Name |
| `region` | String | Geographic Region in the US | Geography | `South`, `West`, `Midwest`, `Northeast` |
| `population` | Integer | Total Metro Area Population | Market Profile | Count |
| `median_income` | Integer | Median Household Annual Income | Market Profile | USD ($) |
| `est_market_size_millions` | Float | Estimated Total Addressable Specialty Coffee Market Size | Market Opportunity | Millions USD ($M) |
| `demand_index` | Integer | Index of Local Consumer Demand for Premium Beverage | Customer Demand | 0–100 Index |
| `cagr_3yr_pct` | Float | 3-Year Compound Annual Growth Rate of Specialty Beverage Sales | Growth | Percentage (%) |
| `existing_stores` | Integer | Current Apex Roast Co. Retail Footprint | Store Count | Count (0 for expansion target evaluation) |
| `avg_order_value` | Float | Projected Average Ticket / Order Size | Economics | USD ($) |
| `cac_dollars` | Integer | Estimated Customer Acquisition Cost per Loyalty Member | Economics | USD ($) |
| `operating_cost_index` | Integer | Relative Cost of Operating a Retail Store (100 = National Avg) | Business Economics | Index (100 Base) |
| `competitor_density_score` | Integer | Density of Specialty Coffee Competitors (Higher = More Saturated) | Competition | 0–100 Index |
| `market_risk_score` | Integer | Combined Macro & Regulatory Risk Index (Higher = Higher Risk) | Risk / Accessibility | 0–100 Index |
| `logistics_access_score` | Integer | Supply Chain & Bean Distribution Accessibility | Risk / Accessibility | 0–100 Index (Higher = Better Access) |
| `digital_adoption_score` | Integer | Local Rate of Mobile App Ordering & E-commerce Usage | Strategic Fit | 0–100 Index |
| `strategic_fit_score` | Integer | Alignment with Apex Brand Demographics & Operational Model | Strategic Fit | 0–100 Index |

---

## Analytical Processing Pipelines

1. **`data_cleaning.py`**: Reads `data/raw/markets_raw.csv`, checks for nulls/outliers, normalizes text columns, computes per-capita spending metrics, and writes `data/processed/markets_clean.csv`.
2. **`market_scoring.py`**: Computes normalized sub-scores across 6 core strategic dimensions and generates the weighted **Market Attractiveness Score (0–100)** under 3 sensitivity scenarios (Base, Growth-Focused, Risk-Focused). Outputs `data/processed/market_scores.csv`.
3. **`scenario_analysis.py`**: Projects Conservative, Base, and Aggressive revenue models and ROI metrics for the top 3 target markets. Outputs `data/processed/scenarios.csv` and `data/processed/business_case.csv`.
