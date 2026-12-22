# 🏠 PriceWise – California House Price Prediction

An end-to-end Machine Learning project that predicts median house values in California using housing and demographic features. PriceWise combines data analysis, model development, and an interactive Streamlit application to make house price estimation accessible through a simple user interface.

## 🚀 Live Project & Notebook

Try PriceWise directly in your browser:

👉 **[Launch PriceWise – California House Price Prediction](https://pricewise-nzkpxxtkjdd9ndpnxwrty9.streamlit.app/)**

The application allows users to interactively enter housing features
and receive machine learning-based house price estimates.

**GitHub Repository:** [PriceWise](https://github.com/Ayush-Joshi1/PriceWise)

**Google Colab Notebook:**

[![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/drive/1xcKteoOWX2WQdC_Nw5c9frmGq7_xeSP_?usp=sharing)

## 📌 Project Overview

PriceWise uses the California Housing dataset provided by Scikit-learn to estimate median house prices based on eight input features.

The project covers the complete machine learning workflow, including:

- Data loading, inspection and exploratory data analysis.
- Data preprocessing and feature analysis.
- Machine learning model development and evaluation.
- Model serialization using Joblib.
- Integration of the trained model into a Streamlit application.
- Interactive predictions with input validation and visualisation.

The application allows users to enter house-related information and instantly receive an estimated median house value.

## 📊 Dataset

**Dataset:** California Housing Dataset  
**Source:** Scikit-learn (`fetch_california_housing`)

| Property | Description |
|---|---|
| Total records | 20,640 |
| Input features | 8 |
| Target variable | MedHouseVal |
| Target unit | $100,000 |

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

**Important:** The target variable is capped at 5.0, representing approximately $500,000. This is an inherent limitation of the dataset.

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
5. Develop and evaluate the machine learning model.
6. Save the trained model using Joblib.
7. Load the saved model into the Streamlit application.
8. Generate predictions from user-provided inputs.

### Model Integration

The trained model is saved as:

`price_model.joblib`

Joblib is used to serialize the trained model and load it into the application without retraining whenever the app starts.

## 💻 Streamlit Web Application

PriceWise includes an interactive web application built using Streamlit.

### Application Features

- **Interactive Inputs:** Enter values for all eight housing features.
- **Real-Time Predictions:** Generate estimated house prices using the saved ML model.
- **Input Validation:** Prevent invalid combinations, including average bedrooms exceeding average rooms.
- **Error Handling:** Display clear messages when the model file is missing or cannot be loaded.
- **Price Distribution:** Visualise the distribution of California house prices through a histogram.
- **Prediction Indicator:** Display the predicted price as a vertical line on the histogram.
- **Precise Inputs:** Support decimal values to reproduce notebook predictions accurately.

### Prediction Verification

The notebook and Streamlit application were tested using identical input values.

| Verification | Result |
|---|---:|
| Notebook prediction | $54,155.26 |
| Streamlit prediction | $54,155.26 |
| Difference | $0.00 |

This confirms that the application passes the same feature values to the saved model and reproduces the notebook prediction for the tested input.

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
└── venv/                  # Local virtual environment
```

**Note:** The virtual environment folder is local and should not be committed to GitHub.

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

The application converts the prediction into dollars for easier interpretation.

For example:

```text
Model Output: 0.5415526
Estimated Price: $54,155.26
```

The displayed prediction is a machine learning estimate and should not be interpreted as an actual property valuation.

## 🔮 Future Improvements

Potential enhancements include:

- Deploying the Streamlit application publicly.
- Improving model performance through hyperparameter tuning.
- Experimenting with additional regression algorithms.
- Adding model comparison and evaluation dashboards.
- Improving the user interface with additional visualisations.
- Exploring more advanced feature engineering techniques.

## 🎯 Conclusion

PriceWise demonstrates an end-to-end machine learning workflow, from exploring housing data and developing a predictive model to integrating the saved model into an interactive web application.

By combining Python, Scikit-learn, Joblib and Streamlit, the project transforms a machine learning model into an accessible application that generates house price estimates from user-provided inputs.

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
