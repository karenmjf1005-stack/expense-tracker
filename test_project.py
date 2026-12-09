
from data_loader import load_data

file_path = "dataset/expense_data_1.csv"

data = load_data(file_path)

print("First 5 rows:")
print(data.head())

print("\nDataset information:")
data.info()

print("\nMissing values:")
print(data.isnull().sum())

print("\nDataset shape:")
print(data.shape)
