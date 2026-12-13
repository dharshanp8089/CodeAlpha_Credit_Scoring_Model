# AI-Based Credit Scoring and Risk Prediction System

[![Streamlit App](https://static.streamlit.io/badges/streamlit_badge_black_white.svg)](https://codealphacreditscoringmodel-hdvpquhfnaavlnkazykrqz.streamlit.app/)

**Live Application:** [Open CreditLens AI on Streamlit Cloud](https://codealphacreditscoringmodel-hdvpquhfnaavlnkazykrqz.streamlit.app/)

## Project Overview

The **AI-Based Credit Scoring and Risk Prediction System** is a Machine Learning project designed to predict the creditworthiness of loan applicants based on their financial and personal information.

The system analyzes applicant details and classifies them into two categories:

- **Good Credit:** Applicants with a lower predicted credit risk.
- **Bad Credit:** Applicants with a higher predicted credit risk.

The project uses Machine Learning algorithms to support faster, more consistent credit risk assessment. It also provides an interactive Streamlit dashboard where users can enter applicant details and receive predictions.

## Objectives

- Develop an AI-based credit scoring system.
- Analyze applicant information using data preprocessing techniques.
- Train and compare multiple Machine Learning models.
- Predict credit risk using applicant data.
- Evaluate model performance using standard metrics.
- Build an interactive web application using Streamlit.

## Technologies Used

| Technology | Purpose |
|---|---|
| Python | Programming language |
| Pandas | Data manipulation |
| NumPy | Numerical operations |
| Scikit-learn | Machine Learning |
| Matplotlib | Data visualization |
| Seaborn | Statistical visualization |
| Streamlit | Web application and dashboard |

## Machine Learning Algorithms

### 1. Logistic Regression
Used as a classification algorithm to predict whether an applicant belongs to the Good Credit or Bad Credit category.

### 2. Random Forest Classifier
Uses multiple decision trees to perform classification and predict credit risk.

## Project Workflow

1. **Data Collection:** Load the credit scoring dataset.
2. **Data Inspection:** Examine dataset structure, features and missing values.
3. **Data Preprocessing:** Clean the data and prepare features for model training.
4. **Feature Encoding:** Convert categorical variables into numerical representations.
5. **Train-Test Split:** Divide 1,000 records into 800 training records and 200 testing records.
6. **Model Training:** Train Logistic Regression and Random Forest models.
7. **Model Evaluation:** Compare accuracy, precision, recall, F1-score and ROC-AUC.
8. **Web Application:** Build a Streamlit dashboard for credit risk prediction.

## Dataset Information

- Total records: 1,000
- Training records: 800
- Testing records: 200
- Original input attributes: 20
- Processed features: 61
- Prediction classes: Good Credit and Bad Credit

## Model Performance

The following results were obtained during model evaluation on the test dataset.

| Evaluation Metric | Logistic Regression | Random Forest |
|---|---:|---:|
| Accuracy | 78.00% | 76.00% |
| Precision | 0.6667 | 0.6765 |
| Recall | 0.5333 | 0.3833 |
| F1-Score | 0.5926 | 0.4894 |
| ROC-AUC | 0.8040 | 0.7949 |

### Model Comparison

Logistic Regression achieved higher test accuracy, recall, F1-score and ROC-AUC than Random Forest in this experiment.

Therefore, Logistic Regression showed better overall performance on this test dataset. These results are experimental and do not establish that the model is suitable for real-world lending decisions.

## Streamlit Web Application

**Live Deployed App:** https://codealphacreditscoringmodel-hdvpquhfnaavlnkazykrqz.streamlit.app/

The project includes an interactive Streamlit application that allows users to:

- Enter applicant financial and personal details.
- Submit applicant information.
- Receive a Good Credit or Bad Credit prediction.
- View the model's prediction output through a dashboard.

## Project Structure

```text
Credit_Scoring_Model/
│
├── data/
│
├── models/
│
├── outputs/
│
├── reports/
│
├── src/
│
├── app.py
├── load_data.py
├── inspect_data.py
├── preprocess.py
├── train_model.py
├── evaluate_model.py
├── requirements.txt
├── .gitignore
└── README.md
```

*Note: Adjust the filenames and folder contents above to match your actual project.*

## Installation and Setup

### Step 1: Clone the Repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

### Step 2: Open the Project Folder

```bash
cd Credit_Scoring_Model
```

### Step 3: Create a Virtual Environment

```bash
python -m venv venv
```

### Step 4: Activate the Virtual Environment

Windows:

```bash
venv\Scripts\activate
```

### Step 5: Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 6: Run the Streamlit Application

```bash
streamlit run app.py
```

The application will open in your browser.

## Future Enhancements

- Integrate a larger and more diverse credit dataset.
- Improve model performance through hyperparameter tuning.
- Add explainable AI techniques to understand predictions.
- Include additional model evaluation visualizations.
- Improve dashboard design and user experience.
- Add secure user authentication and prediction history.

## Project Outcome

Successfully developed an AI-based credit scoring system using Python and Machine Learning.

The project demonstrates the complete Machine Learning workflow, including data preprocessing, model training, evaluation, comparison and Streamlit application development.

## Disclaimer

This project is developed for educational and demonstration purposes. Its predictions should not be used as the sole basis for actual loan approval or rejection.

## Author

**B.E. Artificial Intelligence and Machine Learning Student**

**Project:** AI-Based Credit Scoring and Risk Prediction System

**Domain:** Machine Learning | Artificial Intelligence | FinTech
