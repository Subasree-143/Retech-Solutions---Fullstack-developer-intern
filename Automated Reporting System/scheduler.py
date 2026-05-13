import schedule
import time
from database import Database
from report_service import ReportService
from exporter import Exporter

def run_job():
    print("Running scheduled report...")

    db = Database()
    df = db.fetch_data()

    summary = ReportService.generate_summary(df)
    grouped = ReportService.group_by_age(df)

    Exporter.export_csv(grouped)
    Exporter.export_text(summary)

    db.close()

    print("Report generated.")

def start_scheduler():
    schedule.every(10).seconds.do(run_job)

    while True:
        schedule.run_pending()
        time.sleep(1)