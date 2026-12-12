# Phishing URL Classifier

Flask web app and JSON API that flags a URL as phishing or legitimate, using a scikit-learn Random Forest on 15 URL features (length, dots, hyphens, IP host, HTTPS, subdomains, suspicious keywords, entropy and more).

## Run

```
pip install -r requirements.txt
python train.py                  # trains on the real dataset, writes models/model.joblib + models/metrics.json
streamlit run app.py             # Streamlit UI: paste a URL, get phishing/safe with confidence
python api.py                    # Flask page + JSON API at http://127.0.0.1:5000
pytest
```

API: `POST /api/predict` with `{"url": "..."}` returns `{"phishing": true, "probability": 0.97}`.

## Data

Real data: the **PhiUSIIL Phishing URL Dataset** (Prasad & Chandra, 2023, UCI Machine Learning Repository, id 967): 235,795 URLs, 100,945 phishing and 134,850 legitimate. `data/phiusiil_urls.csv.gz` keeps only the raw URL and label from it, relabelled to this repo's convention (1 = phishing; PhiUSIIL itself uses 1 = legitimate). Features are computed from the raw URL by `features.py`; none of PhiUSIIL's precomputed or page-content features are used.

Split: stratified 80/20 train/test, `random_state=42` (188,636 train / 47,159 test). To train on another CSV with columns `url,label`, run `python train.py --data urls.csv`.

## Deploy

Streamlit Community Cloud: New app → repo `OMJOSHI15/phishing-url-classifier`, branch `main`, main file `app.py`. The trained model is committed in `models/`, so no training step is needed.

Render or Railway (Flask API): build `pip install -r requirements.txt`, start `gunicorn api:app`.

## Results

Held-out 20% test set (47,159 URLs) of PhiUSIIL, Random Forest (200 trees):

| Metric | Score |
|---|---|
| Accuracy | 0.9954 |
| Precision (phishing) | 0.9975 |
| Recall (phishing) | 0.9916 |
| F1 (phishing) | **0.9946** |
| ROC-AUC | 0.9968 |

Numbers are in `models/metrics.json`, reproduced by `python train.py`.
