import joblib
from flask import Flask, jsonify, render_template_string, request

from features import extract

app = Flask(__name__)
model = joblib.load("models/model.joblib")

PAGE = """<!doctype html><title>Phishing URL Checker</title>
<body style="font-family:sans-serif;max-width:560px;margin:60px auto">
<h2>Phishing URL Checker</h2>
<form method="post"><input name="url" style="width:100%;padding:8px" placeholder="https://example.com/login" value="{{ url }}" required>
<button style="margin-top:10px;padding:8px 16px">Check</button></form>
{% if result %}<p style="font-size:1.2em"><b>{{ result }}</b> ({{ pct }}% phishing probability)</p>{% endif %}</body>"""


def score(url):
    return float(model.predict_proba([extract(url)])[0][1])


@app.route("/", methods=["GET", "POST"])
def home():
    url = request.form.get("url", "").strip()
    if not url:
        return render_template_string(PAGE, url="", result=None)
    s = score(url)
    return render_template_string(PAGE, url=url, result="Likely PHISHING" if s >= 0.5 else "Looks legitimate", pct=round(s * 100, 1))


@app.post("/api/predict")
def predict():
    url = (request.get_json(silent=True) or {}).get("url", "").strip()
    if not url:
        return jsonify(error="url required"), 400
    s = score(url)
    return jsonify(url=url, phishing=s >= 0.5, probability=round(s, 4))


if __name__ == "__main__":
    app.run(debug=False)
