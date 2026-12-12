from api import app


def test_api():
    c = app.test_client()
    bad = c.post("/api/predict", json={"url": "http://paypal-secure-login-4821.xyz/signin/confirm?id=123"}).get_json()
    good = c.post("/api/predict", json={"url": "https://www.github.com"}).get_json()
    assert bad["phishing"] and not good["phishing"]
    assert c.post("/api/predict", json={}).status_code == 400
    assert c.get("/").status_code == 200


def test_saved_model_flags_known_phishing_url():
    import joblib
    from features import extract
    model = joblib.load("models/model.joblib")
    # phishing URL from the PhiUSIIL dataset
    assert model.predict([extract("https://oix.1665233.xyz/cebar6jw/gbdq1e/8")])[0] == 1
