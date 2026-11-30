import pandas as pd
from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import OneHotEncoder, StandardScaler
from sklearn.pipeline import Pipeline
from sklearn.impute import SimpleImputer
from sklearn.metrics import confusion_matrix, ConfusionMatrixDisplay
import matplotlib.pyplot as plt
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import (
    accuracy_score,
    precision_score,
    recall_score,
    f1_score,
    roc_auc_score,
    classification_report
)
from sklearn.model_selection import train_test_split

df = pd.read_csv("data/raw/da_healthcare_appointments.csv")

features = [
    "specialty",
    "department",
    "insurance_type",
    "patient_age_group",
    "booking_hour"
]

X = df[features]
y = df["no_show"]

categorical_features = [
    "specialty",
    "department",
    "insurance_type",
    "patient_age_group"
]

numeric_features = ["booking_hour"]

preprocessor = ColumnTransformer([
    (
        "categorical",
        Pipeline([
            ("imputer", SimpleImputer(strategy="most_frequent")),
            ("encoder", OneHotEncoder(handle_unknown="ignore"))
        ]),
        categorical_features
    ),
    (
        "numeric",
        Pipeline([
            ("imputer", SimpleImputer(strategy="median")),
            ("scaler", StandardScaler())
        ]),
        numeric_features
    )
])

model = Pipeline([
    ("preprocessor", preprocessor),
    ("classifier", LogisticRegression(class_weight="balanced", max_iter=1000))
])

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42,
    stratify=y
)

model.fit(X_train, y_train)

predictions = model.predict(X_test)
probabilities = model.predict_proba(X_test)[:, 1]

print("LOGISTIC REGRESSION RESULTS")
print("Accuracy:", round(accuracy_score(y_test, predictions), 4))
print("Precision:", round(precision_score(y_test, predictions, zero_division=0), 4))
print("Recall:", round(recall_score(y_test, predictions, zero_division=0), 4))
print("F1 Score:", round(f1_score(y_test, predictions, zero_division=0), 4))
print("ROC-AUC:", round(roc_auc_score(y_test, probabilities), 4))

print("\nClassification Report:")
print(classification_report(y_test, predictions, zero_division=0))

print("\nModel training and evaluation completed.")

cm = confusion_matrix(y_test, predictions)

print("\nCONFUSION MATRIX")
print(cm)

display = ConfusionMatrixDisplay(
    confusion_matrix=cm,
    display_labels=["Attended", "No-show"]
)

display.plot(cmap="Blues")
plt.title("No-show Logistic Regression - Confusion Matrix")
plt.tight_layout()
plt.savefig("visualizations/logistic_regression_confusion_matrix.png")
plt.close()

print("Confusion matrix saved successfully.")

feature_names = model.named_steps["preprocessor"].get_feature_names_out()
coefficients = model.named_steps["classifier"].coef_[0]

importance = pd.DataFrame({
    "feature": feature_names,
    "coefficient": coefficients
})

importance["odds_ratio"] = importance["coefficient"].apply(
    lambda x: __import__("numpy").exp(x)
)

importance["absolute_coefficient"] = importance["coefficient"].abs()

importance = importance.sort_values(
    "absolute_coefficient",
    ascending=False
)

importance.to_csv(
    "reports/logistic_regression_feature_importance.csv",
    index=False
)

print("\nTOP 10 MODEL FEATURES")
print(importance.head(10).round(4).to_string(index=False))

print("\nFeature importance report saved.")

evaluation = pd.DataFrame([
    {"metric": "Accuracy", "value": accuracy_score(y_test, predictions)},
    {"metric": "Precision", "value": precision_score(y_test, predictions, zero_division=0)},
    {"metric": "Recall", "value": recall_score(y_test, predictions, zero_division=0)},
    {"metric": "F1 Score", "value": f1_score(y_test, predictions, zero_division=0)},
    {"metric": "ROC-AUC", "value": roc_auc_score(y_test, probabilities)},
    {"metric": "True Negatives", "value": cm[0, 0]},
    {"metric": "False Positives", "value": cm[0, 1]},
    {"metric": "False Negatives", "value": cm[1, 0]},
    {"metric": "True Positives", "value": cm[1, 1]}
])

evaluation.to_csv(
    "reports/logistic_regression_evaluation.csv",
    index=False
)

print("Model evaluation report saved successfully.")