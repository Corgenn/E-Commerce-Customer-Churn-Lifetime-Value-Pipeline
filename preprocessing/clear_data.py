import os as os
import pandas as pd
import psycopg as ps   
from dotenv import load_dotenv

load_dotenv()
connection = ps.connect(
    host=os.getenv("DB_HOST"),
    dbname=os.getenv("DB_NAME"),
    user=os.getenv("DB_USER"),
    password=os.getenv("DB_PASSWORD")
)

with open("queries/online_retail_cleardata.sql", encoding="utf-8") as f:
    query = f.read()
    cur = connection.cursor()
    cur.execute(query)
    rows = cur.fetchall()

df = pd.DataFrame(rows, columns=[desc[0] for desc in cur.description])

df['invoicedate'] = pd.to_datetime(df['invoicedate'])

cutoff_date = pd.to_datetime('2011-08-31')

connection.close()