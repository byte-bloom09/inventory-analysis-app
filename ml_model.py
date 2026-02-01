import pandas as pd
from apps import get_connection, demand_data
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, classification_report

conn = get_connection()
data = demand_data(conn)
conn.close()

df = pd.DataFrame(
    data,
    columns=[
        "shower_category",
        "total_Received",
        "total_sold",
        "sold_percentage",
        "demand_total"
    ]
)

label_map = {
    "High Demand": 2,
    "Average Demand": 1,
    "Low Demand": 0
}

df["demand_encoded"] = df["demand_total"].map(label_map)

# features
X = df[["total_Received", "total_sold", "sold_percentage"]]

# target  ✅ lowercase y
y = df["demand_encoded"]

print(X.head())
print(y.head())

# train-test split
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42
)

print("Training shape:", X_train.shape)
print("Testing shape:", X_test.shape)

# Logistic Regression
model = LogisticRegression(max_iter=1000)

model.fit(X_train, y_train)

y_pred = model.predict(X_test)

print("Accuracy:", accuracy_score(y_test, y_pred))
print("\nClassification Report:")
print(classification_report(y_test, y_pred))
