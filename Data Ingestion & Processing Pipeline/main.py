from logger import setup_logger
from ingestion import DataIngestion
from processing import DataProcessor
from storage import DataStorage
from utils import print_summary
from config import PROCESSED_DATA_FILE

def run_pipeline():
    setup_logger()

    print("Starting pipeline...")

    # Step 1: Ingestion
    df = DataIngestion.load_data()

    # Step 2: Cleaning
    df = DataProcessor.clean_data(df)

    # Step 3: Transformation
    df = DataProcessor.transform_data(df)

    # Step 4: Storage
    DataStorage.save_to_db(df)
    DataStorage.export_to_csv(df, PROCESSED_DATA_FILE)

    # Step 5: Summary
    print_summary(df)

    print("Pipeline completed successfully.")

if __name__ == "__main__":
    run_pipeline()