# Expense Tracker with Data Analysis

## 1. Project Overview

The Expense Tracker is a Python application designed to analyze personal financial transactions. It loads and cleans transaction data, categorizes transactions using machine learning and keyword rules, calculates financial summaries, and generates visual charts.

The project uses a sample expense dataset containing 277 transactions.

## 2. Project Components

The project consists of four main components:

- **Data Loader (`data_loader.py`):** Loads transaction data from a CSV file, checks required columns, converts data types, handles missing values, and removes invalid rows.
- **Categorizer (`categorizer.py`):** Uses keyword-based rules and machine learning models, including Naive Bayes and Logistic Regression, to categorize transactions.
- **Analyzer (`analyzer.py`):** Calculates total income, expenses, remaining balance, spending by category, monthly expenses, and average monthly spending.
- **Visualizer (`visualizer.py`):** Generates charts showing expenses by category, income versus expenses, and monthly expenses.

## 3. Requirements

The project requires Python and the following libraries:

- pandas
- scikit-learn
- matplotlib

## 4. Installation

1. Clone or download the project repository.
2. Open the project folder in VS Code.
3. Create and activate a virtual environment:

```bash
python3 -m venv .venv
source .venv/bin/activate
```

4. Install the required libraries:

```bash
pip install -r requirements.txt
```

## 5. Running the Project

Make sure the sample dataset is located at:

`dataset/expense_data_1.csv`

Run the application using:

```bash
python main.py
```

The application loads the dataset, runs transaction categorization, performs financial analysis, and generates three charts.

## 6. Running the Tests
Run the automated tests using:

```bash
python -m unittest discover -s tests -p "test_*.py" -v
```

Run the Categorizer checks separately:

```bash
python -m tests.test_categorizer
```

Run the Visualizer checks separately:

```bash
python -m tests.test_visualizer
```

These tests check data loading, error handling, financial calculations, transaction categorization, and visualization functions.

## 7. Sample Dataset

The project uses `dataset/expense_data_1.csv`.

After cleaning, the dataset contains 277 rows and 8 columns, with no missing values.

The dataset includes transaction dates, accounts, categories, descriptions, income or expense types, amounts, and currency information.

## 8. Output

The application generates three chart files:

- `expenses_by_category.png`
- `income_vs_expenses.png`
- `monthly_expenses.png`

It also displays financial summaries, category spending, monthly expenses, and an average monthly spending forecast.

## 9. Team Collaboration

The project was developed collaboratively by Farah, Karen, and Haneen using GitHub. Each team member worked on different project components, including data loading, transaction categorization, financial analysis, and data visualization. GitHub branches and pull requests were used to review, merge, and integrate the team's work.