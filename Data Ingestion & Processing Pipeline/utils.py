import logging

def print_summary(df):
    logging.info("Generating summary")

    print("=== DATA SUMMARY ===")
    print(f"Total Records: {len(df)}")
    print(f"Average Salary: {df['salary'].mean():.2f}")
    print(f"Age Range: {df['age'].min()} - {df['age'].max()}")