import pandas as pd
from config import RAW_DATA_FILE
import logging

class DataIngestion:

    @staticmethod
    def load_data():
        try:
            df = pd.read_csv(RAW_DATA_FILE)
            logging.info("Data ingestion successful")
            return df
        except Exception as e:
            logging.error(f"Ingestion failed: {e}")
            raise