# IT Sales Data Analysis Project (Python + MySQL)

## Folder structure
```
it_sales_project/
├── data/
│   ├── IT_Sales_Dummy_Dataset.csv      <- original data
│   └── IT_Sales_Cleaned.csv            
├── sql/
│   ├── 01_schema.sql                   <- database + table
│   └── 02_analysis_queries.sql         <- 20 analysis queries
├── outputs/charts/                     <- charts 
├── config.py                           <- paths + DB settings
├── 01_eda_analysis.py                  <- Python data analysis
├── 02_preprocessing.py                 <- data cleaning
├── 03_load_to_mysql.py                 <- Python -> MySQL connection + load
├── 04_sql_analysis_from_python.py      <- MySQL
├── requirements.txt
└── .env.example

