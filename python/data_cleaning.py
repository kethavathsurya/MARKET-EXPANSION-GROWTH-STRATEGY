"""
Apex Roast Co. - Market Expansion & Growth Strategy
Data Cleaning & Preparation Module
"""

import os
import pandas as pd
import numpy as np

def run_data_cleaning(raw_path='data/raw/markets_raw.csv', output_path='data/processed/markets_clean.csv'):
    print("[1/4] Loading raw data...")
    if not os.path.exists(raw_path):
        raise FileNotFoundError(f"Raw data file not found at {raw_path}")
    
    df = pd.read_csv(raw_path)
    
    # 1. Quality Checks & Verification
    print("Checking for missing values:")
    missing = df.isnull().sum()
    print(missing[missing > 0] if missing.sum() > 0 else "  No missing values detected.")
    
    # Check for duplicates
    dup_count = df.duplicated(subset=['market_name']).sum()
    print(f"  Duplicate markets found: {dup_count}")
    
    # 2. Formatting & Clean Standardizations
    df['market_name'] = df['market_name'].str.strip()
    df['region'] = df['region'].str.strip()
    
    # 3. Derive Business Metrics
    # Annual per capita market size ($) = (Market Size * $1M) / Population
    df['market_size_per_capita'] = (df['est_market_size_millions'] * 1_000_000) / df['population']
    df['market_size_per_capita'] = df['market_size_per_capita'].round(2)
    
    # Revenue Opportunity Score baseline
    df['gross_margin_est_pct'] = 0.68  # 68% gross margin assumption for specialty beverage
    
    # 4. Save clean dataset
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    df.to_csv(output_path, index=False)
    print(f"[SUCCESS] Clean dataset saved to {output_path} ({len(df)} records).")
    return df

if __name__ == '__main__':
    run_data_cleaning()
