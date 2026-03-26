# 🚀 Customer Churn Prediction System

An end-to-end Data Science project that predicts whether a customer will churn using Machine Learning and provides a real-time prediction interface using Streamlit.

---

## 📌 1. Project Overview

Customer churn is a major challenge for businesses as it directly impacts revenue and growth. This project aims to build a predictive system that identifies customers likely to churn so that businesses can take proactive retention measures.

This project covers the complete data science lifecycle:
- Data preprocessing
- Exploratory Data Analysis (EDA)
- Model building
- Model evaluation
- Deployment using Streamlit

---

## 🎯 2. Objectives

- Predict customer churn using historical data
- Identify important factors influencing churn
- Provide actionable business insights
- Deploy a working prediction system

---

## 📊 3. Dataset Description

- File: `customer_churn.csv`
- Records: ~500
- Features:
  - Tenure
  - MonthlyCharges
  - TotalCharges
  - Contract
  - PaymentMethod
  - PaperlessBilling
  - SeniorCitizen
- Target Variable: Churn (0 or 1)

### 🔹 Data Preprocessing Steps:
- Removed `CustomerID` (non-informative feature)
- Handled categorical variables using Label Encoding
- Ensured consistent feature order for deployment

---

## 🛠️ 4. Tech Stack

- **Programming Language:** Python  
- **Libraries:**
  - pandas, numpy → data handling
  - matplotlib, seaborn → visualization
  - scikit-learn → machine learning
  - streamlit → deployment UI

---

## 📁 5. Project Structure
customer-churn-project/
│
├── data/
│ └── customer_churn.csv
│
├── src/
│ ├── data_loader.py
│ ├── preprocessing.py
│ ├── model.py
│ └── evaluate.py
│
├── deployment/
│ ├── app.py
│ ├── model.pkl
│ └── features.pkl
│
├── reports/
│ ├── technical_report.md
│ └── business_report.md
│
├── presentation/
│ └── slides.pptx
│
├── capstone_project.ipynb
├── requirements.txt
└── README.md


---

## 🔄 6. Workflow

### Step 1: Data Loading
- Load dataset using pandas

### Step 2: Data Preprocessing
- Remove unnecessary columns
- Encode categorical variables
- Split into features and target

### Step 3: Exploratory Data Analysis (EDA)
- Distribution analysis
- Correlation heatmap
- Pattern identification

### Step 4: Model Training
- Algorithm: Random Forest Classifier
- Train-test split (80-20)

### Step 5: Model Evaluation
- Accuracy Score
- Confusion Matrix
- Classification Report

### Step 6: Model Saving
- Model saved using pickle for deployment

### Step 7: Deployment
- Streamlit-based web interface
- Real-time prediction system

---

## ▶️ 7. Installation & Setup

### 🔹 Step 1: Clone Repository
git clone<https://github.com/Akansha-Ojha/Comprehensive_Data-Science-Project>
cd customer-churn-project


### 🔹 Step 2: Install Dependencies
pip install -r requirements.txt


---

## 🚀 8. How to Run the Project

### 🔹 Run Notebook (Analysis)
jupyter notebook capstone_project.ipynb


### 🔹 Train Model (if needed)
python train.py


### 🔹 Run Streamlit App
streamlit run deployment/app.py


---

## 📊 9. Model Performance

- Accuracy: ~80%
- Evaluation Metrics:
  - Precision
  - Recall
  - F1-score
  - Confusion Matrix

---

## 📈 10. Key Insights

- Customer behavior significantly impacts churn
- Contract type and billing methods influence retention
- Certain customer segments are more likely to churn

---

## 💡 11. Business Recommendations

- Target high-risk customers with personalized offers
- Improve customer engagement strategies
- Optimize pricing and subscription plans
- Use predictive insights for decision-making

---

## 🌐 12. Deployment Details

- Model deployed using Streamlit
- User inputs customer data via UI
- System predicts churn in real-time

### Output:
- 0 → Customer will stay
- 1 → Customer will churn

---

## 🧪 13. Testing & Validation

- Model tested on unseen data
- Validated using standard evaluation metrics

---

## ⚠️ 14. Challenges Faced

- Feature mismatch during deployment
- Encoding inconsistencies
- Maintaining feature order

### Solutions:
- Removed unnecessary columns
- Ensured consistent preprocessing
- Matched feature order between training and deployment

---

## 🚀 15. Future Improvements

- Hyperparameter tuning
- Use advanced models (XGBoost, LightGBM)
- Add probability prediction
- Deploy on cloud platforms
- Build interactive dashboards

---

## 👩‍💻 16. Author

Akansha

---

## ⭐ 17. Highlights

This project demonstrates:
- End-to-end ML pipeline
- Modular coding practices
- Real-world business problem solving
- Deployment skills (Streamlit)

---