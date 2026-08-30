"""
Apex Roast Co. - Market Expansion & Growth Strategy
2x2 Strategic Market Segmentation Module
"""

import os
import pandas as pd
import numpy as np

def run_market_segmentation(scores_path='data/processed/market_scores.csv', output_path='data/processed/market_segmentation.csv'):
    print("[3/4] Running Strategic 2x2 Market Segmentation...")
    df = pd.read_csv(scores_path)
    
    # Define thresholds using median split for clean, explainable classification
    opp_threshold = df['score_opportunity'].median()
    risk_threshold = df['market_risk_score'].median()
    
    def classify_market(row):
        high_opp = row['score_opportunity'] >= opp_threshold
        high_risk = row['market_risk_score'] >= risk_threshold
        
        if high_opp and not high_risk:
            return "1. Priority Expansion (High Opp / Low Risk)"
        elif high_opp and high_risk:
            return "2. Strategic Bets (High Opp / High Risk)"
        elif not high_opp and not high_risk:
            return "3. Selective Opportunistic (Low Opp / Low Risk)"
        else:
            return "4. De-prioritize / Avoid (Low Opp / High Risk)"

    df['segment_category'] = df.apply(classify_market, axis=1)
    
    # Save output
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    df[['market_id', 'market_name', 'region', 'attractiveness_score_base', 'score_opportunity', 'market_risk_score', 'segment_category']].to_csv(output_path, index=False)
    
    print("\nMarket Segmentation Summary:")
    summary = df['segment_category'].value_counts()
    for category, count in summary.items():
        print(f"  {category}: {count} markets")
        
    return df

if __name__ == '__main__':
    run_market_segmentation()
