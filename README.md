# 🏠 PriceWise – California House Price Prediction

An end-to-end Machine Learning project that predicts median house values in California using housing and demographic features.

PriceWise combines exploratory data analysis, machine learning model development, model evaluation, and an interactive Streamlit application with What-If analysis and geographical visualisation.

## 🚀 Live Project & Notebook

Try PriceWise directly in your browser:

👉 **[Launch PriceWise – California House Price Prediction](https://pricewise-nzkpxxtkjdd9ndpnxwrty9.streamlit.app/)**

The application allows users to interactively enter housing features and receive machine learning-based house price estimates.

**GitHub Repository:** [PriceWise](https://github.com/Ayush-Joshi1/PriceWise)


**Google Colab Notebook:**

[![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/drive/1xcKteoOWX2WQdC_Nw5c9frmGq7_xeSP_?usp=sharing)

## 📌 Project Overview

PriceWise uses the California Housing dataset provided by Scikit-learn to estimate median house prices based on eight input features.

The project covers the complete machine learning workflow:

- Data loading, inspection and exploratory data analysis.
- Data preprocessing and feature analysis.
- Training and evaluation of regression models.
- Model serialization using Joblib.
- Integration of the trained Random Forest model into Streamlit.
- Interactive house-price predictions.
- What-If analysis to explore feature changes.
- Geographical visualisation of California housing records.
- Feature importance analysis and model interpretation.

## 📊 Dataset

**Dataset:** California Housing Dataset  
**Source:** Scikit-learn (`fetch_california_housing`)

| Property | Description |
|---|---|
| Total records | 20,640 |
| Input features | 8 |
| Target variable | MedHouseVal |
| Target unit | $100,000 |
| Dataset period | 1990 U.S. Census |

### Features Used

| Feature | Description |
|---|---|
| MedInc | Median income in the block group |
| HouseAge | Median house age |
| AveRooms | Average number of rooms |
| AveBedrms | Average number of bedrooms |
| Population | Block group population |
| AveOccup | Average household occupancy |
| Latitude | Geographic latitude |
| Longitude | Geographic longitude |

**Dataset limitation:** The target variable is capped at 5.0, representing approximately $500,000. This is an inherent limitation of the dataset.

## 🔍 Exploratory Data Analysis

The notebook explores the dataset through statistical analysis and visualisations.

Key observations:

1. Most house values are concentrated in the lower-to-middle price ranges.
2. Median income has a positive relationship with median house values.
3. House age shows a comparatively weaker relationship with house prices.
4. The dataset contains a visible upper price limit due to the target variable's $500,000 cap.

## 🤖 Machine Learning Workflow

The project follows these major steps:

1. Load the California Housing dataset.
2. Perform data inspection and exploratory analysis.
3. Analyse feature distributions and relationships.
4. Prepare the input features and target variable.
5. Train and evaluate regression models.
6. Compare model performance.
7. Save the trained Random Forest model using Joblib.
8. Integrate the saved model into the Streamlit application.
9. Generate predictions from user-provided inputs.

### Model Evaluation

The project evaluates Linear Regression, Decision Tree and Random Forest regression approaches.

Recorded Mean Absolute Error (MAE) results:

| Model | MAE (Dataset Units) | Approximate MAE in Dollars |
|---|---:|---:|
| Linear Regression | 0.5332 | $53,320 |
| Random Forest | 0.3459 | $34,589 |

The Random Forest model achieved a lower MAE than Linear Regression in the recorded evaluation.

The Decision Tree experiments and model comparisons are documented in the notebook.

### Model Integration

The final trained model is saved as:

`price_model.joblib`

Joblib is used to serialize the model and load it into the application without retraining whenever the app starts.

## 💻 Streamlit Web Application

PriceWise includes an interactive web application built using Streamlit.

### 1. Interactive House Price Prediction

- Enter values for all eight housing features.
- Generate estimated house prices using the saved Random Forest model.
- Display predictions in dollars.
- Validate inputs to prevent invalid combinations.
- Display clear errors when the trained model cannot be loaded.

### 2. House Price Distribution

- Visualise the distribution of California house prices through a histogram.
- Display the predicted price as a vertical reference line.

### 3. What-If Explorer

The What-If Explorer allows users to investigate how changing an individual housing feature affects the model's predicted price.

Features include:

- Select any of the eight input features using a dropdown.
- Generate 30 evenly spaced values across the selected feature's dataset range.
- Predict the house price for each scenario.
- Keep all other input features constant.
- Display the relationship using an interactive application section with a line chart.
- Mark the current input value using a vertical reference line.

This provides a practical way to understand how the trained model responds to individual feature changes.

### 4. California Housing Map

The application displays a geographical map using `st.map()`.

- Uses 2,000 sampled records from the California Housing dataset.
- Uses latitude and longitude coordinates.
- Visualises the geographical distribution of housing records across California.

**Note:** Map points represent housing records from the dataset, not exact individual property addresses.

### 5. What Drives House Prices?

The application includes a feature-importance section based on the trained Random Forest model.

Recorded feature-importance values:

| Feature | Importance |
|---|---:|
| MedInc | 0.5607 |
| AveOccup | 0.1390 |
| Latitude | 0.0838 |
| Longitude | 0.0835 |
| HouseAge | 0.0504 |
| AveRooms | 0.0373 |
| Population | 0.0229 |
| AveBedrms | 0.0224 |

Median income is the most influential feature in the trained model, with an importance score of approximately 0.5607.

The application presents these values through a horizontal bar chart and a numerical table.

Feature importance describes how the model uses features for prediction. It does not establish causation.

### 6. User Interface and Data Context

- Housing inputs are organised in the Streamlit sidebar.
- Sections are separated with clear headings.
- The application includes a note explaining that the dataset is derived from the 1990 U.S. Census.
- Predictions are explicitly identified as historical model estimates, not current market valuations.

## 🧪 Prediction Verification

The notebook and Streamlit application were tested using identical input values.

| Verification | Result |
|---|---:|
| Notebook prediction | $54,155.26 |
| Streamlit prediction | $54,155.26 |
| Difference | $0.00 |

This confirms that the application passes the same feature values to the saved model and reproduces the notebook prediction for the tested input.

### Testing and Validation

The application was tested using five different input combinations.

| Test Case | Predicted Median House Value |
|---|---:|
| Test 1 | $54,155.26 |
| Test 2 | $76,761.75 |
| Test 3 | $489,691.18 |
| Test 4 | $247,498.84 |
| Test 5 | $220,113.50 |

Additional validation included:

- Testing different combinations of housing and demographic features.
- Verifying that changing input values updates the predicted house price.
- Checking that average bedrooms cannot exceed average rooms.
- Testing model-loading error handling when the saved model file is missing.
- Maintaining the correct feature names and ordering.
- Verifying What-If predictions and chart updates.
- Checking the geographical map and feature-importance visualisation.

## 🛠️ Technology Stack

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| Pandas | Data manipulation and analysis |
| NumPy | Numerical operations |
| Matplotlib | Data visualisation |
| Seaborn | Exploratory visualisation |
| Scikit-learn | Dataset and machine learning |
| Joblib | Model serialization |
| Streamlit | Interactive web application |
| Jupyter Notebook | Model development and experimentation |
| Git & GitHub | Version control and project management |

## 📂 Project Structure

```text
PriceWise/
│
├── app.py                 # Streamlit web application
├── PriceWise.ipynb        # Machine learning notebook
├── price_model.joblib     # Saved trained ML model
├── requirements.txt       # Project dependencies
├── README.md              # Project documentation
│
└── screenshots/           # Application screenshots
```

The local virtual environment (`venv/`) is not required in the GitHub repository.

## ⚙️ Installation & Setup

### 1. Clone the Repository

```bash
git clone https://github.com/Ayush-Joshi1/PriceWise.git
```

### 2. Navigate to the Project Directory

```bash
cd PriceWise
```

### 3. Create a Virtual Environment

```bash
python -m venv venv
```

Activate the environment:

**Windows PowerShell:**

```powershell
.\venv\Scripts\Activate.ps1
```

### 4. Install Dependencies

```bash
pip install -r requirements.txt
```

### 5. Run the Streamlit Application

```bash
streamlit run app.py
```

The application will be available at:

```text
http://localhost:8501
```

**Important:** Keep `price_model.joblib` in the project root directory alongside `app.py`. The application requires this saved model to generate predictions.

## 📈 Model Output

The model predicts median house values in units of $100,000.

The application converts predictions into dollars for easier interpretation.

For example:

```text
Model Output: 0.5415526
Estimated Price: $54,155.26
```

The displayed prediction is a machine learning estimate and should not be interpreted as an actual property valuation.

## ⚠️ Limitations

- The dataset represents historical housing information derived from the 1990 U.S. Census.
- Predictions should not be interpreted as current real-estate market prices.
- The target variable is capped at approximately $500,000.
- Model predictions depend on the quality and limitations of the original dataset.
- Feature importance indicates predictive contribution, not causality.
- What-If analysis explores model behaviour while holding other input features constant; it does not represent a real-world causal experiment.
- The geographical map displays sampled housing records rather than exact property locations.

## 🔮 Future Improvements

Potential enhancements include:

- Hyperparameter tuning and further model optimisation.
- Experimenting with additional regression algorithms.
- Adding model comparison and evaluation dashboards.
- Improving the user interface with additional visualisations.
- Exploring advanced feature engineering techniques.
- Evaluating the model using newer and more representative housing data.

## 🎯 Conclusion

PriceWise demonstrates an end-to-end machine learning workflow, from exploring housing data and developing a predictive model to deploying an interactive web application.

By combining Python, Scikit-learn, Random Forest, Joblib and Streamlit, the project transforms a trained machine learning model into an accessible application.

Its What-If Explorer, geographical map and feature-importance analysis provide additional ways to explore model predictions and understand the relationships between housing features and estimated median values.

## Testing and Validation

The PriceWise Streamlit application was tested using five different input combinations to evaluate prediction behaviour and application functionality.

### Test Results

| Test Case | Predicted Median House Value |
|---|---:|
| Test 1 | $54,155.26 |
| Test 2 | $76,761.75 |
| Test 3 | $489,691.18 |
| Test 4 | $247,498.84 |
| Test 5 | $220,113.50 |

### Validation and Reliability

- Tested multiple combinations of housing and demographic features.
- Verified that changing input values updates the predicted house price.
- Implemented validation to prevent average bedrooms from exceeding average rooms.
- Added model-loading error handling to prevent application crashes when the trained model file is missing.
- Maintained the expected feature names and ordering when passing input data to the trained model.

### Observations

The application generated varying price estimates across the five test combinations. The predictions demonstrate how changes in housing characteristics and geographical information influence the model's output.

All predictions are machine learning estimates and should not be interpreted as actual property valuations.
---

**Developed by:** [Ayush Joshi](https://github.com/Ayush-Joshi1)

**Project:** PriceWise – California House Price Prediction
