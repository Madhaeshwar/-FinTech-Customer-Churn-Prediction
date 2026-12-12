# FinTech Customer Churn Prediction Using Machine Learning

## Project Overview

This project focuses on predicting customer churn in a FinTech savings account platform using Machine Learning techniques.

The main objective is to identify customers who are likely to stop using the platform within the next 90 days. The project analyzes customer demographics, account information, financial activities, and engagement patterns to predict churn probability and classify customers into different risk categories.

## Project Objectives

- Analyze customer behavior and identify churn patterns.
- Perform data cleaning and preprocessing.
- Conduct Exploratory Data Analysis (EDA).
- Develop and compare Machine Learning classification models.
- Predict customer churn probability.
- Classify customers into Low, Medium, and High Risk categories.
- Develop an interactive Streamlit application.
- Provide business insights and customer retention recommendations.

## Dataset Information

- Total records: 100,000 customers.
- Total original features: 17 columns.
- Target variable: `churn_90d`.
- `0` – No Churn.
- `1` – Churn.

The dataset contains customer demographics, employment details, account tenure, transaction behavior, savings information, and customer engagement details.

The dataset used in this project is synthetically generated.

## Technologies Used

- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn
- Scikit-learn
- Streamlit
- Joblib
- Jupyter Notebook
- Git and GitHub
- MySQL (database integration, if included in the submitted implementation)

## Project Workflow

1. Data Understanding
2. Data Cleaning and Preprocessing
3. Exploratory Data Analysis
4. Feature Engineering
5. Train-Test Split
6. Machine Learning Model Development
7. Model Evaluation
8. Threshold Optimization
9. Customer Churn Prediction
10. Risk Classification
11. Streamlit Application Development

## Machine Learning Models

The following classification algorithms were developed and compared:

- Logistic Regression
- Random Forest Classifier
- Extra Trees Classifier

Logistic Regression was selected based on its validation F1-score after threshold optimization.

## Model Performance

Final test-set results using the selected threshold of 0.75:

| Metric | Score |
|---|---:|
| Accuracy | 92.15% |
| Precision | 23.19% |
| Recall | 24.60% |
| F1-Score | 23.87% |
| ROC-AUC | 73.90% |
| PR-AUC | 18.20% |

Note: The dataset is imbalanced, with 5% churn customers. Therefore, accuracy should not be considered alone when evaluating model performance.

## Customer Risk Classification

Customers are classified into three risk categories based on predicted churn probability:

- Low Risk: Probability below 25%.
- Medium Risk: Probability from 25% to below 75%.
- High Risk: Probability of 75% or above.

These probability bands are project-defined thresholds.

## Streamlit Application

The project includes an interactive Streamlit application that provides:

- Individual customer churn prediction.
- Churn probability calculation.
- Customer risk classification.
- Customer risk report visualization.
- Business insights and retention recommendations.

## Project Structure

```text
FinTech-Customer-Churn-Prediction/
│
├── data/
│   ├── raw/
│   └── cleaned/
│
├── models/
│   ├── best_threshold.pkl
│   └── logistic_regression_model.pkl
│
├── notebook/
│   ├── data_understanding.ipynb
│   ├── data_cleaning.ipynb
│   ├── data_exploratory.ipynb
│   ├── feature_engineering.ipynb
│   └── model_development.ipynb
│
├── reports/
│   └── customer_churn_predictions.csv
│
├── app.py
├── .gitignore
└── README.md
```

## How to Run the Project

### 1. Clone the Repository

```bash
git clone https://github.com/Madhaeshwar/-FinTech-Customer-Churn-Prediction.git
```

### 2. Navigate to the Project Folder

```bash
cd -FinTech-Customer-Churn-Prediction
```

### 3. Install Required Libraries

```bash
pip install pandas numpy matplotlib seaborn scikit-learn streamlit joblib
```

### 4. Run the Streamlit Application

```bash
streamlit run app.py
```

## Business Recommendations

- Monitor customers with high predicted churn probability.
- Provide support to customers experiencing repeated payment failures.
- Improve customer support response times.
- Encourage regular account activity.
- Promote savings goals and automatic savings features.
- Develop targeted customer retention strategies.

## Conclusion

This project demonstrates how Machine Learning can be applied to customer churn prediction in the FinTech domain. By analyzing customer behavior and predicting churn probability, the system can help identify customers who may require retention support and assist businesses in developing data-driven customer engagement strategies.