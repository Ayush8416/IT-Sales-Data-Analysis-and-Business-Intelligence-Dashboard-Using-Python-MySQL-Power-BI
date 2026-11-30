"""
STEP 4: Python se SQL queries chalana aur result ko pandas + chart me dekhna
Run:  python 04_sql_analysis_from_python.py
"""
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from sqlalchemy import create_engine
from config import DB_HOST, DB_PORT, DB_USER, DB_PASSWORD, DB_NAME, CHART_DIR

engine = create_engine(f"mysql+pymysql://{DB_USER}:{DB_PASSWORD}@{DB_HOST}:{DB_PORT}/{DB_NAME}")
pd.set_option("display.width", 200)

queries = {
    "kpi": """
        SELECT COUNT(*) AS orders, SUM(SalesAmount) AS revenue, SUM(Profit) AS profit,
               ROUND(SUM(Profit)/SUM(SalesAmount)*100, 2) AS margin_pct
        FROM sales WHERE OrderStatus='Delivered'""",
    "category": """
        SELECT Category, SUM(SalesAmount) AS revenue, SUM(Profit) AS profit
        FROM sales WHERE OrderStatus='Delivered'
        GROUP BY Category ORDER BY revenue DESC""",
    "monthly": """
        SELECT DATE_FORMAT(OrderDate,'%%Y-%%m') AS ym, SUM(SalesAmount) AS revenue
        FROM sales WHERE OrderStatus='Delivered'
        GROUP BY ym ORDER BY ym""",
    "top_customers": """
        SELECT CustomerID, SUM(SalesAmount) AS revenue
        FROM sales WHERE OrderStatus='Delivered'
        GROUP BY CustomerID ORDER BY revenue DESC LIMIT 10""",
}

results = {name: pd.read_sql(q, engine) for name, q in queries.items()}
for name, res in results.items():
    print(f"\n===== {name} =====")
    print(res)

results["monthly"].plot(x="ym", y="revenue", kind="line", marker="o", figsize=(11, 5), legend=False)
plt.title("Monthly Revenue (MySQL se)"); plt.xticks(rotation=45)
plt.tight_layout(); plt.savefig(CHART_DIR / "07_mysql_monthly_revenue.png", dpi=120)

results["category"].to_sql("category_summary", engine, if_exists="replace", index=False)
print("\n'category_summary' table MySQL me save ho gayi.")
