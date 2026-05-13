import pandas as pd
from config import REPORT_FILE

class ReportGenerator:

    @staticmethod
    def generate_report(results):
        report_data = []

        for check, df in results.items():
            report_data.append({
                "check": check,
                "issue_count": len(df)
            })

        report_df = pd.DataFrame(report_data)
        report_df.to_csv(REPORT_FILE, index=False)

        print(f"Report saved to {REPORT_FILE}")