<div align="center">

# 📩 Spam Detection using Naive Bayes

*An end-to-end Text Analytics system for classifying SMS messages as Ham, Spam, or Smishing*

![Python](https://img.shields.io/badge/Python-3.8+-3776AB?style=flat-square&logo=python&logoColor=white)
![Scikit-learn](https://img.shields.io/badge/scikit--learn-ML-F7931E?style=flat-square&logo=scikit-learn&logoColor=white)
![Streamlit](https://img.shields.io/badge/Streamlit-Deployed-FF4B4B?style=flat-square&logo=streamlit&logoColor=white)
![NLP](https://img.shields.io/badge/NLP-Text%20Analytics-4CAF50?style=flat-square)
![License](https://img.shields.io/badge/License-Academic%20Use-blueviolet?style=flat-square)

</div>

---

## 📌 Overview

This project implements a complete **Spam Detection pipeline** using the **Multinomial Naive Bayes** algorithm and NLP techniques. It classifies SMS-style messages into three categories:

| Label | Description |
|-------|-------------|
| 🟢 **Ham** | Legitimate, non-spam messages |
| 🔴 **Spam** | Unwanted or unsolicited messages |
| 🟠 **Smishing** | SMS-based phishing messages |

The project covers the full ML lifecycle — from raw data to a live Streamlit web application.

---

## 🎯 Objectives

- Accurately detect spam and smishing messages using NLP
- Apply text cleaning, stopword removal, and lemmatization
- Compare **Bag of Words** vs **TF-IDF** feature representations
- Train and rigorously evaluate Naive Bayes classifiers
- Deploy the trained model via an interactive Streamlit app

---

## 🗂️ Dataset

The dataset contains SMS-style messages with the following attributes:

| Column | Type | Description |
|--------|------|-------------|
| `LABEL` | Categorical | Message type: `ham`, `spam`, or `smishing` |
| `TEXT` | String | Raw message content |
| `URL` | Binary | Presence of a URL |
| `EMAIL` | Binary | Presence of an email address |
| `PHONE` | Binary | Presence of a phone number |

> The dataset reflects real-world messaging patterns, including phishing and fraud-related content.

---

## 🧠 ML Approach

```
Text Input → Preprocessing → Feature Extraction → Naive Bayes → Prediction
```

| Component | Details |
|-----------|---------|
| **Algorithm** | Multinomial Naive Bayes |
| **Text Processing** | Cleaning, stopword removal, lemmatization |
| **Feature Methods** | Bag of Words (BoW), TF-IDF |
| **Evaluation** | Accuracy, Precision, Recall, F1-score, Confusion Matrix |

---

## 🔄 Project Workflow

```
1. Data Understanding & Exploration
        ↓
2. Text Preprocessing
   (cleaning · stopwords · lemmatization)
        ↓
3. Feature Extraction
   (Bag of Words · TF-IDF)
        ↓
4. Stratified Train–Test Split
        ↓
5. Model Training  (Naive Bayes)
        ↓
6. Evaluation & Error Analysis
        ↓
7. Deployment  →  Streamlit App
```

---

## 📁 Project Structure

```
Spam-Detection-Naive-Bayes/
│
├── notebooks/
│   ├── 01_data_understanding.ipynb
│   ├── 02_text_preprocessing.ipynb
│   ├── 03_feature_extraction.ipynb
│   ├── 04_naive_bayes_training.ipynb
│   └── 05_model_evaluation.ipynb
│
├── app.py               # Streamlit deployment file
├── requirements.txt     # Project dependencies
├── README.md            # Project documentation
└── .gitignore           # Ignored files and folders
```

---

## 🚀 Getting Started

### Installation

```bash
# 1. Clone the repository
git clone https://github.com/your-username/Spam-Detection-Naive-Bayes.git
cd Spam-Detection-Naive-Bayes

# 2. Install dependencies
pip install -r requirements.txt

# 3. Launch the app
streamlit run app.py
```

### Google Colab Deployment

For demo or viva presentations, the app can be exposed via **ngrok**:

```python
from pyngrok import ngrok
ngrok.set_auth_token("YOUR_TOKEN")
public_url = ngrok.connect(8501)
print("App URL:", public_url)
```

Then run `!streamlit run app.py &` in a separate cell.

---

## 📊 Results

| Feature Method | Performance |
|----------------|-------------|
| Bag of Words | Good baseline accuracy |
| **TF-IDF** | **Better overall performance** ✅ |

**Key findings:**
- TF-IDF outperforms Bag of Words in most evaluation metrics
- Naive Bayes achieves strong recall for spam detection
- Smishing messages are effectively identified using textual patterns
- Model generalizes well even with limited training data

---

## ✅ Best Practices

- Clean train–test separation with no data leakage
- Stratified splits to preserve class distribution
- Reproducible, modular preprocessing pipeline
- Well-documented, notebook-based workflow

---

## 🔮 Future Enhancements

- [ ] Add n-gram support for richer context
- [ ] Integrate deep learning models (LSTM / BERT)
- [ ] Real-time SMS or email message integration
- [ ] Cloud deployment (AWS / GCP / Heroku)

---

## 🎓 Academic Relevance

Suitable for ML coursework, NLP projects, mini/major academic submissions, and technical evaluations (viva).

---

## 👤 Author

**Aditi Karn** — Data Analyst

---

<div align="center">
  <sub>This project is intended for <strong>educational and academic use</strong>.</sub>
</div>
