import pandas as pd
import re
from urllib.parse import urlparse
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import classification_report, accuracy_score
import joblib

# 1. THE FEATURE EXTRACTOR
# This turns a URL string into numbers the AI can understand
def extract_features(url):
    features = []
    # Feature 1: Length of URL (Phishing URLs are often very long)
    features.append(len(str(url)))
    # Feature 2: Count dots (Phishing often uses many subdomains)
    features.append(str(url).count('.'))
    # Feature 3: Check for '@' symbol (Common trick to hide real domain)
    features.append(1 if '@' in str(url) else 0)
    # Feature 4: Count hyphens (Phishing domains use '-' to look like real ones)
    features.append(str(url).count('-'))
    # Feature 5: Is it HTTPS? (0 for No, 1 for Yes)
    features.append(1 if urlparse(str(url)).scheme == 'https' else 0)
    
    return features

# 2. LOAD DATA
# Ensure your CSV file is named 'urls.csv' and has 'url' and 'label' columns
print("Loading dataset...")
df = pd.read_csv("phishing_dataset.csv") 

# 3. PREPARE DATA
print("Extracting features (this may take a minute)...")
X = df['url'].apply(extract_features).tolist()
y = df['label'] # 1 for phishing, 0 for legitimate

# 4. TRAIN MODEL
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
model = RandomForestClassifier(n_estimators=100, random_state=42)
model.fit(X_train, y_train)

# 5. EVALUATE & SAVE
predictions = model.predict(X_test)
print(f"Model Training Complete! Accuracy: {accuracy_score(y_test, predictions):.2%}")
print(classification_report(y_test, predictions))

# Save the trained model and the feature function logic for the web app
joblib.dump(model, 'phishing_model.pkl')
print("Model saved as 'phishing_model.pkl'")