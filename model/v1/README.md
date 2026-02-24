# Default of Credit Card Clients Prediction

![Python](https://img.shields.io/badge/Python-3.x-blue)
![Machine Learning](https://img.shields.io/badge/Machine-Learning-brightgreen)
![Deep Learning](https://img.shields.io/badge/Deep-Learning-red)

This project analyzes credit card clients' data to predict whether a client will default on their payment next month. The dataset contains demographic, financial, and repayment history information.

## 📊 Project Overview

The goal is to build predictive models that identify clients who are likely to default on their credit card payment. This can help banks take proactive measures to manage risk.

## 🗂️ Project Structure

```
Machine Learning/
├── ML.ipynb                    # Main Jupyter notebook with EDA and modeling
├── README.md                   # This file
├── ANN.keras                   # Trained Artificial Neural Network model
├── Logistic_Model.pkl         # Trained Logistic Regression model
├── Random_Forest_Model.pkl    # Trained Random Forest model
├── scaler.pkl                 # StandardScaler for data preprocessing
└── default of credit card clients.xls  # Dataset
```

## 📈 Models Used

| Model | Type | Description |
|-------|------|-------------|
| Logistic Regression | Classical ML | Binary classification baseline with class_weight='balanced' |
| Random Forest | Ensemble | 100 estimators with GridSearchCV optimization |
| ANN (Artificial Neural Network) | Deep Learning | 3-layer neural network with BatchNormalization, LeakyReLU, and Dropout |

## 🛠️ Installation

```
bash
# Clone the repository
git clone https://github.com/username/project-name.git

# Navigate to project folder
cd "Machine Learning"

# Install required dependencies
pip install pandas numpy seaborn matplotlib scikit-learn tensorflow joblib xlrd imbalanced-learn
```

## 📋 Dependencies

- **pandas** - Data manipulation and analysis
- **numpy** - Numerical computing
- **seaborn** - Statistical data visualization
- **matplotlib** - Plotting library
- **scikit-learn** - Machine learning tools
- **tensorflow** - Deep learning framework
- **joblib** - Model serialization
- **xlrd** - Reading Excel files
- **imbalanced-learn** - SMOTE for handling class imbalance

## 💻 Usage

### Running the Notebook

1. Open Jupyter Notebook:
   
```
bash
   jupyter notebook ML.ipynb
   
```

2. Run cells sequentially to:
   - Load and explore the data
   - Perform EDA with visualizations
   - Preprocess features
   - Train and evaluate models

### Loading Saved Models

```
python
import joblib
import tensorflow as tf
from tensorflow.keras.models import load_model

# Load Logistic Regression model
lr_model = joblib.load('Logistic_Model.pkl')

# Load Random Forest model
rf_model = joblib.load('Random_Forest_Model.pkl')

# Load ANN model
ann_model = load_model('ANN.keras')

# Load scaler
scaler = joblib.load('scaler.pkl')
```

### Making Predictions

```
python
import numpy as np
import pandas as pd

# Load and preprocess new data
new_data = pd.read_excel('default of credit card clients.xls', engine='xlrd')
new_data_scaled = scaler.transform(new_data.drop('default payment next month', axis=1))

# Predict with any model
prediction = lr_model.predict(new_data_scaled)
```

## 📊 Dataset Description

The dataset is sourced from the **UCI Machine Learning Repository: Default of Credit Card Clients**.

### Features

| Feature | Description |
|---------|-------------|
| LIMIT_BAL | Credit limit of the client |
| SEX | Gender (1=male, 2=female) |
| EDUCATION | Education level (1=graduate school, 2=university, 3=high school, 4=others) |
| MARRIAGE | Marital status (1=married, 2=single, 3=others) |
| AGE | Age of the client |
| PAY_0 to PAY_6 | Repayment status (April to September) |
| BILL_AMT1 to BILL_AMT6 | Bill statement amounts |
| PAY_AMT1 to PAY_AMT6 | Payment amounts |

### Target Variable

- `default payment next month`: 1 = default, 0 = no default

### Key Dataset Insights

- **Class Imbalance**: Dataset has ~22% default rate
- **Data Preprocessing**: Applied one-hot encoding for categorical variables (SEX, EDUCATION, MARRIAGE)
- **Feature Scaling**: Used StandardScaler for model training
- **Class Balancing**: Applied SMOTE (Synthetic Minority Over-sampling Technique) to handle class imbalance

## 📈 Model Performance

| Model | Accuracy | ROC-AUC | Notes |
|-------|----------|---------|-------|
| Logistic Regression | ~82% | - | Good baseline with balanced class weights |
| Random Forest | ~84% | ~0.78 | Best performance, highest recall for defaults |
| ANN (Deep Learning) | ~83% | ~0.78 | 3-layer network with BatchNormalization and Dropout |

### Key Findings

1. **Class Imbalance**: Dataset has ~22% default rate, which can bias models toward non-default predictions.  

2. **Best Features**: Recent payment status (`PAY_0`) and outstanding bill amounts (`BILL_AMT1`, `BILL_AMT2`) show the strongest correlation with default.  

3. **Model Performance**:  
   - **Logistic Regression**: ~82% accuracy  
   - **Random Forest**: ~84% accuracy, better recall for defaults  
   - **ANN**: ~83% accuracy, strong ROC-AUC (~0.78), balanced precision-recall  

4. **Random Forest Advantage**: Superior at identifying default cases due to higher recall for class 1.  

5. **ANN Advantage**: Captures non-linear patterns in payment history and bill trends.

### Hyperparameter Tuning

- **Random Forest**: GridSearchCV with 5-fold cross-validation
  - Parameters tuned: n_estimators, max_depth, min_samples_split, min_samples_leaf, max_features, class_weight

## 🔧 Workflow

1. **Data Loading**: Load Excel data and inspect structure
2. **EDA**: Visualize missing values, correlations, and distributions
3. **Correlation Analysis**: Analyze bill amounts and payment status correlations
4. **Preprocessing**: Handle categorical variables, apply SMOTE, and scale features
5. **Model Training**: Train Logistic Regression, Random Forest, and ANN
6. **Hyperparameter Tuning**: GridSearchCV for Random Forest optimization
7. **Evaluation**: Compare model performance using various metrics
8. **Export**: Save models for future predictions

## 📝 License

This project is for educational purposes.

## 👤 Author

Vishal Kirti Sharma - [GitHub](https://github.com/vishalkirtisharma)

---

*Built with ❤️ using Python, TensorFlow, and Scikit-Learn*
