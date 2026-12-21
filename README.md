# 🏡 PriceWise – California House Price Prediction

[![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/drive/1xcKteoOWX2WQdC_Nw5c9frmGq7_xeSP_?usp=sharing)
![Python](https://img.shields.io/badge/Python-3.x-blue)
![Machine Learning](https://img.shields.io/badge/Domain-Machine%20Learning-green)
![Scikit--learn](https://img.shields.io/badge/Library-Scikit--learn-orange)
![Internship](https://img.shields.io/badge/Internship-SkillMe-purple)

## 📌 Project Overview

PriceWise is a machine learning project developed as part of the **SkillMe Remote Machine Learning Internship – Week 1**.

The project focuses on exploring the California Housing dataset, identifying relationships between housing features and median house prices, and developing a Linear Regression model to predict house values.

The model is evaluated against a simple average-price baseline to understand whether machine learning provides better predictions than a basic approach.

## 🚀 Open the Notebook

**[CLICK HERE TO OPEN PRICEWISE IN GOOGLE COLAB](https://colab.research.google.com/drive/1xcKteoOWX2WQdC_Nw5c9frmGq7_xeSP_?usp=sharing)**

You can view the notebook, explore the code, execute the cells and reproduce the analysis using Google Colab.

## 🎯 Project Objectives

- Explore and understand the California Housing dataset.
- Perform Exploratory Data Analysis (EDA).
- Visualize relationships between housing features and house prices.
- Understand and implement regression.
- Establish an average-price baseline model.
- Train a Linear Regression model.
- Evaluate model performance using MAE, RMSE and R².
- Compare the trained model against the baseline.

## 📊 Dataset Description

The project uses the **California Housing dataset** available through Scikit-learn.

| Attribute | Description |
|---|---|
| Total Records | 20,640 |
| Input Features | 8 |
| Target Variable | MedHouseVal |
| Target Unit | $100,000 |

### Features Used

| Feature | Description |
|---|---|
| MedInc | Median income |
| HouseAge | Median house age |
| AveRooms | Average number of rooms |
| AveBedrms | Average number of bedrooms |
| Population | District population |
| AveOccup | Average household occupancy |
| Latitude | Geographic latitude |
| Longitude | Geographic longitude |

**Dataset limitation:** House values are capped at 5.0 (approximately $500,000). This can affect predictions for higher-priced properties.

## 🛠️ Technologies Used

- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn
- Scikit-learn
- Google Colab

## 🔍 Project Workflow

### 1. Data Loading and Exploration
- Loaded the California Housing dataset using `fetch_california_housing(as_frame=True)`.
- Inspected the dataset using `head()`, `describe()` and `.DESCR`.
- Examined the dataset structure and statistical information.

### 2. Exploratory Data Analysis
Created visualizations to understand the distribution of house prices and relationships between features.

Visualizations include:
- Histogram of median house prices.
- Median income vs house prices.
- House age vs house prices.

### 3. EDA Observations

**Observation 1 – House Price Distribution**

Most house values are concentrated in the lower-to-middle price ranges, with a visible upper limit at 5.0 due to the dataset's price cap.

**Observation 2 – Median Income vs House Prices**

House prices generally increase with median income, indicating a positive relationship between household income and median house values.

**Observation 3 – House Age vs House Prices**

House age shows a relatively weak relationship with house prices, as house values vary considerably across different age groups.

### 4. Train-Test Split

The dataset was divided into:
- Training data: 80%
- Testing data: 20%

The split was performed using `random_state=42`.

### 5. Baseline Model

An average-price baseline was created using the mean house value from the training dataset.

The baseline predicts the same average value for every observation in the test dataset.

### 6. Linear Regression Model

A Linear Regression model was trained using the training dataset and evaluated using the held-out test dataset.

### 7. Model Evaluation

Model performance was measured using:
- Mean Absolute Error (MAE)
- Root Mean Squared Error (RMSE)
- R² Score

An actual vs predicted scatter plot was also created to visualize prediction accuracy.

## 📈 Model Results

The following results were obtained on the test dataset:

| Evaluation Metric | Result |
|---|---:|
| Baseline MAE | 0.9061 |
| Linear Regression MAE | 0.5332 |
| RMSE | 0.7456 |
| R² Score | 0.5758 |

### Performance Analysis

**Baseline MAE:** 0.9061 (approximately $90,607)

**Linear Regression MAE:** 0.5332 (approximately $53,320)

The Linear Regression model reduced the Mean Absolute Error by approximately **41.15%** compared with the baseline.

The model's MAE indicates that its predictions differ from actual house values by approximately $53,320 on average.

The R² score of 0.5758 indicates that the model explains approximately 57.58% of the variation in house values in the test dataset.

RMSE penalizes larger prediction errors more heavily than MAE.

## 📉 Visualizations

The notebook contains the following visualizations:

1. Distribution of California House Prices.
2. Median Income vs House Prices.
3. House Age vs House Prices.
4. Actual vs Predicted House Prices.

## ⚙️ How to Run the Project

### Using Google Colab

1. Open the notebook using the Colab badge at the top.
2. Select **Runtime → Run all**.
3. Execute all cells in sequence.
4. Review the visualizations and model evaluation results.

### Running Locally

Clone the repository:

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

Navigate to the project directory:

```bash
cd PriceWise-House-Price-Prediction
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Open the notebook using Jupyter Notebook or JupyterLab and execute the cells.

## 📁 Repository Structure

```text
PriceWise-House-Price-Prediction/
│
├── PriceWise_Week1.ipynb
├── README.md
└── requirements.txt
```

## 🏁 Conclusion

PriceWise demonstrates a complete beginner-level machine learning regression workflow, starting from dataset exploration and visualization to model training and evaluation.

The Linear Regression model successfully outperformed the average-price baseline, achieving a test MAE of 0.5332 compared with the baseline MAE of 0.9061.

This project provided practical experience in data exploration, regression modelling, performance evaluation and interpreting machine learning results.

---

**Developed as part of the SkillMe Remote Machine Learning Internship – Week 1.**

#MachineLearning #Python #DataScience #LinearRegression #SkillMe
