"""
HR Analytics: Employee Attrition Analysis and Prediction
Run from project root: python src/analyze_and_model.py
"""
from pathlib import Path
import json
import pandas as pd
import matplotlib.pyplot as plt
from sklearn.model_selection import train_test_split
from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import OneHotEncoder, StandardScaler
from sklearn.pipeline import Pipeline
from sklearn.impute import SimpleImputer
from sklearn.linear_model import LogisticRegression
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import (classification_report, confusion_matrix,
                             roc_auc_score, accuracy_score, precision_score,
                             recall_score, f1_score)

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data" / "hr_employee_attrition.csv"
REPORTS = ROOT / "reports"
REPORTS.mkdir(exist_ok=True)

df = pd.read_csv(DATA)
target = "Attrition"
# EmployeeNumber is an identifier, not a meaningful predictor.
X = df.drop(columns=[target, "EmployeeNumber"])
y = df[target].map({"No": 0, "Yes": 1})

numeric = X.select_dtypes(include="number").columns.tolist()
categorical = X.select_dtypes(exclude="number").columns.tolist()

preprocess = ColumnTransformer([
    ("num", Pipeline([("imputer", SimpleImputer(strategy="median")),
                      ("scale", StandardScaler())]), numeric),
    ("cat", Pipeline([("imputer", SimpleImputer(strategy="most_frequent")),
                      ("onehot", OneHotEncoder(handle_unknown="ignore"))]), categorical)
])

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42, stratify=y
)

models = {
    "Logistic Regression": LogisticRegression(max_iter=1500, class_weight="balanced"),
    "Random Forest": RandomForestClassifier(
        n_estimators=400, min_samples_leaf=3, class_weight="balanced",
        random_state=42, n_jobs=-1
    )
}

results = []
for name, model in models.items():
    pipe = Pipeline([("preprocess", preprocess), ("model", model)])
    pipe.fit(X_train, y_train)
    pred = pipe.predict(X_test)
    score = pipe.predict_proba(X_test)[:, 1]
    results.append({
        "Model": name,
        "Accuracy": accuracy_score(y_test, pred),
        "Precision": precision_score(y_test, pred, zero_division=0),
        "Recall": recall_score(y_test, pred, zero_division=0),
        "F1": f1_score(y_test, pred, zero_division=0),
        "ROC_AUC": roc_auc_score(y_test, score)
    })
    if name == "Random Forest":
        cm = confusion_matrix(y_test, pred)
        fig, ax = plt.subplots(figsize=(5,4))
        ax.imshow(cm)
        ax.set_title("Random Forest - Confusion Matrix")
        ax.set_xlabel("Predicted"); ax.set_ylabel("Actual")
        ax.set_xticks([0,1], ["Stay","Leave"]); ax.set_yticks([0,1], ["Stay","Leave"])
        for (i,j), v in __import__("numpy").ndenumerate(cm):
            ax.text(j, i, str(v), ha="center", va="center")
        fig.tight_layout()
        fig.savefig(REPORTS / "confusion_matrix.png", dpi=150)
        plt.close(fig)

metrics = pd.DataFrame(results)
metrics.to_csv(REPORTS / "model_metrics.csv", index=False)
with open(REPORTS / "model_metrics.json", "w") as f:
    json.dump(results, f, indent=2)

print("Rows:", len(df))
print("Attrition rate:", round(y.mean()*100, 2), "%")
print(metrics.to_string(index=False))
print("\nNote: Synthetic educational dataset. Evaluate recall/precision trade-offs before operational use.")
