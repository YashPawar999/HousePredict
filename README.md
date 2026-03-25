# HousePredict
Simple model for Price prediction using an dataset 
# 🏠 House Price Predictor using Machine Learning

## 📌 Project Overview

This project is a **Machine Learning-based House Price Prediction system** built using the **Boston Housing Dataset**.
It predicts house prices based on multiple features such as crime rate, number of rooms, tax rate, and more.

---

## 🎯 Objective

To build a predictive model using **Linear Regression** that estimates housing prices based on input features.

---

## 📊 Dataset

* Dataset: **Boston Housing Dataset**
* Total Records: 506
* Features: 13
* Target Variable: `medv` (Median house price)

### 🔑 Key Features:

* `CRIM` – Crime rate
* `RM` – Average number of rooms
* `TAX` – Property tax rate
* `DIS` – Distance to employment centers
* `LSTAT` – Lower status population percentage

---

## 🛠️ Technologies Used

* Python
* Pandas
* NumPy
* Scikit-learn

---

## ⚙️ Installation

```bash
pip install -r requirements.txt
```

---

## ▶️ How to Run

1. Download the dataset and place `BostonHousing.csv` in the project folder
2. Run the script:

```bash
python house_price_real.py
```

---

## 🧠 Model Used

* **Linear Regression**
* Splitting dataset using **train_test_split**
* Performance measured using **R² Score**

---

## 📈 Output

* Displays model accuracy (R² Score)
* Predicts house price for a sample input

---

## 📁 Project Structure

```
house-price-predictor/
│
├── house_price_real.py
├── BostonHousing.csv
├── requirements.txt
└── README.md
```

---

## 🚀 Future Improvements

* Add **Streamlit UI**
* Use advanced models (Random Forest, XGBoost)
* Feature engineering for better accuracy
* Visualization using Matplotlib/Seaborn

---

## 💡 Conclusion

This project demonstrates how Machine Learning can be applied to real-world problems like **real estate price prediction**.
It provides a simple yet effective implementation suitable for beginners and academic purposes.

---

## 🔗 References

* Boston Housing Dataset
* Scikit-learn Documentation

---

## 👨‍💻 Author

Yash Pawar
AIML Student, Mumbai University

