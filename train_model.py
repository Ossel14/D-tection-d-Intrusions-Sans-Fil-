import pandas as pd
from sklearn.ensemble import RandomForestClassifier
from sklearn.tree import DecisionTreeClassifier
from sklearn.svm import SVC
from sklearn.model_selection import train_test_split, cross_val_score
from sklearn.metrics import classification_report, confusion_matrix
from sklearn.preprocessing import StandardScaler
import joblib
import numpy as np

df = pd.read_csv("wifi_dataset.csv")

features = [
    "rssi", 
    "packet_rate", 
    "deauth_count", 
    "channel_utilization",
    "beacon_rate",
    "probe_requests"
]

X = df[features]
y = df["label"]

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42, stratify=y
)

# -----------------------------------------------
# Compare 3 models — justify your choice in report
# -----------------------------------------------
models = {
    "Decision Tree": DecisionTreeClassifier(random_state=42),
    "Random Forest": RandomForestClassifier(n_estimators=100, random_state=42),
    "SVM": SVC(kernel="rbf", probability=True, random_state=42)
}

print("=== MODEL COMPARISON (Cross-validation) ===\n")
for name, m in models.items():
    scores = cross_val_score(m, X_train, y_train, cv=5, scoring="f1_macro")
    print(f"{name}: {scores.mean():.4f} (+/- {scores.std():.4f})")

# -----------------------------------------------
# Train best model (Random Forest)
# -----------------------------------------------
print("\n=== TRAINING RANDOM FOREST ===\n")
model = RandomForestClassifier(n_estimators=100, random_state=42)
model.fit(X_train, y_train)

predictions = model.predict(X_test)

print("=== CONFUSION MATRIX ===")
print(confusion_matrix(y_test, predictions))

print("\n=== CLASSIFICATION REPORT ===")
print(classification_report(y_test, predictions))

# Feature importance — great for report
print("\n=== FEATURE IMPORTANCE ===")
importances = pd.Series(
    model.feature_importances_, 
    index=features
).sort_values(ascending=False)
print(importances)

# Save
joblib.dump(model, "wifi_model.pkl")
joblib.dump(features, "features.pkl")
print("\nModel saved.")