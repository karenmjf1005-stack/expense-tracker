from data_loader import load_data
from categorizer import categorize_transactions, predict_category

file_path = "dataset/expense_data_1.csv"

data = load_data(file_path)

nb_model, lr_model, vectorizer, nb_accuracy, lr_accuracy = categorize_transactions(data)

assert nb_model is not None
assert lr_model is not None
assert vectorizer is not None

assert 0 <= nb_accuracy <= 1
assert 0 <= lr_accuracy <= 1

nb_prediction = predict_category("Dinner", nb_model, vectorizer)
lr_prediction = predict_category("Dinner", lr_model, vectorizer)

assert isinstance(nb_prediction, str)
assert isinstance(lr_prediction, str)

print("Naive Bayes prediction:", nb_prediction)
print("Logistic Regression prediction:", lr_prediction)
print("All Categorizer tests passed!")