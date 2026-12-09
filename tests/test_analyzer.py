
import unittest
import pandas as pd

from analyzer import (
    financial_summary,
    category_analysis,
    monthly_analysis,
    spending_forecast
)


class TestAnalyzer(unittest.TestCase):

    def setUp(self):
        self.data = pd.DataFrame({
            "Date": pd.to_datetime([
                "2022-01-05",
                "2022-01-10",
                "2022-02-05",
                "2022-02-10"
            ]),
            "Category": ["Food", "Transport", "Food", "Salary"],
            "Income/Expense": ["Expense", "Expense", "Expense", "Income"],
            "Amount": [100, 50, 200, 500]
        })

    def test_total_income(self):
        result = financial_summary(self.data)
        self.assertEqual(result[0], 500)

    def test_total_expenses(self):
        result = financial_summary(self.data)
        self.assertEqual(result[1], 350)

    def test_remaining_balance(self):
        result = financial_summary(self.data)
        self.assertEqual(result[2], 150)

    def test_category_totals(self):
        result = category_analysis(self.data)
        self.assertEqual(result[0]["Food"], 300)
        self.assertEqual(result[0]["Transport"], 50)

    def test_highest_category(self):
        result = category_analysis(self.data)
        self.assertEqual(result[1], "Food")

    def test_highest_category_amount(self):
        result = category_analysis(self.data)
        self.assertEqual(result[2], 300)

    def test_monthly_expenses(self):
        result = monthly_analysis(self.data)
        self.assertEqual(result.iloc[0], 150)
        self.assertEqual(result.iloc[1], 200)

    def test_number_of_months(self):
        result = monthly_analysis(self.data)
        self.assertEqual(len(result), 2)

    def test_average_monthly_spending(self):
        result = spending_forecast(self.data)
        self.assertAlmostEqual(result, 175)

    def test_forecast_is_numeric(self):
        result = spending_forecast(self.data)
        self.assertIsInstance(result, (int, float))
    
    def test_empty_financial_summary(self):
        empty_data = self.data.iloc[0:0]
        result = financial_summary(empty_data)
        self.assertEqual(result, (0, 0, 0))

    def test_no_expenses_category_analysis(self):
        income_data = self.data[
            self.data["Income/Expense"] == "Income"
        ]
        result = category_analysis(income_data)
        self.assertIsNone(result[1])
        self.assertEqual(result[2], 0)

    def test_no_expenses_forecast(self):
        income_data = self.data[
            self.data["Income/Expense"] == "Income"
        ]
        result = spending_forecast(income_data)
        self.assertEqual(result, 0.0)



if __name__ == "__main__":
    unittest.main()
