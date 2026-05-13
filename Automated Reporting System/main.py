from database import Database
from scheduler import start_scheduler

def main():
    db = Database()

    print("Loading initial data...")
    db.load_csv("sample_data.csv")
    db.close()

    print("Starting automated reporting system...")
    start_scheduler()

if __name__ == "__main__":
    main()