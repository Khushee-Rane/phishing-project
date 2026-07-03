import streamlit as st
import joblib
import re
from urllib.parse import urlparse

# Load the saved model
model = joblib.load('phishing_model.pkl')

# Must use the SAME feature extraction logic as train.py
def extract_features(url):
    return [
        len(url), url.count('.'), 1 if '@' in url else 0,
        url.count('-'), 1 if urlparse(url).scheme == 'https' else 0
    ]

# UI Design
st.set_page_config(page_title="Mini SOC Phishing Detector", page_icon="🛡️")
st.title("🛡️ Phishing URL Detector")
st.write("A Mini SOC Tool to predict if a URL is malicious.")

url_input = st.text_input("Paste URL here:", "http://verify-bank-update.com")

if st.button("Analyze Risk"):
    if url_input:
        # Extract features and predict
        features = [extract_features(url_input)]
        prediction = model.predict(features)[0]
        prob = model.predict_proba(features)[0][1] # Probability of being phishing

        # Display results
        if prediction == 1:
            st.error(f"🚨 WARNING: High Phishing Risk! ({prob*100:.1f}%)")
        else:
            st.success(f"✅ Safe: This URL looks legitimate. ({prob*100:.1f}% risk)")
            
        st.info(f"Analyzed features: Length: {len(url_input)}, Dots: {url_input.count('.')}, HTTPS: {urlparse(url_input).scheme == 'https'}")
    else:
        st.warning("Please enter a URL first.")