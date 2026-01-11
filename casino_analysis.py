import pandas as pd

# Loads the data
df = pd.read_csv('online_retail_II.csv')
print("Step 1: File loaded successfully!")
print(f"   Shape: {df.shape[0]} rows, {df.shape[1]} columns\n")

print("Step 2: First 5 rows of the data:")
print(df.head())
print()  # This just adds a blank line

# 3. CHECK COLUMN NAMES & DATA TYPES
print("Step 3: Column Info:")
print(df.dtypes)
print() 

# 4. CHECK FOR MISSING VALUES
print("Step 4: Missing values in each column:")
print(df.isnull().sum())
print()

# 5. SEE BASIC STATS FOR NUMERIC COLUMNS
print("Step 5: Basic statistics for numeric columns (Quantity, Price):")
print(df[['Quantity', 'Price']].describe())