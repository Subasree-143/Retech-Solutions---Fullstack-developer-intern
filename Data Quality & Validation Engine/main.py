from database import DatabaseManager
from validator import DataValidator
from report_generator import ReportGenerator

def main():
    db = DatabaseManager()

    print("Setting up database...")
    db.create_table()

    print("Loading data...")
    db.insert_data_from_csv("sample_data.csv")

    print("Fetching data...")
    df = db.fetch_all_data()

    print("Running validation checks...")
    validator = DataValidator(df)
    results = validator.run_all_checks()

    print("Generating report...")
    ReportGenerator.generate_report(results)

    db.close()
    print("Done.")

if __name__ == "__main__":
    main()