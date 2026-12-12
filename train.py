"""Train the classifier on the real PhiUSIIL Phishing URL Dataset.

Usage:
  python train.py                  # trains on data/phiusiil_urls.csv.gz
  python train.py --data urls.csv  # any CSV with columns url,label (1 = phishing, 0 = legit)
"""
import argparse
import json

import joblib
import pandas as pd
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, classification_report, f1_score, precision_score, recall_score, roc_auc_score
from sklearn.model_selection import train_test_split

from features import extract

if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--data", default="data/phiusiil_urls.csv.gz")
    df = pd.read_csv(ap.parse_args().data)
    X = [extract(u) for u in df["url"]]
    Xtr, Xte, ytr, yte = train_test_split(X, df["label"], test_size=0.2, random_state=42, stratify=df["label"])
    model = RandomForestClassifier(n_estimators=200, random_state=42, n_jobs=-1).fit(Xtr, ytr)
    pred, prob = model.predict(Xte), model.predict_proba(Xte)[:, 1]
    print(classification_report(yte, pred, target_names=["legit", "phishing"], digits=4))
    metrics = {
        "rows": len(df), "train_rows": len(ytr), "test_rows": len(yte),
        "accuracy": accuracy_score(yte, pred), "precision": precision_score(yte, pred),
        "recall": recall_score(yte, pred), "f1": f1_score(yte, pred), "roc_auc": roc_auc_score(yte, prob),
    }
    metrics = {k: round(v, 4) if isinstance(v, float) else v for k, v in metrics.items()}
    print(json.dumps(metrics, indent=2))
    joblib.dump(model, "models/model.joblib", compress=3)
    json.dump(metrics, open("models/metrics.json", "w"), indent=2)
    print("saved models/model.joblib and models/metrics.json")
