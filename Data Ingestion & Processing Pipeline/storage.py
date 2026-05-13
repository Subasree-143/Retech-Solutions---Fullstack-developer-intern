import sqlite3
from config import DATABASE_NAME, TABLE_NAME
import logging

class DataStorage:

    @staticmethod
    def save_to_db(df):
        try:
            conn = sqlite3.connect(DATABASE_NAME)
            df.to_sql(TABLE_NAME, conn, if_exists='replace', index=False)
            conn.close()
            logging.info("Data saved to database")
        except Exception as e:
            logging.error(f"DB storage failed: {e}")
            raise

    @staticmethod
    def export_to_csv(df, file_path):
        df.to_csv(file_path, index=False)
        logging.info("Data exported to CSV")