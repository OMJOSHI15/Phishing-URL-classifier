import joblib
import streamlit as st

from features import extract

st.set_page_config(page_title="Phishing URL Checker")
model = st.cache_resource(lambda: joblib.load("models/model.joblib"))()

st.title("Phishing URL Checker")
st.caption("Random Forest on 15 URL features, trained on the PhiUSIIL Phishing URL Dataset (235,795 URLs).")
url = st.text_input("Paste a URL", placeholder="https://example.com/login").strip()
if url:
    p = float(model.predict_proba([extract(url)])[0][1])
    if p >= 0.5:
        st.error(f"Likely PHISHING ({p * 100:.1f}% confidence)")
    else:
        st.success(f"Looks SAFE ({(1 - p) * 100:.1f}% confidence)")
