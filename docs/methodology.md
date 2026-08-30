# Analytical Methodology & Framework

## 1. Evaluation Architecture
The expansion decision framework combines data processing, normalized score indexing, sensitivity weighting, and 3-scenario unit economic modeling.

```
Raw Data Collection (15 MSAs)
        │
        ▼
Data Cleaning & Per-Capita Scaling
        │
        ▼
Min-Max Score Normalization (0–100)
        │
        ▼
Multi-Dimension Weighting (Base, Growth, Risk)
        │
        ▼
2x2 Strategic Market Segmentation
        │
        ▼
3-Scenario Financial Business Case
        │
        ▼
Final Expansion Recommendation
```

---

## 2. Dimension Definitions & Normalization Formula

For positive metrics (e.g., Growth, Demand, Market Size):
$$\text{Normalized Score} = 100 \times \frac{X - X_{\min}}{X_{\max} - X_{\min}}$$

For inverted cost/risk metrics (e.g., CAC, Operating Cost, Risk Index, Competitor Density):
$$\text{Normalized Score (Inverted)} = 100 \times \frac{X_{\max} - X}{X_{\max} - X_{\min}}$$

---

## 3. Weighting Sensitivity Models

| Strategic Dimension | Base Weight | Growth-Focused Weight | Risk-Focused Weight |
| :--- | :--- | :--- | :--- |
| **Market Opportunity** | 25% | 20% | 15% |
| **Growth Rate (CAGR)** | 20% | 35% | 10% |
| **Customer Demand** | 20% | 20% | 15% |
| **Business Economics** | 15% | 10% | 25% |
| **Competition (Inverted)** | 10% | 5% | 10% |
| **Risk / Access (Inverted)** | 10% | 10% | 25% |
| **Total Weight** | **100%** | **100%** | **100%** |
