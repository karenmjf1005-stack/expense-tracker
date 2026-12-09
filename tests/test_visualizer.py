from data_loader import load_data
from visualizer import (
    plot_expenses_by_category,
    plot_income_vs_expenses,
    plot_monthly_expenses
)

file_path = "dataset/expense_data_1.csv"

data = load_data(file_path)
print("Dataset columns:", data.columns.tolist())

plot_expenses_by_category(data)
plot_income_vs_expenses(data)
plot_monthly_expenses(data)

print("All Visualizer charts tested successfully!")
