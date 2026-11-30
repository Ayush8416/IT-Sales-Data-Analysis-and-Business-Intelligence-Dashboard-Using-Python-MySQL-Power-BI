"""
STEP 3: Cleaned CSV ko Python se MySQL me load karna
Pehle .env file banao (.env.example copy karke) aur MySQL chalu rakho.
Run:  python 03_load_to_mysql.py
"""
import pandas as pd
from sqlalchemy import create_engine, text
from config import (CLEAN_CSV, SQL_DIR, DB_HOST, DB_PORT, DB_USER, DB_PASSWORD, DB_NAME)

# ---------- 1. Server se connect (database abhi nahi bana ho to bhi chalega) ----------
server_url = f"mysql+pymysql://{DB_USER}:{DB_PASSWORD}@{DB_HOST}:{DB_PORT}/"
server_engine = create_engine(server_url)

# ---------- 2. schema.sql chalao (DB + table banao) ----------
schema_sql = (SQL_DIR / "01_schema.sql").read_text(encoding="utf-8")
statements = [s.strip() for s in schema_sql.split(";") if s.strip()
              and not all(l.strip().startswith("--") or not l.strip() for l in s.splitlines())]

with server_engine.begin() as conn:
    for stmt in statements:
        conn.execute(text(stmt))
print("Database aur table ban gaye.")

# ---------- 3. Ab database ke saath connect ----------
engine = create_engine(f"mysql+pymysql://{DB_USER}:{DB_PASSWORD}@{DB_HOST}:{DB_PORT}/{DB_NAME}")

# ---------- 4. CSV padho aur table me insert karo ----------
df = pd.read_csv(CLEAN_CSV)
df.to_sql(name="sales", con=engine, if_exists="append", index=False, chunksize=200)
print(f"{len(df)} rows 'sales' table me insert ho gayi.")

# ---------- 5. Verify ----------
with engine.connect() as conn:
    count = conn.execute(text("SELECT COUNT(*) FROM sales")).scalar()
    print("MySQL me total rows:", count)
