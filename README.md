# 🛡️ Real-Time Intelligent Phishing & Malicious URL Detector

An AI-powered cybersecurity project that analyzes URLs in real time and predicts whether they are **Safe** or  **Unsafe**.

Unlike traditional systems that rely only on blacklists, this project uses **Machine Learning** to detect suspicious links by analyzing URL patterns, structure, and security indicators.

---

## 🚀 Features

✅ Real-time URL scanning  
✅ Detects phishing and malicious links as **Unsafe**
✅ Machine learning-based prediction system  
✅ Feature extraction from URLs  
✅ Interactive web interface using Streamlit  
✅ Fast and lightweight deployment  

---

## 🤖 How It Works

When a user enters a URL, the system extracts multiple features from it and sends them to the trained ML model.

### 1. URL Length Analysis
Phishing URLs are often unusually long.

Example:
```text
https://paypal-secure-login-verification-update.com
```

---

### 2. Hyphen & Dot Detection
Suspicious links often contain excessive:

- Hyphens (`-`)
- Dots (`.`)
- Multiple subdomains

Example:
```text
http://secure-login.verify.account-update.com
```

---

### 3. Suspicious Keyword Detection
The model checks for risky terms such as:

- login  
- verify  
- bank  
- money  
- account  
- free  

---

### 4. HTTPS Security Check
Checks whether the URL uses:

- `https://` → More secure  
- `http://` → Potentially suspicious  

---

### 5. Machine Learning Prediction
After analyzing the link:

- The custom script extracts structural numerical features (like length and character counts) directly from the raw URL string.
- These numbers are fed into the trained Random Forest model.
- The model evaluates the feature weights and instantly predicts whether the URL is safe or malicious.
---

## 📊 Dataset

The model was trained using a dataset of **650,000+ URLs** which helps improve prediction accuracy.

---



## 📂 Project Structure

```bash
phishing-detector/
│
├── data/
│   ├── url_dataset.csv          # Generated feature matrix (Git ignored)
│
├── models/
│   ├── phishing_detector.pkl    # Generated locally after running train.py (Git ignored)
│
├── src/
│   ├── prepare_data.py          # Advanced 7-column feature extraction
│   ├── train.py                 # Random Forest training & evaluation
│
├── app.py                       # Interactive Streamlit Web Dashboard
├── requirements.txt             # Python library dependencies
└── README.md                    # Project documentation
```

---

## 🛠️ Tech Stack

- Python  
- Pandas  
- NumPy  
- Scikit-learn  
- Streamlit  
- Pickle 

---

## 💻 Usage

1. Open the Streamlit app in browser  
2. Paste any suspicious URL  
3. Click on **Analyze Link**  
4. View the prediction result:

- ✅ **SAFE LINK**  
- ⚠️ **MALICIOUS LINK DETECTED** 


---

## 🎯 Use Cases
 
- Fraud prevention  
- Personal cybersecurity awareness  
- Educational cybersecurity projects  
- URL verification before clicking suspicious links  

---

## 📚 What I Learned

- Feature engineering for cybersecurity problems  
- Machine learning model training  
- Working with Streamlit and Pickle
- Working with large datasets  
- Model deployment basics  

---

## ⭐ Support

If you found this project helpful, consider giving it a star ⭐

---