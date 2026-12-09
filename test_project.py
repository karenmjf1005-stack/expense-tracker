import unittest
import pandas as pd
import tempfile
import os

from data_loader import load_data


class TestDataLoader(unittest.TestCase):

    def test_load_dataset(self):
        data = load_data("dataset/expense_data_1.csv")

        self.assertEqual(data.shape, (277, 8))
        self.assertEqual(data.isnull().sum().sum(), 0)

    def test_missing_file(self):
        with self.assertRaises(FileNotFoundError):
            load_data("dataset/missing.csv")

    def test_empty_file(self):
        with tempfile.TemporaryDirectory() as folder:
            file_path = os.path.join(folder, "empty.csv")

            open(file_path, "w").close()

            with self.assertRaises(ValueError):
                load_data(file_path)

    def test_missing_columns(self):
        with tempfile.TemporaryDirectory() as folder:
            file_path = os.path.join(folder, "missing_columns.csv")

            data = pd.DataFrame({
                "Date": ["2022-01-01"],
                "Amount": [100]
            })

            data.to_csv(file_path, index=False)

            with self.assertRaises(ValueError):
                load_data(file_path)

    def test_invalid_amount(self):
        with tempfile.TemporaryDirectory() as folder:
            file_path = os.path.join(folder, "invalid_amount.csv")

            data = pd.DataFrame({
                "Date": ["2022-01-01", "2022-01-02"],
                "Category": ["Food", "Food"],
                "Amount": ["abc", "100"],
                "Income/Expense": ["Expense", "Expense"],
                "Note": ["Pizza", "Dinner"]
            })

            data.to_csv(file_path, index=False)

            result = load_data(file_path)

            self.assertEqual(len(result), 1)
            self.assertEqual(result.iloc[0]["Amount"], 100)


if __name__ == "__main__":
    unittest.main()