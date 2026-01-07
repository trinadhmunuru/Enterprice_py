import sqlite3
import pandas as pd
import os

# DB Connection
db_path = 'icodip.db'
if os.path.exists(db_path):
    conn = sqlite3.connect(db_path)
    # Reading data into Pandas (Section 4.1 requirement)
    df = pd.read_sql_query("SELECT * FROM compliance_records", conn)
    # Exporting to CSV/Excel
    df.to_csv('Compliance_Final_Report.csv', index=False)
    conn.close()
    print("Success: Compliance_Final_Report.csv created in your folder!")
else:
    print("Error: Database file not found. Run the API first!")