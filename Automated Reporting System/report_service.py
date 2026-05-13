import pandas as pd

class ReportService:

    @staticmethod
    def generate_summary(df):
        summary = {
            "total_records": len(df),
            "average_salary": df["salary"].mean(),
            "max_salary": df["salary"].max(),
            "min_salary": df["salary"].min()
        }
        return summary

    @staticmethod
    def group_by_age(df):
        return df.groupby("age")["salary"].mean().reset_index()