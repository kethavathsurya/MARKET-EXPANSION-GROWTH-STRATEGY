"""
Apex Roast Co. - Market Expansion & Growth Strategy
Exploratory Data Analysis (EDA) & Statistical Significance Module
"""

import os
import pandas as pd
import numpy as np
from scipy import stats

def run_eda(clean_path='data/processed/markets_clean.csv'):
    print("[EDA] Running Statistical Exploratory Data Analysis & Hypothesis Testing...")
    df = pd.read_csv(clean_path)
    
    print("\n--- 1. Macro Summary Statistics ---")
    num_cols = ['population', 'median_income', 'est_market_size_millions', 'demand_index', 'cagr_3yr_pct', 'avg_order_value', 'cac_dollars', 'operating_cost_index', 'competitor_density_score']
    summary = df[num_cols].describe().T[['mean', 'std', 'min', '50%', 'max']]
    print(summary)
    
    print("\n--- 2. Correlation Significance Tests (vs 3-Year CAGR %) ---")
    correlations = []
    for col in num_cols:
        if col != 'cagr_3yr_pct':
            pearson_r, pearson_p = stats.pearsonr(df[col], df['cagr_3yr_pct'])
            spearman_r, spearman_p = stats.spearmanr(df[col], df['cagr_3yr_pct'])
            correlations.append({
                'Variable': col,
                'Pearson_r': round(pearson_r, 3),
                'Pearson_p_val': round(pearson_p, 4),
                'Spearman_r': round(spearman_r, 3),
                'Spearman_p_val': round(spearman_p, 4),
                'Statistically_Significant': 'Yes (p < 0.05)' if pearson_p < 0.05 else 'No'
            })
    
    corr_df = pd.DataFrame(correlations).sort_values(by='Pearson_r', key=abs, ascending=False)
    print(corr_df.to_string(index=False))
    
    print("\n--- 3. Regional Structural Comparison ---")
    reg_summary = df.groupby('region').agg(
        market_count=('market_id', 'count'),
        avg_cagr=('cagr_3yr_pct', 'mean'),
        avg_demand=('demand_index', 'mean'),
        avg_cac=('cac_dollars', 'mean'),
        avg_cost_index=('operating_cost_index', 'mean')
    ).round(2)
    print(reg_summary)
    
    return summary, corr_df

if __name__ == '__main__':
    run_eda()
