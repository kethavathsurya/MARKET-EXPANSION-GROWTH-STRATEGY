-- ============================================================
-- SQL Query 04: Business Economics & Payback Estimation CTE
-- Purpose: Calculate Unit Economics, Estimated Revenue per Store, and Payback
-- ============================================================

WITH TopMarkets AS (
    SELECT 
        market_id,
        market_name,
        est_market_size_millions,
        avg_order_value,
        cac_dollars,
        operating_cost_index
    FROM 
        fact_market_performance
    WHERE 
        market_name IN ('Austin', 'Raleigh-Durham', 'Denver')
)
SELECT 
    market_name,
    avg_order_value,
    cac_dollars,
    operating_cost_index,
    ROUND(est_market_size_millions * 1000000.0 * 0.025, 2) AS est_base_revenue_yr1,
    750000 AS initial_capex,
    ROUND((est_market_size_millions * 1000000.0 * 0.025 * 0.68) - (450000 * (operating_cost_index / 100.0)), 2) AS est_net_profit_yr1,
    ROUND(750000.0 / ((est_market_size_millions * 1000000.0 * 0.025 * 0.68) - (450000 * (operating_cost_index / 100.0))), 1) AS est_payback_years
FROM 
    TopMarkets
ORDER BY 
    est_net_profit_yr1 DESC;
