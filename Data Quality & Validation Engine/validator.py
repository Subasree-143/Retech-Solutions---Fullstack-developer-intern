from rules import ValidationRules

class DataValidator:
    def __init__(self, dataframe):
        self.df = dataframe

    def run_all_checks(self):
        results = {}

        results['null_values'] = ValidationRules.check_nulls(self.df)
        results['duplicates'] = ValidationRules.check_duplicates(self.df)
        results['invalid_age'] = ValidationRules.check_invalid_age(self.df)
        results['invalid_salary'] = ValidationRules.check_invalid_salary(self.df)
        results['invalid_email'] = ValidationRules.check_invalid_email(self.df)

        return results