import pandas as pd
from sklearn.model_selection import train_test_split, StratifiedKFold, cross_val_score
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.naive_bayes import MultinomialNB
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, classification_report
from sklearn.pipeline import make_pipeline

def keyword_category(description):
    """
    Categorize a transaction using predefined keywords.
    Returns None when no reliable keyword match is found.
    """
    if not isinstance(description, str) or not description.strip():
        return None

    note = description.lower().strip()

    keyword_rules = {
        "Apparel": [
            "hoodie", "earphone", "shoe", "cap", "belt", "mask"
        ],
        "Beauty": [
            "showergel"
        ],
        "Education": [
            "fee", "tuition", "education"
        ],
        "Food": [
            "brownie", "dinner", "snack", "pizza", "lunch",
            "tea", "creamstone", "ramen", "tamen", "egg",
            "drink", "kfc", "cake", "shawarma", "soup",
            "parotta", "brunch", "banana", "meal", "poori",
            "pepsi", "chocolate", "coffee", "biscuit", "dairy milk",
            "horlicks", "milk", "corn", "puffs", "bun",
            "momos", "breakfast", "ice cream", "vadapaav",
            "zomato", "water", "pongal", "bingo", "ketchup"
        ],
        "Gift": [
            "birthday"
        ],
        "Household": [
            "mirror", "bean bag", "rent", "household"
        ],
        "Petty cash": [
            "cashback"
        ],
        "Salary": [
            "salary"
        ],
        "Self-development": [
            "book", "books"
        ],
        "Social Life": [
            "badminton", "games", "spiderman"
        ],
        "Transportation": [
            "metro", "auto", "travel", "train", "bus",
            "rapido", "cab", "taxi", "station", "toll",
            "refund for bus ticket"
        ]
    }

    matches = []

    for category, keywords in keyword_rules.items():
        if any(keyword in note for keyword in keywords):
            matches.append(category)

    if len(matches) == 1:
        return matches[0]

    return None

def predict_category_with_keywords(description, model, vectorizer):
    """
    Predict a transaction category using keyword rules first.
    If no reliable keyword match exists, use the ML model.
    """
    keyword_result = keyword_category(description)

    if keyword_result is not None:
        return keyword_result

    return predict_category(description, model, vectorizer)

def categorize_transactions(data):
    """Train and evaluate transaction categorization models."""
    data = data.dropna(subset=["Note", "Category"])

    category_counts = data["Category"].value_counts()
    data = data[data["Category"].isin(category_counts[category_counts >= 5].index)]

    X = data["Note"].astype(str)
    y = data["Category"]

    cv = StratifiedKFold(n_splits=5, shuffle=True, random_state=42)

    nb_pipeline = make_pipeline(TfidfVectorizer(), MultinomialNB())

    lr_pipeline = make_pipeline(
        TfidfVectorizer(),
        LogisticRegression(max_iter=1000)
    )

    nb_scores = cross_val_score(nb_pipeline, X, y, cv=cv, scoring="accuracy")
    lr_scores = cross_val_score(lr_pipeline, X, y, cv=cv, scoring="accuracy")

    print("\n5-Fold Cross-Validation Results:")
    print("Naive Bayes Mean Accuracy:", nb_scores.mean())
    print("Logistic Regression Mean Accuracy:", lr_scores.mean())

    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42, stratify=y
    )
    vectorizer = TfidfVectorizer()

    X_train_tfidf = vectorizer.fit_transform(X_train)
    X_test_tfidf = vectorizer.transform(X_test)

    model = MultinomialNB()

    model.fit(X_train_tfidf, y_train)

    lr_model = LogisticRegression(max_iter=1000)

    lr_model.fit(X_train_tfidf, y_train)

    y_pred = model.predict(X_test_tfidf)

    accuracy = accuracy_score(y_test, y_pred)

    lr_pred = lr_model.predict(X_test_tfidf)

    lr_accuracy = accuracy_score(y_test, lr_pred)

    print("\nLogistic Regression Accuracy:", lr_accuracy)
    print("\nLogistic Regression Report:")
    print(classification_report(y_test, lr_pred, zero_division=0))

    print("Model Accuracy:", accuracy)
    print("\nClassification Report:")
    print(classification_report(y_test, y_pred, zero_division=0))

    return model, lr_model, vectorizer, accuracy, lr_accuracy

def predict_category(description, model, vectorizer):
    """Predict a transaction category using the trained ML model."""
    description_tfidf = vectorizer.transform([description])

    prediction = model.predict(description_tfidf)

    return prediction[0]