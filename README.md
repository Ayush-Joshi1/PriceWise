# 🏡 PriceWise – California House Price Prediction

![Python](https://img.shields.io/badge/Python-3.x-blue)
![Machine Learning](https://img.shields.io/badge/Domain-Machine%20Learning-green)
![Scikit Learn](https://img.shields.io/badge/Library-Scikit--learn-orange)
![Status](https://img.shields.io/badge/Status-In%20Progress-yellow)

**PriceWise** is a machine learning project that predicts median house values using the California Housing dataset. It explores data analysis, regression algorithms, model evaluation, overfitting prevention, and feature importance to build a reliable house price prediction model.

## 🚀 Try the Notebook

[![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/drive/1xcKteoOWX2WQdC_Nw5c9frmGq7_xeSP_?usp=sharing)

Open the notebook in Google Colab to explore the complete workflow and execute the experiments.

## 📌 Project Overview

The project uses the California Housing dataset to understand how household income, location, occupancy, and other housing characteristics relate to median house values.

The workflow includes:

- Exploratory Data Analysis using Pandas and Matplotlib.
- Visualisation of house price distributions and feature relationships.
- Training and evaluation of regression models.
- Comparing models using Mean Absolute Error (MAE).
- Diagnosing overfitting using different Decision Tree depths.
- Comparing models using 5-fold cross-validation.
- Feature engineering and feature importance analysis.
- Saving and verifying the final trained model.

## 📊 Dataset

**California Housing Dataset**

- Source: Scikit-learn
- Samples: 20,640
- Original predictive features: 8
- Target: Median house value
- Target unit: $100,000

The dataset contains the following features:

| Feature | Description |
|---|---|
| MedInc | Median household income |
| HouseAge | Median house age |
| AveRooms | Average rooms per household |
| AveBedrms | Average bedrooms per household |
| Population | Block group population |
| AveOccup | Average household occupancy |
| Latitude | Geographic latitude |
| Longitude | Geographic longitude |

The target values are expressed in units of $100,000.

## 🛠️ Technologies Used

- Python
- NumPy
- Pandas
- Matplotlib
- Seaborn
- Scikit-learn
- Joblib
- Google Colab
- Git and GitHub

## 🤖 Machine Learning Models

Three regression algorithms were evaluated:

1. Linear Regression
2. Decision Tree Regressor
3. Random Forest Regressor

### Model Comparison

The following table shows the 5-fold cross-validation results obtained on the training dataset.

| Model | Mean CV MAE | Standard Deviation |
|---|---:|---:|
| Linear Regression | 0.5291 | 0.0053 |
| Decision Tree (Depth 10) | 0.4233 | 0.0084 |
| Random Forest | **0.3479** | 0.0066 |

Random Forest achieved the lowest cross-validation MAE among the three evaluated models.

### Overfitting Analysis

Decision Trees were trained with maximum depth values of 3, 5, 10, and 20.

The experiment demonstrated that deeper trees can achieve very low training error while their test error increases, indicating overfitting.

A maximum depth of 10 achieved the lowest test MAE among the four tested configurations.

## 🏆 Final Model Performance

The selected model is a **Random Forest Regressor** with 100 estimators and a maximum depth of 12.

| Evaluation Metric | Result |
|---|---:|
| Test MAE | **0.3459** |
| Test RMSE | 0.5232 |
| R² Score | **0.7911** |
| Test MAE in Dollars | $34,589.14 |

The model achieves an R² score of 0.7911, indicating that it explains approximately 79.11% of the variation in the test-set target values.

MAE represents the average absolute prediction error. In this experiment, the model's predictions are off by approximately $34,589 on average.

### Feature Importance

The Random Forest feature importance analysis identified median household income (`MedInc`) as the most influential feature, followed by average occupancy (`AveOccup`) and geographic location.

### Feature Engineering

An additional feature, `BedroomRoomRatio`, was created:

`AveBedrms / AveRooms`

The original model achieved a cross-validation MAE of 0.3479, while the engineered version achieved 0.3498.

Since the additional feature did not improve performance, the original eight features were retained for the final model.

## 📁 Repository Structure

```text
PriceWise/
│
├── PriceWise.ipynb
├── price_model.joblib
├── README.md
└── requirements.txt
```

## ⚙️ Installation and Usage

### 1. Clone the repository

```bash
git clone https://github.com/Ayush-Joshi1/PriceWise.git
cd PriceWise
```

### 2. Create a virtual environment (optional)

```bash
python -m venv venv
```

Activate it:

**Windows:**
```bash
venv\Scripts\activate
```

**Linux/macOS:**
```bash
source venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Open the notebook

```bash
jupyter notebook PriceWise.ipynb
```

Alternatively, open the notebook directly using the Google Colab link above.

### 5. Load the saved model

```python
import joblib

model = joblib.load("price_model.joblib")
```

The saved model can be used to generate predictions from new housing data containing the same eight input features in the original training order.

## ⚠️ Limitations

- The dataset represents California housing data derived from the 1990 U.S. Census.
- House values are capped at 5.0 ($500,000), which limits predictions for higher-priced properties.
- The model is trained on historical data and may not reflect current housing market conditions.
- Feature importance indicates model-specific predictive contribution, not causation.

## 👨‍💻 Author

**Ayush Joshi**

- GitHub: [Ayush-Joshi1](https://github.com/Ayush-Joshi1)
- LinkedIn: [Ayush Joshi](https://www.linkedin.com/in/ayush-joshi-921840375/)

---

Developed as part of the SkillMe Remote Machine Learning Internship.

⭐ If you find this project useful, consider giving the repository a star!
