import pandas as pd
import numpy as np
import re
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix
from sklearn.preprocessing import LabelEncoder
import scipy.sparse as sp
import matplotlib.pyplot as plt
import seaborn as sns
import warnings
warnings.filterwarnings('ignore')

DATA = [
    ("Congratulations! You've won $1,000,000! Click http://192.168.1.1/claim to collect your prize NOW!!!", "phishing"),
    ("URGENT: Your bank account has been suspended. Verify immediately at http://secure-bank-verify.xyz/login", "phishing"),
    ("Dear customer, your PayPal account needs verification. Visit http://paypa1.suspicious.tk/verify", "phishing"),
    ("You are selected for a FREE iPhone! Limited time offer. Click http://bit.ly/win-iphone-free now", "phishing"),
    ("WARNING: Your password expires today. Reset at http://login-microsoft.phishing.com/reset", "phishing"),
    ("Hi, please confirm your email address to activate your Amazon account http://amaz0n-support.ml/confirm", "phishing"),
    ("Your account will be closed unless you update your billing info at http://update-billing.ru/paypal", "phishing"),
    ("WINNER NOTIFICATION: Click here to claim your lottery prize http://lottery-wins.tk/claim?id=123", "phishing"),
    ("Security Alert: Unusual login detected. Confirm identity at http://secure.fb-login.xyz/verify", "phishing"),
    ("Cheap medications available! 90% off. Order now http://meds-cheap.xyz/order no prescription needed", "phishing"),
    ("Your Netflix subscription has expired. Renew at http://netf1ix-billing.ml/renew to continue watching", "phishing"),
    ("You have a pending package. Pay $2 shipping fee at http://usps-delivery.phishing.com/pay", "phishing"),
    ("Hello, this is a reminder about tomorrow's team meeting at 10 AM in conference room B.", "safe"),
    ("Please find attached the quarterly financial report for your review. Best regards, Finance Team.", "safe"),
    ("Your order #12345 has been shipped and will arrive by Friday. Track at amazon.com/orders", "safe"),
    ("Hi team, the project deadline has been moved to next Monday. Please update your tasks accordingly.", "safe"),
    ("Thank you for your purchase. Your receipt for $49.99 is attached to this email.", "safe"),
    ("Reminder: Your dentist appointment is scheduled for June 3rd at 2:30 PM.", "safe"),
    ("The server maintenance window is scheduled for Saturday 2 AM - 4 AM. Services may be unavailable.", "safe"),
    ("Please review the attached document and provide your feedback by end of day Thursday.", "safe"),
    ("Your GitHub pull request #42 has been approved and merged into the main branch.", "safe"),
    ("Monthly newsletter: Check out our latest blog posts and product updates this month.", "safe"),
    ("Your flight booking confirmation: Chennai to Bangalore, June 10. Booking ref: ABC123.", "safe"),
    ("Hey, are you free for a quick call this afternoon to discuss the new feature requirements?", "safe"),
    ("The weekly standup notes are attached. Please review action items assigned to you.", "safe"),
]

def extract_url_features(text):
    urls = re.findall(r'http[s]?://\S+', text)
    features = {
        'url_count': len(urls),
        'has_ip_url': int(bool(re.search(r'http[s]?://\d+\.\d+\.\d+\.\d+', text))),
        'has_suspicious_tld': int(bool(re.search(r'\.(xyz|tk|ml|ru|top|click|gq|cf|ga)\/|\.(xyz|tk|ml|ru|top|click|gq|cf|ga)$', text))),
        'has_url_shortener': int(bool(re.search(r'bit\.ly|tinyurl|goo\.gl|t\.co|ow\.ly', text))),
        'urgency_words': sum(1 for w in ['urgent','immediately','expire','suspend','verify','confirm','click now','limited','winner','free','prize'] if w in text.lower()),
        'excessive_caps': int(sum(1 for c in text if c.isupper()) / max(len(text), 1) > 0.2),
        'exclamation_count': text.count('!'),
    }
    return list(features.values())

df = pd.DataFrame(DATA, columns=['text', 'label'])
le = LabelEncoder()
y = le.fit_transform(df['label'])

tfidf = TfidfVectorizer(max_features=200, ngram_range=(1,2), stop_words='english')
X_tfidf = tfidf.fit_transform(df['text'])
X_url = np.array([extract_url_features(t) for t in df['text']])
X = sp.hstack([X_tfidf, sp.csr_matrix(X_url)])

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.25, random_state=42, stratify=y)
clf = RandomForestClassifier(n_estimators=100, random_state=42)
clf.fit(X_train, y_train)

y_pred = clf.predict(X_test)
acc = accuracy_score(y_test, y_pred)
print(f"\n{'='*50}")
print(f"  Model Accuracy: {acc*100:.1f}%")
print(f"{'='*50}")
print("\nClassification Report:")
print(classification_report(y_test, y_pred, target_names=le.classes_))

cm = confusion_matrix(y_test, y_pred)
plt.figure(figsize=(6, 5))
sns.heatmap(cm, annot=True, fmt='d', cmap='Blues',
            xticklabels=le.classes_, yticklabels=le.classes_,
            linewidths=1, linecolor='gray')
plt.title(f'Confusion Matrix (Accuracy: {acc*100:.1f}%)', fontsize=13, pad=12)
plt.ylabel('Actual Label')
plt.xlabel('Predicted Label')
plt.tight_layout()
plt.savefig('confusion_matrix.png', dpi=150)
plt.show()
print("\n✅ Confusion matrix saved as 'confusion_matrix.png'")

def predict_email(email_text):
    tfidf_feat = tfidf.transform([email_text])
    url_feat = sp.csr_matrix([extract_url_features(email_text)])
    combined = sp.hstack([tfidf_feat, url_feat])
    pred = clf.predict(combined)[0]
    prob = clf.predict_proba(combined)[0]
    label = le.inverse_transform([pred])[0]
    confidence = max(prob) * 100
    print(f"\n📧 Email: {email_text[:80]}..." if len(email_text)>80 else f"\n📧 Email: {email_text}")
    print(f"   Result: {'🚨 PHISHING' if label=='phishing' else '✅ SAFE'} ({confidence:.1f}% confidence)")
    return label

print("\n" + "="*50)
print("Testing on new examples:")
print("="*50)
predict_email("URGENT: Your account is compromised! Click http://evil-site.tk/reset immediately!")
predict_email("Hi, please find the meeting notes from today's sprint review attached.")
predict_email("You have won $5000! Claim your prize at http://192.168.0.1/prize")
predict_email("Your monthly invoice is ready. Please review it at your earliest convenience.")
