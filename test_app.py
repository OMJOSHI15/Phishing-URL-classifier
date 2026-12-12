from app import app


def test_api():
    c = app.test_client()
    bad = c.post("/api/predict", json={"url": "http://paypal-secure-login-4821.xyz/signin/confirm?id=123"}).get_json()
    good = c.post("/api/predict", json={"url": "https://www.github.com/docs/intro"}).get_json()
    assert bad["phishing"] and not good["phishing"]
    assert c.post("/api/predict", json={}).status_code == 400
    assert c.get("/").status_code == 200
