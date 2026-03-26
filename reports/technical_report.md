# 📘 Technical Report: Customer Churn Prediction System

---

## 1. Introduction

Customer churn prediction is a key problem in data science where businesses aim to identify customers likely to discontinue their services. This project implements a complete end-to-end machine learning pipeline to predict customer churn.

---

## 2. Problem Statement

The goal is to build a classification model that predicts whether a customer will churn (leave) or not based on historical data.

---

## 3. Dataset Description

- Dataset: customer_churn.csv
- Total Records: ~500
- Features:
  - Tenure
  - MonthlyCharges
  - TotalCharges
  - Contract
  - PaymentMethod
  - PaperlessBilling
  - SeniorCitizen
- Target Variable: Churn (binary)

### Data Preprocessing Notes:
- Removed `CustomerID` as it has no predictive value
- Converted categorical variables using Label Encoding

---

## 4. Methodology

### 4.1 Data Loading
- Dataset loaded using pandas

### 4.2 Data Cleaning & Preprocessing
- Dropped irrelevant column: CustomerID
- Encoded categorical features using LabelEncoder
- Split into:
  - Features (X)
  - Target (y)

### 4.3 Exploratory Data Analysis (EDA)
- Distribution analysis of numerical features
- Count plots for categorical variables
- Correlation heatmap for feature relationships

### 4.4 Model Selection
- Algorithm: Random Forest Classifier

#### Reason for selection:
- Handles mixed data types
- Robust to overfitting
- Performs well on classification tasks

### 4.5 Model Training
- Data split: 80% training, 20% testing
- Model trained using training dataset

### 4.6 Model Evaluation
- Accuracy Score
- Confusion Matrix
- Classification Report (Precision, Recall, F1-score)

---

## 5. Results

- Model achieved approximately 80% accuracy
- Good balance between precision and recall
- Effective classification of churn vs non-churn customers

---

## 6. Feature Engineering

- Converted categorical variables into numerical form
- Maintained consistent feature ordering for deployment

---

## 7. Deployment

- Model saved using pickle
- Streamlit used to build an interactive UI
- Users can input customer data and get predictions

---

## 8. System Architecture

User Input (Streamlit UI)
↓
Preprocessing (Encoding)
↓
Trained Model (Random Forest)
↓
Prediction Output


---

## 9. Code Structure

- src/ → modular functions (loading, preprocessing, modeling)
- deployment/ → Streamlit app and model
- notebooks/ → EDA analysis

---

## 10. Challenges Faced

- Feature mismatch between training and deployment
- Encoding inconsistency
- Handling categorical data correctly

---

## 11. Solutions Implemented

- Removed unnecessary columns (CustomerID)
- Ensured consistent feature order
- Matched encoding logic between training and deployment

---

## 12. Future Improvements

- Use advanced models (XGBoost, LightGBM)
- Hyperparameter tuning
- Add probability prediction
- Deploy on cloud (AWS, Render)

---

## 13. Conclusion

The project successfully demonstrates an end-to-end machine learning workflow including data preprocessing, model training, evaluation, and deployment.

It provides a scalable solution for predicting customer churn.
