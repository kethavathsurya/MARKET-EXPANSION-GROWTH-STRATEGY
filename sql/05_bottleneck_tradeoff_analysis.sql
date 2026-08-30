-- ============================================================
-- SQL Query 05: Root-Cause & Bottleneck Trade-off Analysis
-- Purpose: Explain why large markets like Seattle and Atlanta fail to reach Top 3 rankings
-- Advanced SQL: CTE Trade-off Diagnosis, Friction Index, Diagnostic Labels
-- ============================================================

WITH BottleneckAnalysis AS (
    SELECT 
        market_id,
        market_name,
        region,
        est_market_size_millions,
        cagr_3yr_pct,
        competitor_density_score,
        cac_dollars,
        operating_cost_index,
        -- Calculate Friction Index: (Competitor Density * 0.4) + (CAC * 0.4) + (Operating Cost * 0.2)
        ROUND((competitor_density_score * 0.4) + (cac_dollars * 0.4) + (operating_cost_index * 0.2), 2) AS market_friction_index,
        CASE 
            WHEN competitor_density_score >= 80 THEN 'High Saturation Bottleneck'
            WHEN cac_dollars >= 45 THEN 'High Customer Acquisition Cost Bottleneck'
            WHEN operating_cost_index >= 115 THEN 'High Overhead / Rent Bottleneck'
            WHEN cagr_3yr_pct <= 4.0 THEN 'Growth Stagnation Bottleneck'
            ELSE 'Favorable Operational Environment'
        END AS primary_expansion_bottleneck
    FROM 
        fact_market_performance
)
SELECT 
    market_name,
    region,
    est_market_size_millions,
    cagr_3yr_pct,
    competitor_density_score,
    cac_dollars,
    operating_cost_index,
    market_friction_index,
    primary_expansion_bottleneck
FROM 
    BottleneckAnalysis
ORDER BY 
    market_friction_index DESC;
