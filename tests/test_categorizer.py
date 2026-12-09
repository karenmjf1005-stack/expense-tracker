from data_loader import load_data
from categorizer import (
    categorize_transactions,
    predict_category,
    keyword_category,
    predict_category_with_keywords
)

file_path = "dataset/expense_data_1.csv"

data = load_data(file_path)

nb_model, lr_model, vectorizer, nb_accuracy, lr_accuracy = categorize_transactions(data)

# Test 1–3: Machine Learning components
assert nb_model is not None
assert lr_model is not None
assert vectorizer is not None

# Test 4–5: Model accuracy
assert 0 <= nb_accuracy <= 1
assert 0 <= lr_accuracy <= 1

# Test 6–7: ML predictions
nb_prediction = predict_category("Dinner", nb_model, vectorizer)
lr_prediction = predict_category("Dinner", lr_model, vectorizer)

assert isinstance(nb_prediction, str)
assert isinstance(lr_prediction, str)

# Test 8–12: Keyword categorization
assert keyword_category("Pizza") == "Food"
assert keyword_category("Metro") == "Transportation"
assert keyword_category("Hoodie") == "Apparel"
assert keyword_category("Salary") == "Salary"
assert keyword_category("Books") == "Self-development"

# Test 13–15: Unusual and ambiguous descriptions
assert keyword_category("") is None
assert keyword_category(None) is None
assert keyword_category("From dad") is None

# Test 16–18: Combined keyword and ML prediction
assert predict_category_with_keywords("Pizza", nb_model, vectorizer) == "Food"
assert predict_category_with_keywords("Metro", nb_model, vectorizer) == "Transportation"

fallback = predict_category_with_keywords(
    "something unusual", nb_model, vectorizer
)
assert isinstance(fallback, str)

print("Naive Bayes prediction:", nb_prediction)
print("Logistic Regression prediction:", lr_prediction)
print("All 18 Categorizer tests passed!")