import pandas as pd
import os
import re
import urllib.parse

print("📂 Loading your Kaggle dataset...")
input_path = 'data/malicious_phish.csv'
output_path = 'data/url_dataset.csv'

if not os.path.exists(input_path):
    print(f"❌ Error: Could not find '{input_path}'.")
    exit()

df = pd.read_csv(input_path)

# Convert labels to Binary (0 = Safe, 1 = Malicious)
df['label'] = df['type'].apply(lambda x: 0 if x == 'benign' else 1)

print("⚙️ Running UPGRADED Feature Engineering engine over 650k+ URLs...")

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
        
    features = {}
    
    # --- Base Lexical Features ---
    features['url_length'] = len(url_str)
    features['hostname_length'] = len(hostname)
    features['count_dots'] = url_str.count('.')
    features['count_hyphens'] = url_str.count('-')
    
    # IP Address check
    ip_pattern = r'(([0-9]|[1-9][0-9]|1[0-9]{2}|2[0-4][0-9]|25[0-5])\.){3}([0-9]|[1-9][0-9]|1[0-9]{2}|2[0-4][0-9]|25[0-5])'
    features['is_ip'] = 1 if re.search(ip_pattern, hostname) else 0
    
    # --- 🌟 NEW ADVANCED FEATURES 🌟 ---
    # Feature 6: Risk Keyword Counter
    suspicious_keywords = ['login', 'verify', 'paypal', 'security', 'update', 'banking', 'signin', 'account']
    features['qty_keywords'] = sum(1 for kw in suspicious_keywords if kw in url_str)
    
    # Feature 7: Protocol Security (1 if insecure http, 0 if https or unstated)
    features['is_http'] = 1 if url_str.startswith('http://') else 0
    
    return features

# Apply upgraded features across the dataset
features_list = []
for index, row in df.iterrows():
    feats = extract_features(row['url'])
    feats['label'] = row['label']
    features_list.append(feats)
    
    if index % 150000 == 0 and index > 0:
        print(f"Processed {index} / {len(df)} URLs...")

# Save our fresh 7-column feature matrix
processed_df = pd.DataFrame(features_list)
processed_df.to_csv(output_path, index=False)

print(f"\n✅ Success! Upgraded dataset saved to {output_path}")
print(f"📊 Matrix structure: {processed_df.shape} (Now with 7 core features!)")
print(df['label'].value_counts().rename({0: 'Safe (0)', 1: 'Malicious (1)'}))