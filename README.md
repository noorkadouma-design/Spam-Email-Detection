# Spam Email Detection 📩

## 📌 Project Overview
This project uses Machine Learning and Natural Language Processing (NLP) to classify text messages into two categories:

- **Spam:** Unwanted or suspicious messages.
- **Not Spam (Ham):** Normal messages.

The goal is to build a text classification system that can automatically identify spam messages.

## 🎯 Project Objectives
- Understand and analyze text data.
- Perform data cleaning and preprocessing.
- Convert text into numerical features using TF-IDF.
- Train a Naive Bayes classification model.
- Evaluate model performance.
- Build an interactive web application using Streamlit.

## 🛠️ Technologies & Libraries
- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn
- Scikit-learn
- Natural Language Processing (NLP)
- Streamlit
- Joblib

## 📂 Dataset
The project uses the SMS Spam Collection Dataset from the UCI Machine Learning Repository.

The dataset contains labeled text messages:
- Ham
- Spam

**Note:** Although the repository is named Spam Email Detection, the current dataset contains SMS messages rather than emails.

## ⚙️ Machine Learning Workflow
1. Data Loading
2. Exploratory Data Analysis (EDA)
3. Data Cleaning
4. Label Encoding
5. Train-Test Split
6. Text Vectorization using TF-IDF
7. Naive Bayes Model Training
8. Hyperparameter Tuning using GridSearchCV
9. Model Evaluation

## 📊 Model Evaluation
The model is evaluated using:
- Accuracy
- Precision
- Recall
- F1-Score
- Confusion Matrix

Actual evaluation results are available in the Jupyter Notebook.

## 🚀 Streamlit Application
The project includes an interactive Streamlit application where users can enter a text message and receive a prediction indicating whether it is Spam or Not Spam.

## 📁 Project Structure

```text
Spam-Email-Detection/
│
├── Spam_Email_Detection.ipynb
├── app.py
├── spam_classifier.joblib
├── requirements.txt
└── README.md
```

## 💻 Installation

Install the required libraries:

```bash
pip install -r requirements.txt
```

Run the application:

```bash
streamlit run app.py
```
<img width="1091" height="785" alt="image" src="https://github.com/user-attachments/assets/5eb0b714-b12e-451a-82a1-aae48424f168" />
<img width="1127" height="628" alt="image" src="https://github.com/user-attachments/assets/2fbf3c7e-e842-41b0-b59e-d4c284db66f4" />

## 👩‍💻 Author Nurhan Kadouma
