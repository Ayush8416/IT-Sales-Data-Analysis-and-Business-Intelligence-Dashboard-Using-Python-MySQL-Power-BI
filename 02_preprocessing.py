"""
STEP 2: Data Preprocessing / Cleaning
Run:  python 02_preprocessing.py
Output: data/IT_Sales_Cleaned.csv  (ye file MySQL me load hogi)
"""
import numpy as np
import pandas as pd
from config import RAW_CSV, CLEAN_CSV

df = pd.read_csv(RAW_CSV)
print("Raw shape:", df.shape)

# ---------- 1. Column names saaf karo ----------
df.columns = df.columns.str.strip()

# ---------- 2. Text columns: extra space hatao, format ek jaisa karo ----------
text_cols = df.select_dtypes(include=["object", "string"]).columns
for c in text_cols:
    df[c] = df[c].astype(str).str.strip()
for c in ["Category", "Region", "Country", "PaymentMethod", "OrderStatus"]:
    df[c] = df[c].str.title()
df["CustomerID"] = df["CustomerID"].str.upper()
df["OrderID"] = df["OrderID"].str.upper()

# ---------- 3. Data types sahi karo ----------
df["OrderDate"] = pd.to_datetime(df["OrderDate"], errors="coerce")
for c in ["Quantity", "UnitPrice", "SalesAmount", "Cost", "Profit"]:
    df[c] = pd.to_numeric(df[c], errors="coerce")

# ---------- 4. Missing values ----------
print("\nMissing values (before):\n", df.isnull().sum()[df.isnull().sum() > 0])
df = df.dropna(subset=["OrderID", "OrderDate"])                 # ye zaruri columns hain
num_cols = ["Quantity", "UnitPrice", "SalesAmount", "Cost", "Profit"]
df[num_cols] = df[num_cols].fillna(df[num_cols].median())       # numbers me median
for c in df.select_dtypes(include=["object", "string"]).columns:
    df[c] = df[c].replace("Nan", np.nan).fillna("Unknown")       # text me 'Unknown'

# ---------- 5. Duplicates ----------
before = len(df)
df = df.drop_duplicates().drop_duplicates(subset="OrderID", keep="first")
print(f"\nDuplicates removed: {before - len(df)}")

# ---------- 6. Business rule validation ----------
# SalesAmount = Quantity * UnitPrice, Profit = SalesAmount - Cost
df["SalesAmount"] = df["Quantity"] * df["UnitPrice"]
df["Profit"] = (df["SalesAmount"] - df["Cost"]).round(2)
df = df[(df["Quantity"] > 0) & (df["UnitPrice"] > 0)]           # negative/zero hatao

# ---------- 7. Outliers (sirf flag karte hain, delete nahi) ----------
q1, q3 = df["SalesAmount"].quantile([0.25, 0.75])
iqr = q3 - q1
df["IsOutlier"] = ((df["SalesAmount"] < q1 - 1.5 * iqr) | (df["SalesAmount"] > q3 + 1.5 * iqr)).astype(int)
print("Outlier orders (SalesAmount):", df["IsOutlier"].sum())

# ---------- 8. Naye (feature) columns ----------
df["OrderYear"] = df["OrderDate"].dt.year
df["OrderQuarter"] = df["OrderDate"].dt.quarter
df["OrderMonth"] = df["OrderDate"].dt.month
df["MonthName"] = df["OrderDate"].dt.strftime("%b")
df["DayName"] = df["OrderDate"].dt.day_name()
df["ProfitMarginPct"] = (df["Profit"] / df["SalesAmount"] * 100).round(2)
# Delivered = real revenue; baaki (Pending/Cancelled/Returned) revenue nahi
df["IsRevenue"] = (df["OrderStatus"] == "Delivered").astype(int)

# ---------- 9. Sort + save ----------
df = df.sort_values("OrderDate").reset_index(drop=True)
df["OrderDate"] = df["OrderDate"].dt.strftime("%Y-%m-%d")       # MySQL-friendly date
df.to_csv(CLEAN_CSV, index=False)

print("\nClean shape:", df.shape)
print(df.dtypes)
print(df.head())
print(f"\nSaved -> {CLEAN_CSV}")
