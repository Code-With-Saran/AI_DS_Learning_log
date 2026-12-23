import pandas as pd
import numpy as np

# 1. LOAD THE DATASET
# Replace 'superstore_sales.csv' with your exact local file path
df = pd.read_csv("superstore_dataset.csv", encoding="latin1")


print("Initial Shape:", df.shape)
print("\nMissing Values Before Cleaning:\n", df.isna().sum()[df.isna().sum() > 0])

# 2. CLEAN MISSING VALUES & DUPLICATES
# Postal_Code is the only column with NaN values (e.g., Burlington, VT)
# Fill missing Postal_Code with 0 before converting to integer (or '05401' as string)
df["Postal_Code"] = df["Postal_Code"].fillna(0).astype(int).astype(str).str.zfill(5)
df.loc[df["Postal_Code"] == "00000", "Postal_Code"] = "Unknown"

# Drop exact duplicate rows if any exist (ignoring Row_ID)
df = df.drop_duplicates(subset=df.columns.difference(["Row_ID"])).reset_index(drop=True)

# 3. FIX DATA TYPES (DATES & CURRENCIES)
# Convert Order_Date and Ship_Date (DD/MM/YYYY format in your file)
df["Order_Date"] = pd.to_datetime(df["Order_Date"], dayfirst=True)
df["Ship_Date"] = pd.to_datetime(df["Ship_Date"], dayfirst=True)

# Ensure Sales is clean numeric float (handles any stray '$' or ',' if present)
df["Sales"] = (
    df["Sales"]
    .astype(str)
    .str.replace("$", "", regex=False)
    .str.replace(",", "", regex=False)
    .astype(float)
    .round(2)
)

# 4. CREATE NEW CALCULATED COLUMNS
# A. Delivery turnaround time in days
df["Shipping_Days"] = (df["Ship_Date"] - df["Order_Date"]).dt.days

# B. Time-based features for trend analysis
df["Order_Year"] = df["Order_Date"].dt.year
df["Order_Month"] = df["Order_Date"].dt.month_name()

# C. Order value tier based on Sales
df["Sales_Tier"] = np.where(
    df["Sales"] >= 500, "High Value",
    np.where(df["Sales"] >= 100, "Medium Value", "Low Value")
)

# D. Profit Margin % (Include if using the full Superstore version with a 'Profit' column)
if "Profit" in df.columns:
    df["Profit_Margin_%"] = ((df["Profit"] / df["Sales"]) * 100).round(2)
else:
    # Simulated 25% estimated gross margin if Profit column is absent
    df["Estimated_Profit_25%"] = (df["Sales"] * 0.25).round(2)

# 5. VERIFY & EXPORT CLEANED DATA
print("\nCleaned Data Types:\n", df.dtypes)
print("\nPreview of New Columns:\n", df[["Order_ID", "Order_Date", "Ship_Date", "Shipping_Days", "Sales", "Sales_Tier"]].head())

df.to_csv("cleaned_superstore_sales.csv", index=False)
print("\nSaved cleaned dataset to 'cleaned_superstore_sales.csv'")
