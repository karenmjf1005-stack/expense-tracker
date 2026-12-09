
import pandas as pd


def load_data(file_path):
    """Load and clean transaction data from a CSV file."""

    try:
        data = pd.read_csv(file_path)

    except FileNotFoundError:
        raise FileNotFoundError(f"Dataset file not found: {file_path}")

    except pd.errors.EmptyDataError:
        raise ValueError("The dataset file is empty.")

    required_columns = [
        "Date", "Category", "Amount",
        "Income/Expense", "Note"
    ]

    missing_columns = [
        column for column in required_columns
        if column not in data.columns
    ]

    if missing_columns:
        raise ValueError(
            f"Missing required columns: {missing_columns}"
        )

    data = data.drop(
        columns=["Subcategory", "Note.1", "Account.1"],
        errors="ignore"
    )

    data["Date"] = pd.to_datetime(data["Date"], errors="coerce")

    data["Amount"] = pd.to_numeric(
        data["Amount"], errors="coerce"
    )

    data["Note"] = data["Note"].fillna("No description")

    data = data.dropna(
        subset=["Date", "Category", "Amount", "Income/Expense"]
    )

    return data
