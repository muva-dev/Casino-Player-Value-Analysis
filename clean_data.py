import pandas as pd

print("🧹 STEP 2: DATA CLEANING")
print("=" * 40)

# 1. Load the data again
df = pd.read_csv('online_retail_II.csv', encoding='ISO-8859-1')
print(f"1. Loaded raw data. Shape: {df.shape}")

# 2. Standardize column names (remove spaces for easier coding)
df.rename(columns={'Customer ID': 'CustomerID', 'Price': 'UnitPrice'}, inplace=True)
print("2. Standardized column names.")

# 3. Handle Missing CustomerIDs - DROP THEM
# In a casino, a transaction without a player ID is useless for CRM analysis.
initial_row_count = len(df)
df_clean = df.dropna(subset=['CustomerID']).copy()
rows_removed = initial_row_count - len(df_clean)
print(f"3. Removed {rows_removed} rows with missing Customer ID.")

# 4. Fix Data Types
df_clean['CustomerID'] = df_clean['CustomerID'].astype(int)  # Make ID an integer
df_clean['InvoiceDate'] = pd.to_datetime(df_clean['InvoiceDate'])  # Make date a real date type
print("4. Fixed data types (CustomerID to int, InvoiceDate to datetime).")

# 5. Create a 'TotalSpend' column (Quantity * UnitPrice)
df_clean['TotalSpend'] = df_clean['Quantity'] * df_clean['UnitPrice']
print("5. Created 'TotalSpend' column.")

# 6. Filter out RETURNS and CANCELLATIONS
# Returns have negative Quantity. Cancellations often have Invoice numbers starting with 'C'.
df_clean = df_clean[df_clean['Quantity'] > 0]
df_clean = df_clean[~df_clean['Invoice'].astype(str).str.startswith('C', na=False)]
print("6. Filtered out returns (negative Quantity) and cancellations (Invoice starting with 'C').")

# 7. Final Check
print(f"\n✅ CLEANING COMPLETE!")
print(f"   Final shape of clean data: {df_clean.shape}")
print(f"   Preview of cleaned data:")
print(df_clean.head())
print(f"\n   Missing values check:")
print(df_clean.isnull().sum())