"""Train the classifier.

Usage:
  python train.py                  # demo: trains on a synthetic dataset
  python train.py --data urls.csv  # real data: CSV with columns url,label (1 = phishing, 0 = legit)
"""
import argparse
import random

import joblib
import pandas as pd
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import classification_report
from sklearn.model_selection import train_test_split

from features import extract

LEGIT = ["google.com", "github.com", "wikipedia.org", "amazon.in", "youtube.com", "stackoverflow.com",
         "linkedin.com", "microsoft.com", "python.org", "charusat.ac.in", "flipkart.com", "nptel.ac.in"]
PATHS = ["", "/", "/about", "/docs/intro", "/search?q=python", "/blog/2026/post-1", "/in/someone", "/courses/ml"]
BRANDS = ["paypal", "sbi", "hdfc", "amazon", "google", "microsoft", "netflix"]
TLDS = ["xyz", "top", "tk", "ru", "info", "click"]


def synthetic(n=3000, seed=0):
    r = random.Random(seed)
    rows = []
    for _ in range(n):
        rows.append(("https://www." + r.choice(LEGIT) + r.choice(PATHS), 0))
        b, t = r.choice(BRANDS), r.choice(TLDS)
        kind = r.randint(0, 2)
        if kind == 0:
            u = f"http://{b}-{r.choice(['secure', 'login', 'verify'])}-{r.randint(10, 9999)}.{t}/signin/confirm?id={r.randint(1, 10**8)}"
        elif kind == 1:
            u = f"http://{r.randint(1, 255)}.{r.randint(0, 255)}.{r.randint(0, 255)}.{r.randint(1, 255)}/{b}/account/update.php"
        else:
            u = f"https://{b}.com.{r.choice(['secure-login', 'verify-account'])}.{t}/password/reset@{r.randint(100, 999)}"
        rows.append((u, 1))
    return pd.DataFrame(rows, columns=["url", "label"])


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--data")
    df = pd.read_csv(ap.parse_args().data) if ap.parse_args().data else synthetic()
    X = [extract(u) for u in df["url"]]
    Xtr, Xte, ytr, yte = train_test_split(X, df["label"], test_size=0.2, random_state=42, stratify=df["label"])
    model = RandomForestClassifier(n_estimators=200, random_state=42).fit(Xtr, ytr)
    print(classification_report(yte, model.predict(Xte), target_names=["legit", "phishing"]))
    joblib.dump(model, "model.joblib")
    print("saved model.joblib")
