class ValidationRules:

    @staticmethod
    def check_nulls(df):
        return df[df.isnull().any(axis=1)]

    @staticmethod
    def check_duplicates(df):
        return df[df.duplicated()]

    @staticmethod
    def check_invalid_age(df):
        return df[(df['age'] < 0) | (df['age'] > 120)]

    @staticmethod
    def check_invalid_salary(df):
        return df[df['salary'] < 0]

    @staticmethod
    def check_invalid_email(df):
        return df[~df['email'].str.contains('@', na=False)]