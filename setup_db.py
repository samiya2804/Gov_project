import pandas as pd
import sqlite3
import os

# Define file paths
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
CSV_FILE = os.path.join(BASE_DIR, 'ee03643a-ee4c-48c2-ac30-9f2ff26ab722_d2992207337c9ad7a159ae473f77b7bc.csv')
DB_FILE = os.path.join(BASE_DIR, 'mgnrega_data.db')

# Month name mapping
MONTH_MAP = {
    'Jan': 1, 'January': 1,
    'Feb': 2, 'February': 2,
    'Mar': 3, 'March': 3,
    'Apr': 4, 'April': 4,
    'May': 5,
    'Jun': 6, 'June': 6,
    'Jul': 7, 'July': 7,
    'Aug': 8, 'August': 8,
    'Sep': 9, 'September': 9,
    'Oct': 10, 'October': 10,
    'Nov': 11, 'November': 11,
    'Dec': 12, 'December': 12
}

def create_cache_db():
    print(f" Reading data from: {CSV_FILE}")
    df = pd.read_csv(CSV_FILE, low_memory=False)

    # Keep only valid rows
    df = df.dropna(subset=[
        'fin_year', 
        'month', 
        'Average_days_of_employment_provided_per_Household', 
        'Total_Exp'
    ]).copy()

    # Convert month names to sortable numeric format
    df['month_num'] = df['month'].astype(str).str.strip().apply(lambda x: MONTH_MAP.get(x, 0))
    df['year_start'] = df['fin_year'].astype(str).str[:4].astype(int)
    df['month_year_sortable'] = df['year_start'] + (df['month_num'] / 100.0)

    # Rename and select relevant columns
    df_cache = df.rename(columns={
        'Total_Exp': 'total_expenditure_crores',
        'Average_days_of_employment_provided_per_Household': 'avg_days_work_per_hh'
    })[[
        'district_code',
        'district_name',
        'fin_year',
        'month',
        'month_year_sortable',
        'total_expenditure_crores',
        'avg_days_work_per_hh'
    ]]

    # Save to SQLite
    with sqlite3.connect(DB_FILE) as conn:
        df_cache.to_sql('mgnrega_performance', conn, if_exists='replace', index=False)

    print(f" Database saved to {DB_FILE} with {len(df_cache)} records.")
    print(df_cache.head(3))
    print("All done! 🎉")

if __name__ == "__main__":
    create_cache_db()
