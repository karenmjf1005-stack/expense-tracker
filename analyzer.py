def financial_summary(data):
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
    expenses = data[data["Income/Expense"] == "Expense"]

    category_totals = expenses.groupby("Category")["Amount"].sum()

    highest_category = category_totals.idxmax()
    highest_amount = category_totals.max()

    print("\nSpending by Category")
    print("--------------------")
    print(category_totals.sort_values(ascending=False))

    print("\nHighest Spending Category:", highest_category)
    print("Amount Spent:", highest_amount)

    return category_totals, highest_category, highest_amount
def monthly_analysis(data):
    expenses = data[data["Income/Expense"] == "Expense"].copy()

    expenses["Month"] = expenses["Date"].dt.to_period("M")

    monthly_totals = expenses.groupby("Month")["Amount"].sum()

    print("\nMonthly Spending")
    print("----------------")
    print(monthly_totals)

    return monthly_totals
def spending_forecast(data):
    expenses = data[data["Income/Expense"] == "Expense"].copy()

    expenses["Month"] = expenses["Date"].dt.to_period("M")

    monthly_totals = expenses.groupby("Month")["Amount"].sum()

    average_spending = monthly_totals.mean()

    print("\nSpending Forecast")
    print("-----------------")
    print("Average Monthly Expenses:", round(average_spending, 2))
    print("Forecast for Next Month:", round(average_spending, 2))

    return average_spending