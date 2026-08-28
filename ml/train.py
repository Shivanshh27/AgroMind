import os
import shutil
import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.ensemble import RandomForestClassifier
from sklearn.tree import DecisionTreeClassifier
from sklearn.svm import SVC
from sklearn.neighbors import KNeighborsClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, precision_score, recall_score, f1_score
import joblib

def main():
    print("=== AgroMind Machine Learning Model Training Pipeline ===")
    print("=" * 55)

    dataset_path = os.path.join(os.path.dirname(__file__), "data", "bhopal_crop_recommendation.csv")
    if not os.path.exists(dataset_path):
        raise FileNotFoundError(f"Dataset not found at {dataset_path}")

    df = pd.read_csv(dataset_path)
    print(f"Loaded dataset: {df.shape[0]} rows, {df.shape[1]} columns across {df['label'].nunique()} crop classes.")

    X = df[['N', 'P', 'K', 'temperature', 'humidity', 'ph', 'rainfall']]
    y = df['label']

    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42, stratify=y)

    scaler = StandardScaler()
    X_train_scaled = scaler.fit_transform(X_train)
    X_test_scaled = scaler.transform(X_test)

    models = {
        "Random Forest": RandomForestClassifier(n_estimators=100, random_state=42),
        "Decision Tree": DecisionTreeClassifier(random_state=42),
        "SVM": SVC(probability=True, random_state=42),
        "K-Nearest Neighbors": KNeighborsClassifier(n_neighbors=3),
        "Logistic Regression": LogisticRegression(max_iter=1000, random_state=42)
    }

    results = []
    best_model_name = None
    best_f1 = -1.0
    best_model_obj = None

    for name, model in models.items():
        if name in ["SVM", "Logistic Regression", "K-Nearest Neighbors"]:
            model.fit(X_train_scaled, y_train)
            preds = model.predict(X_test_scaled)
        else:
            model.fit(X_train, y_train)
            preds = model.predict(X_test)

        acc = accuracy_score(y_test, preds)
        prec = precision_score(y_test, preds, average='weighted', zero_division=0)
        rec = recall_score(y_test, preds, average='weighted', zero_division=0)
        f1 = f1_score(y_test, preds, average='weighted', zero_division=0)

        results.append({"Model": name, "Accuracy": acc, "Precision": prec, "Recall": rec, "F1-Score": f1})
        print(f"[{name}] Acc: {acc:.4f} | Prec: {prec:.4f} | Rec: {rec:.4f} | F1: {f1:.4f}")

        if f1 > best_f1:
            best_f1 = f1
            best_model_name = name
            best_model_obj = model

    print("-" * 55)
    print(f"Selected Production Model: {best_model_name} (F1: {best_f1:.4f})")

    # Save artifacts to ml/models/
    ml_models_dir = os.path.join(os.path.dirname(__file__), "models")
    os.makedirs(ml_models_dir, exist_ok=True)
    
    model_path = os.path.join(ml_models_dir, "crop_model.joblib")
    scaler_path = os.path.join(ml_models_dir, "scaler.joblib")

    joblib.dump(best_model_obj, model_path)
    joblib.dump(scaler, scaler_path)
    print(f"Saved artifacts to {ml_models_dir}")

    # Copy to backend/app/ml/ for server inference
    backend_ml_dir = os.path.join(os.path.dirname(__file__), "..", "backend", "app", "ml")
    os.makedirs(backend_ml_dir, exist_ok=True)
    shutil.copy(model_path, os.path.join(backend_ml_dir, "crop_model.joblib"))
    shutil.copy(scaler_path, os.path.join(backend_ml_dir, "scaler.joblib"))
    print(f"Copied artifacts to {backend_ml_dir}")

if __name__ == "__main__":
    main()
