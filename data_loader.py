import pandas as pd

def load_data(file_path):
    data = pd.read_csv(file_path)

    data = data.drop(columns=["Subcategory", "Note.1", "Account.1"], errors="ignore")

    data["Date"] = pd.to_datetime(data["Date"], errors="coerce")
    data["Note"] = data["Note"].fillna("No description")

    data = data.dropna(subset=["Date", "Category", "Amount"])

    return data
