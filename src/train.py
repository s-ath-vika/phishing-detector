import pandas as pd
import numpy as np
import pickle
import os
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import classification_report, accuracy_score, confusion_matrix

print("🧠 Loading the processed feature dataset...")
dataset_path = 'data/url_dataset.csv'

if not os.path.exists(dataset_path):
    print(f"❌ Error: Cannot find '{dataset_path}'. Did you finish Phase 1 successfully?")
    exit()

df = pd.read_csv(dataset_path)

# Separate features (X) and target labels (y)
X = df.drop(columns=['label'])
y = df['label']

print(f"📊 Feature matrix shape: {X.shape}")
print("⚔️ Splitting dataset into Training (80%) and Testing (20%) sets...")
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42, stratify=y)

print("🚀 Training the Random Forest Classifier (this may take a moment)...")
# Using random_state for reproducible results, n_estimators=100 creates an ensemble of 100 decision trees
model = RandomForestClassifier(n_estimators=100, random_state=42, n_jobs=-1)
model.fit(X_train, y_train)

print("🧪 Model training complete! Evaluating on test data...")
y_pred = model.predict(X_test)

# Calculate and print metrics
accuracy = accuracy_score(y_test, y_pred)
print(f"\n🎯 Overall Accuracy: {accuracy * 100:.2f}%")

print("\n📋 Detailed Classification Report:")
print(classification_report(y_test, y_pred, target_names=['Safe (0)', 'Malicious (1)']))

print("💾 Saving the trained model artifact...")
os.makedirs('models', exist_ok=True)
model_output_path = 'models/phishing_detector.pkl'

with open(model_output_path, 'wb') as f:
    pickle.dump(model, f)

print(f"✅ Success! Your model is saved as a reusable file at: {model_output_path}")