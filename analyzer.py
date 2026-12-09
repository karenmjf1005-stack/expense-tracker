
def financial_summary(data):
    """Calculate total income, expenses, and remaining balance."""

    if data.empty:
        print("No transaction data available.")
        return 0, 0, 0

    total_income = data[data["Income/Expense"] == "Income"]["Amount"].sum()
    total_expenses = data[data["Income/Expense"] == "Expense"]["Amount"].sum()

    balance = total_income - total_expenses

    print("Financial Summary")
    print("-----------------")
    print("Total Income:", total_income)
    print("Total Expenses:", total_expenses)
    print("Remaining Balance:", round(balance, 2))

    return total_income, total_expenses, balance


def category_analysis(data):
    """Calculate spending totals for each category."""

    expenses = data[data["Income/Expense"] == "Expense"]

    category_totals = expenses.groupby("Category")["Amount"].sum()

    if category_totals.empty:
        print("No expense categories available.")
        return category_totals, None, 0

    highest_category = category_totals.idxmax()
    highest_amount = category_totals.max()

    print("\nSpending by Category")
    print("--------------------")
    print(category_totals.sort_values(ascending=False))

    print("\nHighest Spending Category:", highest_category)
    print("Amount Spent:", highest_amount)

    return category_totals, highest_category, highest_amount


def monthly_analysis(data):
    """Calculate total expenses for each month."""

    expenses = data[data["Income/Expense"] == "Expense"].copy()

    if expenses.empty:
        print("No monthly expenses available.")
        return expenses.groupby("Date")["Amount"].sum()

    expenses["Month"] = expenses["Date"].dt.to_period("M")
    monthly_totals = expenses.groupby("Month")["Amount"].sum()

    print("\nMonthly Spending")
    print("----------------")
    print(monthly_totals)

    return monthly_totals


def spending_forecast(data):
    """Estimate next month's expenses using average monthly spending."""

    expenses = data[data["Income/Expense"] == "Expense"].copy()

    if expenses.empty:
        print("No expenses available for forecasting.")
        return 0.0

    expenses["Month"] = expenses["Date"].dt.to_period("M")
    monthly_totals = expenses.groupby("Month")["Amount"].sum()

    average_spending = monthly_totals.mean()

    print("\nSpending Forecast")
    print("-----------------")
    print("Average Monthly Expenses:", round(average_spending, 2))
    print("Forecast for Next Month:", round(average_spending, 2))

    return average_spending
