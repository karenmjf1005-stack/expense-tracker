import pandas as pd
from sklearn.model_selection import train_test_split, StratifiedKFold, cross_val_score
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.naive_bayes import MultinomialNB
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, classification_report
from sklearn.pipeline import make_pipeline

def categorize_transactions(data):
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
    description_tfidf = vectorizer.transform([description])

    prediction = model.predict(description_tfidf)

    return prediction[0]