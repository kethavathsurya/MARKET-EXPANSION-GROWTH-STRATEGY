"""
Apex Roast Co. - Market Expansion & Growth Strategy
Scenario & Business Case Analysis Module
"""

import os
import pandas as pd
import numpy as np

def run_scenario_analysis(scores_path='data/processed/market_scores.csv',
                          scenarios_out='data/processed/scenarios.csv',
                          business_case_out='data/processed/business_case.csv'):
    print("[4/4] Building 3-Scenario Business Case Models for Top 3 Target Markets...")
    df = pd.read_csv(scores_path)
    top_3 = df.head(3).copy()
    
    # Financial & Operational Assumptions
    # Initial Flagship Retail Store Capex + Launch Marketing: $750,000 per market
    INITIAL_CAPEX = 750_000 
    COGS_PCT = 0.32  # 32% COGS -> 68% Gross Margin
    STORE_OEX_BASE = 450_000  # Base operating expense per store/yr
    
    scenarios_list = []
    business_case_list = []
    
    scenario_multipliers = {
        'Conservative': {'demand_mult': 0.85, 'penetration_rate': 0.015, 'opex_mult': 1.10},
        'Base':         {'demand_mult': 1.00, 'penetration_rate': 0.025, 'opex_mult': 1.00},
        'Aggressive':   {'demand_mult': 1.20, 'penetration_rate': 0.038, 'opex_mult': 0.92}
    }
    
    for _, row in top_3.iterrows():
        market_name = row['market_name']
        est_market_size = row['est_market_size_millions'] * 1_000_000
        pop = row['population']
        aov = row['avg_order_value']
        cost_idx = row['operating_cost_index'] / 100.0
        
        for scen_name, mult in scenario_multipliers.items():
            # Projected Year 1 Revenue ($) = Addressable Market Size * Penetration Rate * Demand Multiplier
            proj_revenue = est_market_size * mult['penetration_rate'] * mult['demand_mult']
            
            # Projected Customers / Year = Proj Revenue / (AOV * 24 average annual visits per loyal customer)
            visits_per_yr = 24
            proj_customers = int(proj_revenue / (aov * visits_per_yr))
            
            # Operating Economics
            gross_profit = proj_revenue * (1 - COGS_PCT)
            opex = STORE_OEX_BASE * cost_idx * mult['opex_mult']
            net_operating_income = gross_profit - opex
            
            # Payback Period (Years) = Capex / Net Operating Income
            payback_yrs = (INITIAL_CAPEX / net_operating_income) if net_operating_income > 0 else 99.0
            roi_pct = (net_operating_income / INITIAL_CAPEX) * 100.0 if net_operating_income > 0 else 0.0
            
            scenarios_list.append({
                'market_name': market_name,
                'scenario': scen_name,
                'projected_revenue': round(proj_revenue, 2),
                'projected_customers': proj_customers,
                'gross_profit': round(gross_profit, 2),
                'operating_expenses': round(opex, 2),
                'net_income': round(net_operating_income, 2),
                'initial_capex': INITIAL_CAPEX,
                'payback_years': round(payback_yrs, 1),
                'roi_pct': round(roi_pct, 1)
            })
            
            if scen_name == 'Base':
                business_case_list.append({
                    'market_rank': row['rank_base'],
                    'market_name': market_name,
                    'attractiveness_score': row['attractiveness_score_base'],
                    'total_population': pop,
                    'target_customers_yr1': proj_customers,
                    'projected_revenue_yr1': round(proj_revenue, 2),
                    'initial_investment': INITIAL_CAPEX,
                    'est_annual_profit': round(net_operating_income, 2),
                    'payback_period_yrs': round(payback_yrs, 1),
                    'recommendation_tier': 'Primary Entry' if row['rank_base'] == 1 else 'Secondary Wave'
                })

    scen_df = pd.DataFrame(scenarios_list)
    bcase_df = pd.DataFrame(business_case_list)
    
    os.makedirs(os.path.dirname(scenarios_out), exist_ok=True)
    scen_df.to_csv(scenarios_out, index=False)
    bcase_df.to_csv(business_case_out, index=False)
    
    print(f"[SUCCESS] Saved scenario analysis to {scenarios_out} and business case to {business_case_out}.")
    return scen_df, bcase_df

if __name__ == '__main__':
    run_scenario_analysis()
