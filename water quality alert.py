import os
import joblib
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.impute import SimpleImputer
from sklearn.metrics import (accuracy_score, confusion_matrix,
                             precision_score, recall_score, f1_score)
from sklearn.metrics import classification_report
from xgboost import XGBClassifier
df = pd.read_csv("water_potability.csv")
df = df.drop_duplicates()
x = df.drop(columns="Potability")
y = df["Potability"]
x_train, x_test, y_train, y_test = train_test_split(
    x, y, test_size=0.2, stratify=y, random_state=42
)
imputer = SimpleImputer(strategy="median")
x_train = imputer.fit_transform(x_train)
x_test = imputer.transform(x_test)
scale_pos_weight = (y_train == 0).sum() / (y_train == 1).sum()
model = XGBClassifier(
    objective="binary:logistic",
    max_depth=5,
    learning_rate=0.05,
    n_estimators=200,
    random_state=42,
    eval_metric="logloss"
)
model.fit(x_train, y_train)
y_prob = model.predict_proba(x_test)[:, 1]

y_pred = (y_prob >= 0.5).astype(int)
print("Accuracy :", accuracy_score(y_test, y_pred))
print("Confusion matrix:\n", confusion_matrix(y_test, y_pred))
print("Precision:", precision_score(y_test, y_pred))
print("Recall   :", recall_score(y_test, y_pred))
print("F1 score :", f1_score(y_test, y_pred))


os.makedirs("models", exist_ok=True)
joblib.dump(imputer, "models/imputer.pkl")
joblib.dump(model, "models/xgb_model.pkl")






