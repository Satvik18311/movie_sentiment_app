# 🎬 Movie Review Sentiment Analyzer

## 📌 Project Overview
This is a Machine Learning app that predicts if a movie review is **Positive**, **Negative**, or **Neutral**. 
It uses a **Logistic Regression** model trained on the IMDB dataset (50,000 reviews).

**Key Features:**
* **Real-time Analysis:** Type a review and get instant feedback.
* **Neutral Sentiment Detection:** Uses a confidence threshold (0.89) to identify "okay" or ambiguous reviews.
* **Tech Stack:** Python, Streamlit, Scikit-Learn.

## ⚙️ How to Run

1.  **Install the requirements:**
    ```bash
    pip install pandas scikit-learn streamlit joblib
    ```

2.  **Train the Model (Run this once):**
    ```bash
    python train.py
    ```

3.  **Start the App:**
    ```bash
    streamlit run app.py
    ```

## 🧠 How it Works
The app uses **TF-IDF** to convert text into numbers. If the model's confidence score is below **89%**, it classifies the review as **Neutral**. Otherwise, it classifies it as Positive or Negative based on the prediction.

---
*Created by [Sarayu Narra](https://www.linkedin.com/in/sarayu-narra-937757327)*