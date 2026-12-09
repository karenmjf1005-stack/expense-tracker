import matplotlib.pyplot as plt

def plot_expenses_by_category(data):
    expenses = data[data["Income/Expense"] == "Expense"]

    category_expenses = expenses.groupby("Category")["Amount"].sum()

    total = category_expenses.sum()

    legend_labels = [
        f"{category}: {amount / total * 100:.1f}%"
        for category, amount in category_expenses.items()
    ]

    plt.figure(figsize=(11, 8))

    plt.pie(
        category_expenses,
        autopct=lambda pct: f"{pct:.1f}%" if pct >= 3 else "",
        startangle=90,
        pctdistance=0.7,
        textprops={"fontsize": 10}
    )

    plt.legend(
        legend_labels,
        title="Categories and Percentages",
        loc="center left",
        bbox_to_anchor=(1, 0.5)
    )

    plt.title("Expenses by Category")
    plt.tight_layout()
    plt.savefig("expenses_by_category.png", bbox_inches="tight")
    plt.show()
def plot_income_vs_expenses(data):
    totals = data.groupby("Income/Expense")["Amount"].sum()

    plt.figure(figsize=(8, 5))
    plt.bar(totals.index, totals.values)

    plt.title("Income vs Expenses")
    plt.xlabel("Transaction Type")
    plt.ylabel("Amount (INR)")
    plt.savefig("income_vs_expenses.png", bbox_inches="tight")
    plt.show()
def plot_monthly_expenses(data):
    expenses = data[data["Income/Expense"] == "Expense"].copy()
    expenses["Month"] = expenses["Date"].dt.to_period("M")

    monthly_expenses = expenses.groupby("Month")["Amount"].sum()

    plt.figure(figsize=(10, 5))
    plt.plot(monthly_expenses.index.astype(str), monthly_expenses.values, marker="o")

    plt.title("Monthly Expenses")
    plt.xlabel("Month")
    plt.ylabel("Total Expenses (INR)")
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.savefig("monthly_expenses.png", bbox_inches="tight")
    plt.show()
