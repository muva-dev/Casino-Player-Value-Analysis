import pandas as pd
import numpy as np
from datetime import datetime

print("📊 STEP 3: RFM ANALYSIS & CUSTOMER SEGMENTATION")
print("=" * 50)

# ------------------------------------------------------------
# PART A: LOAD THE CLEANED DATA
# ------------------------------------------------------------
# We assume the clean_data.py script has been run and saved the data.
# Let's load the cleaned data. We'll simulate the cleaning steps inline for safety.
print("1. Loading and preparing clean data...")
df_raw = pd.read_csv('online_retail_II.csv', encoding='ISO-8859-1')
df_raw.rename(columns={'Customer ID': 'CustomerID', 'Price': 'UnitPrice'}, inplace=True)
df_clean = df_raw.dropna(subset=['CustomerID']).copy()
df_clean['CustomerID'] = df_clean['CustomerID'].astype(int)
df_clean['InvoiceDate'] = pd.to_datetime(df_clean['InvoiceDate'])
df_clean['TotalSpend'] = df_clean['Quantity'] * df_clean['UnitPrice']
df_clean = df_clean[df_clean['Quantity'] > 0]
df_clean = df_clean[~df_clean['Invoice'].astype(str).str.startswith('C', na=False)]

print(f"   Working with {len(df_clean)} clean transactions.")

# ------------------------------------------------------------
# PART B: CALCULATE RFM METRICS
# ------------------------------------------------------------
print("\n2. Calculating RFM metrics for each customer...")

# Set a snapshot date (the day after the last transaction)
snapshot_date = df_clean['InvoiceDate'].max() + pd.Timedelta(days=1)

# Group by CustomerID to calculate Recency, Frequency, Monetary Value
rfm_df = df_clean.groupby('CustomerID').agg({
    'InvoiceDate': lambda x: (snapshot_date - x.max()).days,  # Recency
    'Invoice': 'nunique',                                      # Frequency
    'TotalSpend': 'sum'                                        # Monetary Value
}).reset_index()

# Rename columns clearly
rfm_df.columns = ['CustomerID', 'Recency', 'Frequency', 'Monetary']
print(f"   Analyzed {len(rfm_df)} unique customers.")

# ------------------------------------------------------------
# PART C: SEGMENT CUSTOMERS INTO TIERS
# ------------------------------------------------------------
print("\n3. Segmenting customers into High, Medium, Low value tiers...")

# Simple segmentation: Rank by Monetary Value (total spend)
def assign_tier(monetary_value, percentiles):
    if monetary_value >= percentiles[0.85]:  # Top 15%
        return 'High Value'
    elif monetary_value >= percentiles[0.60]:  # Next 25% (15th-60th percentile)
        return 'Medium Value'
    else:                                     # Bottom 60%
        return 'Low Value'

# Calculate the 85th and 60th percentile thresholds
monetary_thresholds = rfm_df['Monetary'].quantile([0.85, 0.60])
# Apply the function to create a new 'Tier' column
rfm_df['Tier'] = rfm_df['Monetary'].apply(lambda x: assign_tier(x, monetary_thresholds))

# ------------------------------------------------------------
# PART D: ANALYZE THE SEGMENTS
# ------------------------------------------------------------
print("\n4. Analyzing segment performance...")

# Group by Tier to get key statistics
segment_stats = rfm_df.groupby('Tier').agg(
    Customer_Count=('CustomerID', 'count'),
    Total_Revenue=('Monetary', 'sum'),
    Avg_Recency=('Recency', 'mean'),
    Avg_Frequency=('Frequency', 'mean'),
    Avg_Monetary=('Monetary', 'mean')
).round(2)

# Calculate percentage of total revenue
segment_stats['Pct_of_Revenue'] = (100 * segment_stats['Total_Revenue'] / segment_stats['Total_Revenue'].sum()).round(1)

print("\n   📈 SEGMENT ANALYSIS REPORT:")
print("-" * 50)
print(segment_stats.to_string())
print("-" * 50)

# ------------------------------------------------------------
# PART E: SAVE THE RESULTS
# ------------------------------------------------------------
print("\n5. Saving analysis results...")

# Save the full RFM data with tiers for Tableau
rfm_df.to_csv('rfm_analysis_results.csv', index=False)
print("   ✅ Saved: 'rfm_analysis_results.csv' (Main file for Tableau)")

# Save the segment summary for your report
segment_stats.to_csv('customer_segment_summary.csv')
print("   ✅ Saved: 'customer_segment_summary.csv' (Key metrics table)")

print("\n" + "=" * 50)
print("ANALYSIS COMPLETE! 🎉")
print("=" * 50)

# ------------------------------------------------------------
# PART F: THE KEY INSIGHT FOR YOUR RESUME
# ------------------------------------------------------------
high_value_pct = segment_stats.loc['High Value', 'Pct_of_Revenue']
print(f"\n💡 KEY FINDING FOR YOUR RESUME & INTERVIEWS:")
print(f'   "The High Value segment (top 15% of customers)')
print(f'    generates {high_value_pct}% of total revenue."')
print("\nNext step: Visualize this in Tableau or Excel!")