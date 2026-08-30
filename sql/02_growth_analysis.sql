-- ============================================================
-- SQL Query 02: Market Growth & Expansion Velocity Analysis
-- Purpose: Identify high-velocity expansion markets balancing growth rate with customer CAC efficiency
-- Advanced SQL: Multi-CTE pipelines, CASE expressions, RATIO_TO_REPORT simulation
-- ============================================================

WITH GrowthMetrics AS (
    SELECT 
        market_id,
        market_name,
        region,
        cagr_3yr_pct,
        demand_index,
        cac_dollars,
        competitor_density_score,
        -- Calculate Efficiency Ratio: CAGR (%) / CAC ($)
        ROUND(cagr_3yr_pct / cac_dollars, 4) * 100 AS growth_to_cac_efficiency_score,
        -- National Average CAGR for comparison
        AVG(cagr_3yr_pct) OVER () AS national_avg_cagr
    FROM 
        fact_market_performance
),
GrowthSegmentation AS (
    SELECT 
        market_id,
        market_name,
        region,
        cagr_3yr_pct,
        national_avg_cagr,
        ROUND(cagr_3yr_pct - national_avg_cagr, 2) AS cagr_alpha_vs_national_avg,
        demand_index,
        growth_to_cac_efficiency_score,
        CASE 
            WHEN cagr_3yr_pct >= 7.0 AND growth_to_cac_efficiency_score >= 20.0 THEN 'Tier 1 Prime Growth'
            WHEN cagr_3yr_pct >= 5.0 AND growth_to_cac_efficiency_score >= 12.0 THEN 'Tier 2 Stable Growth'
            WHEN cagr_3yr_pct >= 5.0 THEN 'Tier 3 High CAC Growth'
            ELSE 'Tier 4 Lagging Growth'
        END AS growth_tier
    FROM 
        GrowthMetrics
)
SELECT 
    growth_tier,
    COUNT(market_id) AS total_markets_in_tier,
    ROUND(AVG(cagr_3yr_pct), 2) AS avg_cagr_pct,
    ROUND(AVG(cagr_alpha_vs_national_avg), 2) AS avg_cagr_alpha,
    ROUND(AVG(demand_index), 2) AS avg_demand_index,
    ROUND(AVG(growth_to_cac_efficiency_score), 2) AS avg_efficiency_score
FROM 
    GrowthSegmentation
GROUP BY 
    growth_tier
ORDER BY 
    avg_cagr_pct DESC;
