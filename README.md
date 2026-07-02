# 📧 Phishing Email Detection Model

## Project Overview

The **Phishing Email Detection Model** is a machine learning project that identifies whether an email is **Phishing** or **Safe**. Built using **Scikit-learn**, the model combines **TF-IDF text vectorization** with **engineered URL and keyword-based features** to improve detection accuracy.

This project demonstrates how natural language processing (NLP) and machine learning techniques can be applied to cybersecurity for detecting phishing attempts.

---

## Key Features

- Train on datasets containing phishing and legitimate emails.
- Extract textual features using **TF-IDF Vectorization**.
- Analyze URLs for suspicious characteristics.
- Detect phishing indicators such as:
  - Urgent language
  - Suspicious keywords
  - Excessive capitalization
  - Multiple exclamation marks
  - IP-based URLs
  - URL shorteners
  - Suspicious top-level domains (TLDs)
- Classify emails as **Phishing** or **Safe**.
- Display:
  - Accuracy score
  - Classification report
  - Confusion matrix
- Predict labels for unseen emails with confidence scores.

---

## Tech Stack

- **Python 3.9+**
- **Scikit-learn**
  - RandomForestClassifier
  - TF-IDF Vectorizer
- **Pandas**
- **NumPy**
- **Matplotlib**
- **Seaborn**
- **Regular Expressions (Regex)**

---

## Requirements

- Python 3.9 or later

Install all dependencies:

```bash
pip install -r requirements.txt
```

---

## Installation

Clone the repository:

```bash
git clone https://github.com/RishiChaurasia2005/phishing-email-detection.git
```

Navigate to the project directory:

```bash
cd phishing-email-detection
```

Install the required packages:

```bash
pip install -r requirements.txt
```

---

## Usage

Run the phishing detection model:

```bash
python phishing_detector.py
```

The program will:

- Load the dataset
- Extract textual and engineered features
- Train the machine learning model
- Evaluate model performance
- Predict classifications for new emails

---

## Expected Output

The program displays:

- ✅ Model Accuracy
- 📄 Classification Report
- 📉 Confusion Matrix
- 📧 Predictions for new emails
- 🎯 Confidence scores for each prediction

Example console output:

```text
Accuracy: 98.12%

Classification Report

              precision    recall    f1-score

Safe             0.98       0.99       0.98
Phishing         0.99       0.97       0.98

Confusion Matrix saved as:
confusion_matrix.png
```

---

## Disclaimer

This project is intended **for educational and research purposes only**.

Predictions made by the model should not be considered a substitute for professional email security solutions. Always verify suspicious emails using trusted cybersecurity tools and best practices.

---

## Internship Domain

**Cybersecurity — Thiranex Student Program**

Learn more:

**https://thiranex.in/student**

---

## License

This project does not currently include a license.
- BSD 3-Clause License

Add the corresponding `LICENSE` file before distributing the project.
