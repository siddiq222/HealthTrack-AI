# HealthTrack AI – Symptom-Based Health Condition Prediction

## 1. Project Overview

HealthTrack AI is a machine learning-based web application that predicts potential health conditions based on symptoms selected by the user.

The application uses a trained Machine Learning model to analyze the selected symptoms and provides the top 3 potential health conditions along with their confidence scores.

It is built using Python, Scikit-learn, Pandas, and Streamlit.

**Note:** This project is an educational prototype developed using a mock dataset. It is not intended to provide medical diagnoses or replace professional medical advice.

## 2. Problem Statement

Identifying possible health conditions based on symptoms can be challenging for individuals.

The objective of this project is to develop a simple web application that demonstrates how machine learning can be used to analyze symptom patterns and suggest potential health conditions.

Users can select their symptoms and receive the top 3 model predictions with corresponding confidence scores.

## 3. Key Features

- Interactive symptom selection using checkboxes.
- Input validation to ensure at least one symptom is selected.
- Machine Learning-based health condition prediction.
- Displays the top 3 potential health conditions.
- Shows confidence scores for each prediction.
- Saves prediction history in a CSV file.
- Separate prediction results page.
- Exception handling for prediction failures.

## 4. Technologies Used

| Technology | Purpose |
|---|---|
| Python | Programming language |
| Pandas | Data manipulation |
| NumPy | Numerical operations |
| Scikit-learn | Machine Learning model development |
| Streamlit | Web application development |
| Matplotlib | Data visualization |
| Seaborn | Statistical visualization |
| Joblib | Model and encoder serialization |
| CSV | Storing prediction history |

## 5. Mock Dataset Generation

This project uses a mock dataset generated for educational and machine learning experimentation purposes.

The dataset was generated using a Python script named `generate_dataset.py`, with assistance from Claude.

### Dataset Generation Process

1. Used Claude to generate the initial Python dataset-generation script.
2. Saved the script as `generate_dataset.py` inside the `data/` directory.
3. Executed the script to generate the mock symptom dataset.
4. Saved the generated dataset as `symptoms_dataset.csv`.
5. Used the generated dataset for exploratory data analysis, preprocessing, model training, and evaluation.

### Run the Dataset Generation Script

From the project's root directory, execute:

```bash
python data/generate_dataset.py
```

This generates the mock dataset inside the `data/` directory.

**Note:** The dataset contains synthetic data and does not represent real patient records or clinically validated symptom-condition relationships.

## 6. Machine Learning Model

Several classification algorithms were experimented with during model development.

The models included:

- K-Nearest Neighbors (KNN)
- Categorical Naive Bayes
- Logistic Regression
- Support Vector Machine (SVM)
- Decision Tree
- Random Forest
- AdaBoost
- Gradient Boosting
- XGBoost

The models were evaluated using:

- Accuracy
- Macro Precision
- Macro Recall
- Macro F1-Score

**Final Model: Categorical Naive Bayes**

Categorical Naive Bayes was selected as the final model based on its cross-validation and test-set performance.

The trained model and Label Encoder are saved using Joblib and loaded by the Streamlit application.

## 7. Project Structure

```text
symptomps_task/
│
├── data/
│   ├── generate_dataset.py
│   ├── symptoms_dataset.csv
│   ├── train.csv
│   └── test.csv
│
├── model_building/
│   │
│   ├── model_training/
│   │   ├── utils/
│   │   │   └── evaluation.py
│   │   ├── baseline_architectures.ipynb
│   │   ├── cross_validation.ipynb
│   │   └── hyper_tuning.ipynb
│   │
│   ├── results/
│   │   ├── baseline_model_comparison.csv
│   │   ├── cv_model_comparison.csv
│   │   └── final_model_evaluation.csv
│   │
│   ├── best_model.pkl
│   ├── label_encoder.pkl
│   └── EDA_and_preprocessing.ipynb
│
├── pages/
│   └── 2_Results.py
│
├── saved_results/
│   └── prediction_history.csv
│
├── app.py
├── requirements.txt
├── README.md
└── .gitignore
```

## 8. Installation and Setup

### Prerequisites

- Python 3.11 or later
- pip

### Step 1: Clone the Repository

```bash
git clone https://github.com/siddiq222/HealthTrack-AI
```

### Step 2: Navigate to the Project Directory

```bash
cd symptomps_task
```

### Step 3: Create a Virtual Environment

```bash
python -m venv healthtrack_env
```

### Step 4: Activate the Environment

For Windows:

```bash
healthtrack_env\Scripts\activate
```

### Step 5: Install Dependencies

```bash
pip install -r requirements.txt
```

## 9. Running the Application

Run the following command from the main project directory:

```bash
streamlit run app.py
```

The application will open in your default web browser.

## 10. How to Use the Application

1. Open the HealthTrack AI application.
2. Select one or more symptoms using the checkboxes.
3. Click the **Predict Conditions** button.
4. View the top 3 potential health conditions.
5. Review the confidence scores displayed for each prediction.
6. Click **Save Results** to store the prediction history in a CSV file.

If no symptoms are selected, the application displays:

`Please enter at least one symptom`

If a prediction error occurs, the application displays:

`Unable to predict conditions at this time`

## 11. Limitations

- The application uses a mock dataset for educational purposes.
- The predictions are not clinically validated.
- Confidence scores represent model output probabilities, not medically verified probabilities.
- The model may not generalize to real-world patient data.
- The application should not be used for self-diagnosis or treatment decisions.

**Medical Disclaimer:** HealthTrack AI is an educational machine learning prototype, not a medical diagnostic tool. Always consult a qualified healthcare professional for medical advice.

## 12. AI Usage

AI tools were used as development assistants during this project.

### AI Tools Used

**1. Claude**
- Assisted in generating the initial `generate_dataset.py` script.
- The script was executed to generate the mock symptom dataset (`symptoms_dataset.csv`).

**2. ChatGPT**
- Assisted in understanding machine learning concepts and evaluation metrics.
- Helped debug Python and Streamlit code.
- Assisted with understanding exception handling and application development.
- Helped prepare project documentation.

### My Contribution

- Executed the dataset-generation script and obtained the mock dataset.
- Performed exploratory data analysis and data preprocessing.
- Experimented with multiple classification algorithms.
- Evaluated models using appropriate classification metrics.
- Performed cross-validation and hyperparameter tuning.
- Selected and trained the final machine learning model.
- Developed the Streamlit application.
- Integrated prediction results and CSV-based storage.
- Tested the application and verified its functionality.
- Reviewed and modified AI-assisted suggestions to understand the implementation.


---

**Developed as an AI/ML Fresher Build Round Project.**