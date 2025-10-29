from flask import Flask, render_template
import sqlite3
import pandas as pd
import os

app = Flask(__name__)
DB_FILE = os.path.join(os.path.dirname(__file__), "mgnrega_data.db")


# --- Helper: DB connection ---
def get_db():
    return sqlite3.connect(DB_FILE)


# --- Homepage: Select District ---
@app.route('/')
def index():
    conn = get_db()
    cur = conn.cursor()

    # Fetch all district names and codes
    cur.execute("""
        SELECT DISTINCT district_code, district_name
        FROM mgnrega_performance
        ORDER BY district_name
    """)
    districts = [{'code': d[0], 'name': d[1]} for d in cur.fetchall()]
    conn.close()

    return render_template('index.html', districts=districts)


# --- District Performance Page ---
@app.route('/performance/<district_code>')
def performance(district_code):
    conn = get_db()
    query = """
        SELECT * FROM mgnrega_performance
        WHERE district_code = ?
        ORDER BY month_year_sortable DESC
    """
    df = pd.read_sql_query(query, conn, params=[district_code])
    conn.close()

    if df.empty:
        return f" No data found for district: {district_code}", 404

    # Latest month
    latest = df.iloc[0].to_dict()

    # Compare with previous month
    work_trend, exp_trend = "neutral", "neutral"
    if len(df) > 1:
        prev = df.iloc[1]
        work_trend = "up" if latest['avg_days_work_per_hh'] > prev['avg_days_work_per_hh'] else \
                     "down" if latest['avg_days_work_per_hh'] < prev['avg_days_work_per_hh'] else "neutral"

        exp_trend = "up" if latest['total_expenditure_crores'] > prev['total_expenditure_crores'] else \
                    "down" if latest['total_expenditure_crores'] < prev['total_expenditure_crores'] else "neutral"

  
    print(f" Showing performance for {latest['district_name']} ({district_code})")

    return render_template(
        'performance_view.html',
        district_name=latest['district_name'],
        current=latest,
        work_trend=work_trend,
        exp_trend=exp_trend,
        history=df.head(6).to_dict('records')  
    )


if __name__ == '__main__':
    print(" Starting MGNREGA Performance Dashboard...")
    from setup_db import create_cache_db
    import os
    if not os.path.exists("mgnrega_data.db"):
        create_cache_db()
    app.run(host='0.0.0.0', port=5000, debug=True)
