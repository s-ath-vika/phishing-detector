import streamlit as st
import pickle
import numpy as np
import re
import urllib.parse

st.set_page_config(page_title="AI Phishing & Malicious URL Detector", page_icon="🛡️", layout="centered")

@st.cache_resource
def load_model():
    with open('models/phishing_detector.pkl', 'rb') as f:
        return pickle.load(f)

try:
    model = load_model()
except FileNotFoundError:
    st.error("❌ Model file out of sync! Please re-run train.py first.")
    st.stop()

def extract_features(url):
    url_str = str(url).lower()
    if not url_str.startswith(('http://', 'https://')):
        url_to_parse = 'http://' + url_str
    else:
        url_to_parse = url_str
        
    try:
        parsed_url = urllib.parse.urlparse(url_to_parse)
        hostname = parsed_url.hostname if parsed_url.hostname else ""
    except:
        hostname = ""
        
    features = []
    # Core 7 features matching our trained dataset schema perfectly
    features.append(len(url_str))               # url_length
    features.append(len(hostname))              # hostname_length
    features.append(url_str.count('.'))         # count_dots
    features.append(url_str.count('-'))         # count_hyphens
    
    ip_pattern = r'(([0-9]|[1-9][0-9]|1[0-9]{2}|2[0-4][0-9]|25[0-5])\.){3}([0-9]|[1-9][0-9]|1[0-9]{2}|2[0-4][0-9]|25[0-5])'
    features.append(1 if re.search(ip_pattern, hostname) else 0) # is_ip
    
    suspicious_keywords = ['login', 'verify', 'paypal', 'security', 'update', 'banking', 'signin', 'account']
    features.append(sum(1 for kw in suspicious_keywords if kw in url_str)) # qty_keywords
    
    features.append(1 if url_str.startswith('http://') else 0) # is_http
    
    return np.array(features).reshape(1, -1)

st.title("🛡️ Real-Time Intelligent Phishing Detector")
st.write("Enter any URL below to evaluate its threat risk using our newly optimized Machine Learning engine.")

user_url = st.text_input("🔗 Target URL:", placeholder="e.g., http://secure-login-bank.com/update")

if st.button("Analyze Link", type="primary"):
    if user_url.strip() == "":
        st.warning("Please enter a valid URL.")
    else:
        with st.spinner("Analyzing structural data patterns..."):
            live_features = extract_features(user_url)
            
            # Pure model inference - zero code hardcoding tricks!
            prediction = model.predict(live_features)[0]
            probabilities = model.predict_proba(live_features)[0]
            confidence = probabilities[prediction] * 100
            
            st.markdown("---")
            st.subheader("Analysis Results")
            
            if prediction == 1:
                st.error(f"⚠️ **MALICIOUS LINK DETECTED**")
                st.write(f"Our AI is **{confidence:.1f}% confident** that this URL is a phishing or malicious threat based on learned structural features.")
            else:
                st.success(f"✅ **SAFE LINK**")
                st.write(f"Our AI is **{confidence:.1f}% confident** that this URL matches secure, benign browsing signatures.")
                
            with st.expander("📊 View Retrained Machine Learning Features"):
                feat_names = ["URL Length", "Domain Length", "Dot Count", "Hyphen Count", "Uses Raw IP", "Risk Keyword Count", "Is Insecure (HTTP)"]
                raw_values = live_features[0]
                for name, val in zip(feat_names, raw_values):
                    st.write(f"**{name}:** {int(val)}")