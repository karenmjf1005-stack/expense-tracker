from data_loader import load_data
from analyzer import financial_summary, category_analysis, monthly_analysis, spending_forecast

file_path = "dataset/expense_data_1.csv"

data = load_data(file_path)

financial_summary(data)

category_analysis(data)

monthly_analysis(data)

spending_forecast(data)

print("All four Analyzer tests completed!")