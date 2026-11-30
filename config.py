"""Common settings - baaki sab scripts yahin se paths aur DB details lete hain."""
import os
from pathlib import Path
from dotenv import load_dotenv

BASE_DIR = Path(__file__).resolve().parent
RAW_CSV = BASE_DIR / "data" / "IT_Sales_Dummy_Dataset.csv"
CLEAN_CSV = BASE_DIR / "data" / "IT_Sales_Cleaned.csv"
CHART_DIR = BASE_DIR / "outputs" / "charts"
SQL_DIR = BASE_DIR / "sql"

load_dotenv(BASE_DIR / ".env")
DB_HOST = os.getenv("DB_HOST", "localhost")
DB_PORT = int(os.getenv("DB_PORT", 3306))
DB_USER = os.getenv("DB_USER", "root")
DB_PASSWORD = os.getenv("DB_PASSWORD", "")
DB_NAME = os.getenv("DB_NAME", "it_sales_db")
