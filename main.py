
from data_loader import load_data
from categorizer import categorize_transactions, predict_category_with_keywords
from analyzer import (
    financial_summary,
    category_analysis,
    monthly_analysis,
    spending_forecast
)
from visualizer import (
    plot_expenses_by_category,
    plot_income_vs_expenses,
    plot_monthly_expenses
)


def main():
    print("Welcome to Expense Tracker!")

    file_path = "dataset/expense_data_1.csv"

    data = load_data(file_path)

    print("\nDataset loaded successfully!")
    print("Dataset shape:", data.shape)

    print("\nRunning Transaction Categorizer...")
    model, lr_model, vectorizer, accuracy, lr_accuracy = categorize_transactions(data)

    prediction = predict_category_with_keywords(
        "Dinner", model, vectorizer
    )
    print("Combined Prediction:", prediction)
    print("\nExample Prediction for Dinner:", prediction)

    print("\nRunning Financial Analyzer...")
    financial_summary(data)
    category_analysis(data)
    monthly_analysis(data)
    spending_forecast(data)

    print("\nGenerating Charts...")
    plot_expenses_by_category(data)
    plot_income_vs_expenses(data)
    plot_monthly_expenses(data)

    print("\nExpense Tracker completed successfully!")


if __name__ == "__main__":
    main()
