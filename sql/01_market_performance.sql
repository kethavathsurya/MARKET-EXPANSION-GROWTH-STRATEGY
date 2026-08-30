-- ============================================================
-- SQL Query 01: Market Performance & Baseline Scaled Metrics
-- Purpose: Extract baseline demographic, per-capita spending, and customer unit economics
-- Advanced SQL: Window aggregations, PERCENT_RANK(), NTILE segmentation
-- ============================================================

WITH ScaledPerformance AS (
    SELECT 
        market_id,
        market_name,
        region,
        population,
        median_income,
        est_market_size_millions,
        -- Calculate per capita TAM in USD
        ROUND((est_market_size_millions * 1000000.0) / population, 2) AS tam_per_capita_usd,
        demand_index,
        cagr_3yr_pct,
        avg_order_value,
        cac_dollars,
        operating_cost_index,
        competitor_density_score,
        market_risk_score,
        -- Window function: Relative TAM percentile within region
        ROUND(
            PERCENT_RANK() OVER (PARTITION BY region ORDER BY est_market_size_millions ASC) * 100, 
            1
        ) AS regional_tam_percentile,
        -- Window function: National demand tier
        NTILE(4) OVER (ORDER BY demand_index DESC) AS national_demand_quartile
    FROM 
        fact_market_performance
)
SELECT 
    market_id,
    market_name,
    region,
    population,
    median_income,
    est_market_size_millions,
    tam_per_capita_usd,
    demand_index,
    national_demand_quartile,
    cagr_3yr_pct,
    avg_order_value,
    cac_dollars,
    operating_cost_index,
    regional_tam_percentile
FROM 
    ScaledPerformance
ORDER BY 
    cagr_3yr_pct DESC, demand_index DESC;
