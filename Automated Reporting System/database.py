import sqlite3
import pandas as pd
from config import DATABASE_NAME, TABLE_NAME

class Database:

    def __init__(self):
        self.conn = sqlite3.connect(DATABASE_NAME)

    def load_csv(self, file_path):
        df = pd.read_csv(file_path)
        df.to_sql(TABLE_NAME, self.conn, if_exists='replace', index=False)

    def fetch_data(self):
        query = f"SELECT * FROM {TABLE_NAME}"
        return pd.read_sql_query(query, self.conn)

    def close(self):
        self.conn.close()