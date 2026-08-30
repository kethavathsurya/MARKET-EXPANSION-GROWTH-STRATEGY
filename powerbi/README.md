# Power BI Dashboard Architecture

## Overview
This folder contains the Power BI data model specification, DAX measure definitions, and dashboard page layout guide for the **Market Expansion & Growth Strategy** project.

---

## Star Schema Data Model

```
       DIM_REGION [region_id, region_name]
             │
             ▼
FACT_MARKET_PERFORMANCE [market_id, market_name, region, population, est_market_size_millions, demand_index, cagr_3yr_pct, operating_cost_index, competitor_density_score, market_risk_score]
             │
             ▼
DIM_SCENARIOS [scenario_id, scenario_name, penetration_rate, demand_multiplier]
```

---

## Core DAX Measures

```dax
// 1. Min-Max Normalized Opportunity Score
Norm_Opportunity = 
VAR MinVal = MIN(FACT_MARKET_PERFORMANCE[est_market_size_millions])
VAR MaxVal = MAX(FACT_MARKET_PERFORMANCE[est_market_size_millions])
RETURN
    DIVIDE(SELECTEDVALUE(FACT_MARKET_PERFORMANCE[est_market_size_millions]) - MinVal, MaxVal - MinVal, 0) * 100

// 2. Base Attractiveness Score
Attractiveness_Score_Base = 
    (0.25 * [Norm_Opportunity]) + 
    (0.20 * [Norm_Growth]) + 
    (0.20 * [Norm_Demand]) + 
    (0.15 * [Norm_Economics]) + 
    (0.10 * [Norm_Competition_Inv]) + 
    (0.10 * [Norm_Risk_Inv])

// 3. Dynamic Market Rank
Market_Rank = 
RANKX(
    ALL(FACT_MARKET_PERFORMANCE[market_name]),
    [Attractiveness_Score_Base],
    ,
    DESC,
    Dense
)
```

---

## Dashboard Pages (5 Pages)

1. **Page 1 — Executive Strategy Overview**: High-level recommendation banner for Austin, TX, top 3 market KPIs, and overall ranking bar chart.
2. **Page 2 — Market Attractiveness**: Full scoring breakdown table with conditional formatting heatmaps across 6 dimensions.
3. **Page 3 — Market Opportunity & Growth**: Scatter bubble chart plotting 3-Yr CAGR (%) vs Addressable Market Size ($M).
4. **Page 4 — Risk & Competition**: 2x2 Opportunity vs Risk matrix dividing markets into 4 strategic categories.
5. **Page 5 — Scenarios & Implementation Plan**: Conservative vs Base vs Aggressive revenue projections and 90/180-day roadmap.
