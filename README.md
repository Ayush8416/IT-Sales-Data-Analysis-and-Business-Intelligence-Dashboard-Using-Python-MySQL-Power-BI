# IT Sales Data Analysis Project (Python + MySQL)

## Folder structure
```
it_sales_project/
├── data/
│   ├── IT_Sales_Dummy_Dataset.csv      <- original data
│   └── IT_Sales_Cleaned.csv            <- step 2 ke baad banegi
├── sql/
│   ├── 01_schema.sql                   <- database + table
│   └── 02_analysis_queries.sql         <- 20 analysis queries
├── outputs/charts/                     <- charts yahan save honge
├── config.py                           <- paths + DB settings
├── 01_eda_analysis.py                  <- Python data analysis
├── 02_preprocessing.py                 <- data cleaning
├── 03_load_to_mysql.py                 <- Python -> MySQL connection + load
├── 04_sql_analysis_from_python.py      <- MySQL se query chala ke pandas me lena
├── requirements.txt
└── .env.example
```

## Step by step

**Step 0 - Setup**
1. Python 3.9+ aur MySQL Server install hona chahiye (MySQL chalu ho).
2. Terminal me project folder me jao:
   `pip install -r requirements.txt`
3. `.env.example` ko copy karke `.env` naam do aur apna MySQL password likho.

**Step 1 - Python Analysis:** `python 01_eda_analysis.py`
Data samjho: shape, nulls, duplicates, KPIs, charts (outputs/charts).

**Step 2 - Preprocessing:** `python 02_preprocessing.py`
Cleaning + naye columns (Year, Quarter, Month, ProfitMarginPct, IsRevenue...) -> `IT_Sales_Cleaned.csv`

**Step 3 - MySQL me load:** `python 03_load_to_mysql.py`
Database `it_sales_db` aur table `sales` apne aap ban jayega aur 500 rows insert hongi.

**Step 4 - SQL queries:**
MySQL Workbench me `sql/02_analysis_queries.sql` kholo aur chalao, ya terminal se:
`mysql -u root -p < sql/02_analysis_queries.sql`

**Step 5 - Python se SQL result:** `python 04_sql_analysis_from_python.py`

## Dhyan rakhne wali baatein
- Dummy data me ek `CustomerID` ke saath alag-alag `CustomerName`/`Country` hain,
  isliye customer analysis `CustomerID` se karo, Name ya Country se nahi.
- Revenue sirf `OrderStatus = 'Delivered'` ka maana hai.
- Step 3 dobara chalaoge to table drop hoke fresh ban jayegi (duplicate nahi aayega).
