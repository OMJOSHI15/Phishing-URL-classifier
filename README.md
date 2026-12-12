# Phishing URL Classifier

Flask web app and JSON API that flags a URL as phishing or legitimate, using a scikit-learn Random Forest on 15 URL features (length, dots, hyphens, IP host, HTTPS, subdomains, suspicious keywords, entropy and more).

## Run

```
pip install -r requirements.txt
python train.py                  # writes model.joblib
python app.py                    # http://127.0.0.1:5000
pytest
```

API: `POST /api/predict` with `{"url": "..."}` returns `{"phishing": true, "probability": 0.97}`.

## Data

`python train.py` with no arguments trains on a small synthetic dataset, so the demo works offline. Its 100% score is NOT a real result. For a real result, download a labelled URL dataset (for example PhishTank / Kaggle "Phishing Site URLs") as a CSV with columns `url,label` (1 = phishing) and run `python train.py --data urls.csv`. Put the real F1 score here.

## Deploy

Render or Railway: build `pip install -r requirements.txt && python train.py`, start `gunicorn app:app`.

## Results

Real-dataset accuracy / F1: _fill in after training on real data_
