import pandas as pd
import logging

class DataProcessor:

    @staticmethod
    def clean_data(df):
        logging.info("Starting data cleaning")

        # Remove duplicates
        df = df.drop_duplicates()

        # Handle missing values
        df = df.fillna({
            "name": "Unknown",
            "age": df["age"].median(),
            "salary": df["salary"].mean()
        })

        # Remove invalid values
        df = df[(df["age"] >= 0) & (df["age"] <= 100)]
        df = df[df["salary"] >= 0]

        logging.info("Data cleaning completed")
        return df

    @staticmethod
    def transform_data(df):
        logging.info("Starting transformation")

        # Add derived column
        df["salary_band"] = pd.cut(
            df["salary"],
            bins=[0, 40000, 70000, 100000],
            labels=["Low", "Medium", "High"]
        )

        logging.info("Transformation completed")
        return df