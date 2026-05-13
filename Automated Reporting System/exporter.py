from config import CSV_REPORT, TEXT_REPORT

class Exporter:

    @staticmethod
    def export_csv(df):
        df.to_csv(CSV_REPORT, index=False)

    @staticmethod
    def export_text(summary):
        with open(TEXT_REPORT, "w") as f:
            for key, value in summary.items():
                f.write(f"{key}: {value}\n")