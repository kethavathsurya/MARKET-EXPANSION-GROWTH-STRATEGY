"""
Apex Roast Co. - Market Expansion & Growth Strategy
Market Attractiveness Scoring & Sensitivity Analysis Module
"""

import os
import pandas as pd
import numpy as np

def min_max_normalize(series, invert=False):
    """Normalize a pandas Series to a 0-100 scale. If invert=True, lower values score higher (better)."""
    min_val = series.min()
    max_val = series.max()
    if max_val == min_val:
        return pd.Series(100.0, index=series.index)
    
    if invert:
        norm = 100.0 * (max_val - series) / (max_val - min_val)
    else:
        norm = 100.0 * (series - min_val) / (max_val - min_val)
    return norm.round(2)

def calculate_market_scores(clean_path='data/processed/markets_clean.csv', output_path='data/processed/market_scores.csv'):
    print("[2/4] Running Market Attractiveness Scoring Engine...")
    df = pd.read_csv(clean_path)
    
    # ----------------------------------------------------
    # 1. Normalize Core Strategic Dimensions (0 to 100)
    # ----------------------------------------------------
    
    # D1: Market Opportunity (Market Size + Per Capita Spending)
    norm_size = min_max_normalize(df['est_market_size_millions'])
    norm_per_capita = min_max_normalize(df['market_size_per_capita'])
    df['score_opportunity'] = (0.6 * norm_size + 0.4 * norm_per_capita).round(2)
    
    # D2: Growth (3-Yr CAGR)
    df['score_growth'] = min_max_normalize(df['cagr_3yr_pct'])
    
    # D3: Customer Demand (Demand Index + Digital Adoption)
    norm_demand = min_max_normalize(df['demand_index'])
    norm_digital = min_max_normalize(df['digital_adoption_score'])
    df['score_demand'] = (0.7 * norm_demand + 0.3 * norm_digital).round(2)
    
    # D4: Business Economics (AOV - CAC - Operating Cost)
    norm_aov = min_max_normalize(df['avg_order_value'])
    norm_cac_inv = min_max_normalize(df['cac_dollars'], invert=True)  # Lower CAC is better
    norm_cost_inv = min_max_normalize(df['operating_cost_index'], invert=True)  # Lower operating cost is better
    df['score_economics'] = (0.4 * norm_aov + 0.3 * norm_cac_inv + 0.3 * norm_cost_inv).round(2)
    
    # D5: Competition (Inverted Competitor Density: Lower density = higher score)
    df['score_competition'] = min_max_normalize(df['competitor_density_score'], invert=True)
    
    # D6: Risk & Accessibility (Logistics Access - Market Risk)
    norm_logistics = min_max_normalize(df['logistics_access_score'])
    norm_risk_inv = min_max_normalize(df['market_risk_score'], invert=True)  # Lower risk is better
    df['score_risk_access'] = (0.5 * norm_logistics + 0.5 * norm_risk_inv).round(2)
    
    # ----------------------------------------------------
    # 2. Weighting Scenarios (Sensitivity Analysis)
    # ----------------------------------------------------
    
    # BASE CASE (Balanced Strategy)
    # Opportunity 25%, Growth 20%, Demand 20%, Economics 15%, Competition 10%, Risk/Access 10%
    w_base = {
        'opportunity': 0.25,
        'growth': 0.20,
        'demand': 0.20,
        'economics': 0.15,
        'competition': 0.10,
        'risk_access': 0.10
    }
    
    # GROWTH-FOCUSED (Aggressive Expansion)
    # Opportunity 20%, Growth 35%, Demand 20%, Economics 10%, Competition 5%, Risk/Access 10%
    w_growth = {
        'opportunity': 0.20,
        'growth': 0.35,
        'demand': 0.20,
        'economics': 0.10,
        'competition': 0.05,
        'risk_access': 0.10
    }
    
    # RISK-FOCUSED (Conservative Expansion)
    # Opportunity 15%, Growth 10%, Demand 15%, Economics 25%, Competition 10%, Risk/Access 25%
    w_risk = {
        'opportunity': 0.15,
        'growth': 0.10,
        'demand': 0.15,
        'economics': 0.25,
        'competition': 0.10,
        'risk_access': 0.25
    }
    
    df['attractiveness_score_base'] = (
        df['score_opportunity'] * w_base['opportunity'] +
        df['score_growth'] * w_base['growth'] +
        df['score_demand'] * w_base['demand'] +
        df['score_economics'] * w_base['economics'] +
        df['score_competition'] * w_base['competition'] +
        df['score_risk_access'] * w_base['risk_access']
    ).round(2)
    
    df['attractiveness_score_growth_focused'] = (
        df['score_opportunity'] * w_growth['opportunity'] +
        df['score_growth'] * w_growth['growth'] +
        df['score_demand'] * w_growth['demand'] +
        df['score_economics'] * w_growth['economics'] +
        df['score_competition'] * w_growth['competition'] +
        df['score_risk_access'] * w_growth['risk_access']
    ).round(2)
    
    df['attractiveness_score_risk_focused'] = (
        df['score_opportunity'] * w_risk['opportunity'] +
        df['score_growth'] * w_risk['growth'] +
        df['score_demand'] * w_risk['demand'] +
        df['score_economics'] * w_risk['economics'] +
        df['score_competition'] * w_risk['competition'] +
        df['score_risk_access'] * w_risk['risk_access']
    ).round(2)
    
    # ----------------------------------------------------
    # 3. Rankings across Scenarios
    # ----------------------------------------------------
    df['rank_base'] = df['attractiveness_score_base'].rank(ascending=False, method='min').astype(int)
    df['rank_growth_focused'] = df['attractiveness_score_growth_focused'].rank(ascending=False, method='min').astype(int)
    df['rank_risk_focused'] = df['attractiveness_score_risk_focused'].rank(ascending=False, method='min').astype(int)
    
    # Sort by Base Rank
    df = df.sort_values(by='rank_base').reset_index(drop=True)
    
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    df.to_csv(output_path, index=False)
    print(f"[SUCCESS] Scored dataset saved to {output_path}.")
    print("\nTop 5 Expansion Targets (Base Case):")
    for idx, row in df.head(5).iterrows():
        print(f"  Rank #{row['rank_base']}: {row['market_name']} (Score: {row['attractiveness_score_base']}/100) | Growth Rank: #{row['rank_growth_focused']} | Risk-Focused Rank: #{row['rank_risk_focused']}")
    
    return df

if __name__ == '__main__':
    calculate_market_scores()
