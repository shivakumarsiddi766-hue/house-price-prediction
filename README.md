# 🏠 House Price Prediction using Machine Learning

This project predicts house prices based on features like area, number of bedrooms, and age of the house using **Linear Regression**.

---

## 📌 Project Overview

The goal of this project is to build a machine learning model that can estimate the price of a house given certain input features.

This is a **regression problem**, where the output is a continuous value (price).

---

## 🛠 Tech Stack

* Python
* Pandas
* Scikit-learn

---

## 📊 Dataset

This project uses a **manually created (raw) dataset** for learning purposes.

### Features:

* Area (in square feet)
* Number of bedrooms
* Age of the house (years)

### Target:

* Price (in Lakhs)

---

## 🤖 Model Used

* **Linear Regression**

The model learns the relationship:

price = m1 × area + m2 × bedrooms + m3 × age + c

---

## ⚙️ How It Works

1. Create dataset manually
2. Split features (X) and target (y)
3. Train Linear Regression model
4. Predict house prices
5. Evaluate using R² score

---

## 📈 Results

* Model predicts house prices based on input features
* R² Score: Good fit for small dataset

---

## 🔍 Example Prediction

Input:

* Area = 2000 sq.ft
* Bedrooms = 3
* Age = 5 years

Output:

* Predicted Price ≈ 75–85 Lakhs

---

## ▶️ How to Run

```bash
pip install pandas scikit-learn
python app.py
```

---

## 📁 Project Structure

```
house-price-prediction/
│── app.py
│── README.md
│── requirements.txt
```

---

## 🚀 Future Improvements

* Add more data points
* Use advanced models (Ridge, Lasso)
* Build a web app using Streamlit
* Add feature scaling

---

## 📌 Key Learnings

* Understanding regression
* Feature selection
* Model training and prediction
* Evaluation using R² score

---

## ⭐ Author

**Shiva Kumar**
Aspiring AI/ML Engineer 🚀

---

## 💡 Note

This project is built for learning purposes using a small dataset. Accuracy can be improved with more data.
