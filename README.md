# Market Expansion & Growth Strategy

> **Portfolio Project:** Strategy Analyst / Business Analyst / Data Analyst Case Study  
> **Company:** Apex Roast Co. (Specialty Coffee & Craft Beverage Retail)  
>  **Dashboard:** Interactive dashboard available for local execution (see Quick Start).

---

## ⚡ Quick Start

### 1. View the Interactive Dashboard

The project includes an interactive executive dashboard.

To run it locally:

```bash
python -m http.server 5173
```

Open your browser and visit:

```text
http://localhost:5173
```

### 2. Run the Python Analytics Pipeline

Run the following commands from the project root directory:

```bash
python python/data_cleaning.py
python python/market_scoring.py
python python/market_segmentation.py
python python/scenario_analysis.py
python python/eda.py
```

## 🎯 1. Business Problem & Central Question

Management at **Apex Roast Co.** wants to expand into a new US metropolitan market. With capital budgeted for initial flagship entry, management cannot enter all markets simultaneously.

The central business question is:
> **"Which market should Apex Roast Co. enter next, and why?"**

---

## 🏆 2. Final Market Recommendation

### **RECOMMENDED MARKET: AUSTIN, TEXAS FIRST**

- **Market Attractiveness Score:** **74.73 / 100** (Rank #1 out of 15 U.S. markets)
- **3-Year Growth Rate (CAGR):** **8.5%** (Rank #1 nationwide)
- **Customer Demand Index:** **94 / 100** (Average Order Value: $14.20, Digital Adoption: 95%)
- **Base Year 1 Revenue Projection:** **$3.55 Million**
- - **Payback Period:** **0.4 Years (~4.6 months)** based on projected annual net operating income and an initial $750,000 investment.

### Why Austin over Alternatives?
1. **vs. Raleigh-Durham (#2, Score 67.40):** Austin has a significantly larger addressable market ($142M vs $88M) while maintaining superior growth momentum.
2. **vs. Denver (#3, Score 62.81):** Denver has higher operating costs (Index 105 vs 102) and higher competitor density (68 vs 62).
3. **vs. Seattle/Atlanta:** Seattle ($290M) and Atlanta ($320M) are large, but saturated with incumbent competitors (density > 78) and high CAC ($42–$58).

---
## 💰 3. Financial Assumptions & Calculation

The financial model evaluates the potential first-year performance of entering each shortlisted market using a consistent set of business assumptions.

### Key Base-Case Assumptions

| Parameter | Assumption |
|---|---:|
| Initial Store Investment | $750,000 |
| Gross Margin | 68% |
| Cost of Goods Sold | 32% |
| Base Market Penetration | 2.5% |
| Annual Operating Expense Baseline | $450,000 |
| Annual Visits per Loyal Customer | 24 |

### Austin Financial Calculation

1. **Projected Revenue:** $142M addressable market × 2.5% penetration = **$3.55M**.
2. **Gross Profit:** $3.55M × 68% gross margin = **$2.414M**.
3. **Operating Expenses:** $450,000 × 1.02 operating cost index = **$459,000**.
4. **Net Operating Income:** $2.414M − $459,000 = **$1.955M**.
5. **Estimated Payback:** $750,000 initial investment ÷ $1.955M annual net operating income = **0.384 years (~4.6 months)**.

**Note:** These figures are model-based projections using synthetic market data and illustrative business assumptions. The simplified payback calculation assumes the projected annual operating income is achieved and does not represent guaranteed real-world cash-flow recovery.
## 📊 4. Analytical Framework & Methodology

```
Data Cleaning & Per-Capita Scaling
               │
               ▼
Min-Max Score Normalization (0–100 Scale)
               │
               ▼
6-Dimension Weighted Attractiveness Scoring
(Opportunity 25%, Growth 20%, Demand 20%, Economics 15%, Competition 10%, Risk/Access 10%)
               │
               ▼
2x2 Strategic Segmentation (Opportunity vs Risk)
               │
               ▼
3-Scenario Financial Projection (Conservative, Base, Aggressive)
               │
               ▼
Defensible Expansion Recommendation & 90/180-Day Plan
```

---

## 🥇 5. Top 5 Market Leaderboard (Base Case)

| Rank | Market Name | Region | Attractiveness Score | 3-Yr CAGR | Customer Demand Index | Est. Year 1 Base Revenue | Payback Period |
| :---: | :--- | :--- | :---: | :---: | :---: | :---: | :---: |
| **#1** | **Austin** | **South** | **74.73** | **8.5%** | **94** | **$3.55M** | **0.4 Yrs** |
| **#2** | **Raleigh-Durham** | **South** | **67.40** | **8.1%** | **88** | **$2.20M** | **0.7 Yrs** |
| **#3** | **Denver** | **West** | **62.81** | **7.2%** | **91** | **$4.13M** | **0.8 Yrs** |
| **#4** | **Salt Lake City** | **West** | **61.41** | **7.5%** | **84** | **$1.90M** | **0.9 Yrs** |
| **#5** | **Nashville** | **South** | **60.73** | **7.8%** | **86** | **$2.75M** | **0.9 Yrs** |

---

## 📅 6. 90-Day & 180-Day Action Plan

### First 90 Days (Phase 1: Validation & Setup)
- **Site Selection:** Finalize 3-year commercial lease in South Congress / Downtown Austin corridor.
- **Supply Chain Partner:** Partner with local organic coffee bean roasters for supply resilience.
- **Permitting & Licenses:** Secure municipal health, food retail, and sign permits.
- **Pre-Launch Digital Campaign:** Launch localized geotargeted digital ads and app signup perks.

### Next 90 Days (Phase 2: Flagship Launch & Scale)
- **Grand Store Launch:** Open flagship retail roastery location in Austin.
- **Mobile Ordering Activation:** Roll out mobile pickup hubs and loyalty program.
- **Retention Audit:** Track 60-day customer repeat visit frequency and acquisition cost.
- **Wave 2 Expansion Review:** Evaluate metrics to determine timing for Store #2 in Raleigh or Denver.

---

## 📂 7. Repository File Structure

```
Market-Expansion-Growth-Strategy/
│
├── index.html                      # Interactive Executive Web Dashboard
├── data/
│   ├── raw/
│   │   └── markets_raw.csv         # Raw 15 MSA market metrics
│   ├── processed/
│   │   ├── markets_clean.csv       # Cleaned & scaled dataset
│   │   ├── market_scores.csv       # Attractiveness scores & rankings
│   │   ├── market_segmentation.csv # 2x2 matrix categorizations
│   │   └── scenarios.csv           # Conservative / Base / Aggressive models
│   └── README.md                   # Data dictionary & synthetic statement
│
├── sql/
│   ├── 01_market_performance.sql   # SQL overview queries
│   ├── 02_growth_analysis.sql      # SQL growth classification CTEs
│   ├── 03_market_ranking.sql       # SQL scoring & ranking logic
│   └── 04_business_metrics.sql     # SQL unit economics queries
│
├── python/
│   ├── data_cleaning.py            # Data validation & per-capita scaling
│   ├── market_scoring.py           # 6-dimension scoring engine
│   ├── market_segmentation.py      # 2x2 opportunity vs risk segmentation
│   ├── scenario_analysis.py        # 3-scenario revenue modeling
│   └── eda.py                      # Statistical EDA & correlations
│
├── notebooks/
│   └── market_expansion_analysis.ipynb  # Interactive Jupyter notebook
│
├── powerbi/
│   └── README.md                   # Power BI star-schema & DAX guide
│
├── docs/
│   ├── executive_summary.md        # Detailed executive rationale
│   ├── executive_one_pager.md      # One-page consulting briefing
│   ├── methodology.md              # Mathematical formulas & weighting
│   └── assumptions.md              # Transparent assumption matrix
│
└── README.md                       # Project overview & quick setup guide
```

---

## ⚠️ Data & Portfolio Disclaimer
This project uses synthetic data modeled after real-world U.S. Metropolitan Statistical Areas (MSAs) for educational and portfolio demonstration purposes.
