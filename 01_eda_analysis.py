"""
STEP 1: Python me data analysis (EDA - Exploratory Data Analysis)
Run:  python 01_eda_analysis.py
"""
import pandas as pd
import matplotlib
matplotlib.use("Agg")         
import matplotlib.pyplot as plt
import seaborn as sns
from config import RAW_CSV, CHART_DIR

sns.set_theme(style="whitegrid")
CHART_DIR.mkdir(parents=True, exist_ok=True)
pd.set_option("display.width", 200)
pd.set_option("display.max_columns", 30)

# ---------- 1. Data load ----------
df = pd.read_csv(RAW_CSV, parse_dates=["OrderDate"])
print("Shape (rows, cols):", df.shape)
print("\n--- first 5 rows ---")
print(df.head())

# ---------- 2. Basic info ----------
print("\n--- Columns aur data types ---")
print(df.dtypes)
print("\n--- Missing values ---")
print(df.isnull().sum())
print("\nDuplicate rows:", df.duplicated().sum())
print("Duplicate OrderID:", df["OrderID"].duplicated().sum())

# ---------- 3. Statistical summary ----------
print("\n--- Numeric summary ---")
print(df.describe().round(2))

for col in ["Category", "Region", "Country", "Salesperson", "PaymentMethod", "OrderStatus"]:
    print(f"\n--- {col} count ---")
    print(df[col].value_counts())

# ---------- 4. Data consistency checks ----------
print("\n--- Consistency checks ---")
print("SalesAmount != Quantity*UnitPrice :", (df.SalesAmount != df.Quantity * df.UnitPrice).sum())
print("Profit != SalesAmount-Cost        :", ((df.SalesAmount - df.Cost - df.Profit).abs() > 0.01).sum())
print("Ek CustomerID par kitne alag Name :", df.groupby("CustomerID")["CustomerName"].nunique().max())

# ---------- 5. Business analysis ----------
df["Year"] = df["OrderDate"].dt.year
df["Month"] = df["OrderDate"].dt.to_period("M").astype(str)
df["ProfitMargin%"] = (df["Profit"] / df["SalesAmount"] * 100).round(2)

# Sirf Delivered orders ko real revenue maana jaata hai
delivered = df[df["OrderStatus"] == "Delivered"]

print("\n===== KPI (Delivered orders) =====")
print("Total Revenue :", delivered.SalesAmount.sum())
print("Total Profit  :", round(delivered.Profit.sum(), 2))
print("Profit Margin :", round(delivered.Profit.sum() / delivered.SalesAmount.sum() * 100, 2), "%")
print("Avg Order Val :", round(delivered.SalesAmount.mean(), 2))

print("\n--- Category wise ---")
cat = delivered.groupby("Category").agg(Revenue=("SalesAmount", "sum"),
                                         Profit=("Profit", "sum"),
                                         Orders=("OrderID", "count")).sort_values("Revenue", ascending=False)
print(cat)

print("\n--- Top 5 Products by Revenue ---")
prod = delivered.groupby("Product")["SalesAmount"].sum().sort_values(ascending=False)
print(prod.head())

print("\n--- Salesperson performance ---")
sp = delivered.groupby("Salesperson").agg(Revenue=("SalesAmount", "sum"),
                                           Profit=("Profit", "sum")).sort_values("Revenue", ascending=False)
print(sp)

print("\n--- Order Status % ---")
print((df["OrderStatus"].value_counts(normalize=True) * 100).round(2))

monthly = delivered.groupby("Month")[["SalesAmount", "Profit"]].sum()
print("\n--- Monthly trend ---")
print(monthly)

# ---------- 6. Charts ----------
# Chart 1: Category wise revenue
plt.figure(figsize=(8, 5))
cat["Revenue"].plot(kind="bar", color="steelblue")
plt.title("Category wise Revenue (Delivered)"); plt.ylabel("Revenue"); plt.xticks(rotation=30)
plt.tight_layout(); plt.savefig(CHART_DIR / "01_category_revenue.png", dpi=120); plt.close()

# Chart 2: Monthly trend
plt.figure(figsize=(11, 5))
monthly["SalesAmount"].plot(marker="o", label="Revenue")
monthly["Profit"].plot(marker="s", label="Profit")
plt.title("Monthly Revenue & Profit"); plt.xticks(rotation=45); plt.legend()
plt.tight_layout(); plt.savefig(CHART_DIR / "02_monthly_trend.png", dpi=120); plt.close()

# Chart 3: Order status pie
plt.figure(figsize=(6, 6))
df["OrderStatus"].value_counts().plot(kind="pie", autopct="%1.1f%%")
plt.title("Order Status"); plt.ylabel("")
plt.tight_layout(); plt.savefig(CHART_DIR / "03_order_status.png", dpi=120); plt.close()

# Chart 4: Region x Category heatmap
pivot = delivered.pivot_table(index="Region", columns="Category", values="SalesAmount", aggfunc="sum")
plt.figure(figsize=(9, 5))
sns.heatmap(pivot, annot=True, fmt=".0f", cmap="YlGnBu")
plt.title("Revenue: Region vs Category")
plt.tight_layout(); plt.savefig(CHART_DIR / "04_region_category_heatmap.png", dpi=120); plt.close()

# Chart 5: Salesperson
plt.figure(figsize=(8, 5))
sp["Revenue"].plot(kind="barh", color="seagreen"); plt.title("Salesperson wise Revenue")
plt.gca().invert_yaxis()
plt.tight_layout(); plt.savefig(CHART_DIR / "05_salesperson.png", dpi=120); plt.close()

# Chart 6: Correlation
plt.figure(figsize=(7, 5))
sns.heatmap(df[["Quantity", "UnitPrice", "SalesAmount", "Cost", "Profit"]].corr(), annot=True, cmap="coolwarm")
plt.title("Correlation")
plt.tight_layout(); plt.savefig(CHART_DIR / "06_correlation.png", dpi=120); plt.close()

print(f"\nCharts save ho gaye: {CHART_DIR}")
