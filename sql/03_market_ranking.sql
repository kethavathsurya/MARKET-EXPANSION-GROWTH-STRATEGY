-- ============================================================
-- SQL Query 03: Weighted Market Attractiveness Scoring CTE Engine
-- Purpose: Complete SQL implementation of 6-dimension Market Attractiveness Score
-- Advanced SQL: Min-Max Normalization CTEs, Inverted Cost Normalization, Window Ranking
-- ============================================================

WITH DimensionExtremes AS (
    SELECT 
        MIN(est_market_size_millions) AS min_size, MAX(est_market_size_millions) AS max_size,
        MIN(cagr_3yr_pct) AS min_cagr, MAX(cagr_3yr_pct) AS max_cagr,
        MIN(demand_index) AS min_demand, MAX(demand_index) AS max_demand,
        MIN(avg_order_value) AS min_aov, MAX(avg_order_value) AS max_aov,
        MIN(cac_dollars) AS min_cac, MAX(cac_dollars) AS max_cac,
        MIN(operating_cost_index) AS min_cost, MAX(operating_cost_index) AS max_cost,
        MIN(competitor_density_score) AS min_comp, MAX(competitor_density_score) AS max_comp,
        MIN(market_risk_score) AS min_risk, MAX(market_risk_score) AS max_risk
    FROM 
        fact_market_performance
),
NormalizedScores AS (
    SELECT 
        f.market_id,
        f.market_name,
        f.region,
        f.est_market_size_millions,
        f.cagr_3yr_pct,
        -- D1: Market Opportunity (0-100)
        ROUND((f.est_market_size_millions - e.min_size) * 100.0 / (e.max_size - e.min_size), 2) AS norm_opp,
        -- D2: Growth (0-100)
        ROUND((f.cagr_3yr_pct - e.min_cagr) * 100.0 / (e.max_cagr - e.min_cagr), 2) AS norm_growth,
        -- D3: Demand (0-100)
        ROUND((f.demand_index - e.min_demand) * 100.0 / (e.max_demand - e.min_demand), 2) AS norm_demand,
        -- D4: Business Economics (AOV - CAC - Cost Index)
        ROUND(
            (0.4 * ((f.avg_order_value - e.min_aov) * 100.0 / (e.max_aov - e.min_aov))) +
            (0.3 * ((e.max_cac - f.cac_dollars) * 100.0 / (e.max_cac - e.min_cac))) +
            (0.3 * ((e.max_cost - f.operating_cost_index) * 100.0 / (e.max_cost - e.min_cost))),
            2
        ) AS norm_econ,
        -- D5: Inverted Competition (Lower Density = Better)
        ROUND((e.max_comp - f.competitor_density_score) * 100.0 / (e.max_comp - e.min_comp), 2) AS norm_comp_inv,
        -- D6: Inverted Market Risk (Lower Risk = Better)
        ROUND((e.max_risk - f.market_risk_score) * 100.0 / (e.max_risk - e.min_risk), 2) AS norm_risk_inv
    FROM 
        fact_market_performance f
    CROSS JOIN 
        DimensionExtremes e
),
ScoredMarkets AS (
    SELECT 
        market_id,
        market_name,
        region,
        est_market_size_millions,
        cagr_3yr_pct,
        norm_opp,
        norm_growth,
        norm_demand,
        norm_econ,
        norm_comp_inv,
        norm_risk_inv,
        -- Base Case Weighted Attractiveness Score (25% Opp, 20% Growth, 20% Demand, 15% Econ, 10% Comp, 10% Risk)
        ROUND(
            (0.25 * norm_opp) + 
            (0.20 * norm_growth) + 
            (0.20 * norm_demand) + 
            (0.15 * norm_econ) + 
            (0.10 * norm_comp_inv) + 
            (0.10 * norm_risk_inv), 
            2
        ) AS attractiveness_score_base,
        -- Sensitivity Scenario: Growth-Focused Weighting (35% Growth)
        ROUND(
            (0.20 * norm_opp) + 
            (0.35 * norm_growth) + 
            (0.20 * norm_demand) + 
            (0.10 * norm_econ) + 
            (0.05 * norm_comp_inv) + 
            (0.10 * norm_risk_inv), 
            2
        ) AS attractiveness_score_growth_focused
    FROM 
        NormalizedScores
)
SELECT 
    RANK() OVER (ORDER BY attractiveness_score_base DESC) AS rank_base,
    DENSE_RANK() OVER (ORDER BY attractiveness_score_growth_focused DESC) AS rank_growth_focused,
    market_name,
    region,
    attractiveness_score_base,
    attractiveness_score_growth_focused,
    norm_opp,
    norm_growth,
    norm_demand,
    norm_econ,
    norm_comp_inv,
    norm_risk_inv,
    CASE 
        WHEN RANK() OVER (ORDER BY attractiveness_score_base DESC) = 1 THEN 'Flagship Target #1 (Immediate Expansion)'
        WHEN RANK() OVER (ORDER BY attractiveness_score_base DESC) <= 3 THEN 'Priority Expansion Target (Wave 1)'
        WHEN RANK() OVER (ORDER BY attractiveness_score_base DESC) <= 6 THEN 'Secondary Expansion Target (Wave 2)'
        ELSE 'De-prioritized Market'
    END AS strategic_recommendation
FROM 
    ScoredMarkets
ORDER BY 
    rank_base ASC;
