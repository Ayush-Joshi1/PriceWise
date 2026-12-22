import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import streamlit as st
import joblib
import os

from sklearn.datasets import fetch_california_housing


# --------------------------------------------------
# 1. PAGE CONFIGURATION
# --------------------------------------------------

st.set_page_config(
    page_title="PriceWise - House Price Prediction",
    page_icon="🏠",
    layout="wide"
)

st.title("🏠 PriceWise")
st.subheader("California House Price Prediction")

st.write(
    "An interactive machine learning application "
    "to estimate California house prices."
)
st.info(
    "📌 Dataset Note: This application uses the California "
    "Housing dataset derived from the 1990 U.S. Census. "
    "Predictions represent historical median house values "
    "and should not be interpreted as current market prices."
)


# --------------------------------------------------
# 2. LOAD TRAINED MODEL
# --------------------------------------------------

@st.cache_resource
def load_model():
    model_path = "price_model.joblib"

    if not os.path.exists(model_path):
        return None

    return joblib.load(model_path)


try:
    model = load_model()

    if model is None:
        st.error(
            "Model file not found. "
            "Please add price_model.joblib to the project folder."
        )
        st.stop()

    st.success("Machine Learning model loaded successfully!")

except Exception as e:
    st.error(f"Unable to load model: {e}")
    st.stop()


# --------------------------------------------------
# 3. LOAD DATASET
# --------------------------------------------------

@st.cache_data
def load_housing_data():
    housing = fetch_california_housing(as_frame=True)
    return housing.frame


housing_df = load_housing_data()


# --------------------------------------------------
# 4. FEATURE CONFIGURATION
# --------------------------------------------------

feature_names = [
    "MedInc",
    "HouseAge",
    "AveRooms",
    "AveBedrms",
    "Population",
    "AveOccup",
    "Latitude",
    "Longitude"
]

feature_data = housing_df[feature_names]



# --------------------------------------------------
# 5. HOUSE INPUT SIDEBAR
# --------------------------------------------------

with st.sidebar:

    st.header("🏡 House Details")

    st.write(
        "Enter the property characteristics "
        "to estimate its median house value."
    )

    st.subheader("Income and Age")

    med_inc = st.number_input(
        "Median Income (in $10,000s)",
        min_value=float(feature_data["MedInc"].min()),
        max_value=float(feature_data["MedInc"].max()),
        value=float(feature_data["MedInc"].median()),
        step=0.0001,
        format="%.4f"
    )

    house_age = st.number_input(
        "House Age (years)",
        min_value=float(feature_data["HouseAge"].min()),
        max_value=float(feature_data["HouseAge"].max()),
        value=float(feature_data["HouseAge"].median()),
        step=1.0,
        format="%.0f"
    )

    st.subheader("Rooms and Occupancy")

    ave_rooms = st.number_input(
        "Average Rooms",
        min_value=float(feature_data["AveRooms"].min()),
        max_value=float(feature_data["AveRooms"].max()),
        value=float(feature_data["AveRooms"].median()),
        step=0.000001,
        format="%.6f"
    )

    ave_bedrms = st.number_input(
        "Average Bedrooms",
        min_value=float(feature_data["AveBedrms"].min()),
        max_value=float(feature_data["AveBedrms"].max()),
        value=float(feature_data["AveBedrms"].median()),
        step=0.000001,
        format="%.6f"
    )

    ave_occup = st.number_input(
        "Average Occupancy",
        min_value=float(feature_data["AveOccup"].min()),
        max_value=float(feature_data["AveOccup"].max()),
        value=float(feature_data["AveOccup"].median()),
        step=0.000001,
        format="%.6f"
    )

    population = st.number_input(
        "Population",
        min_value=int(feature_data["Population"].min()),
        max_value=int(feature_data["Population"].max()),
        value=int(feature_data["Population"].median()),
        step=1
    )

    st.subheader("Location")

    latitude = st.number_input(
        "Latitude",
        min_value=float(feature_data["Latitude"].min()),
        max_value=float(feature_data["Latitude"].max()),
        value=float(feature_data["Latitude"].median()),
        step=0.000001,
        format="%.6f"
    )

    longitude = st.number_input(
        "Longitude",
        min_value=float(feature_data["Longitude"].min()),
        max_value=float(feature_data["Longitude"].max()),
        value=float(feature_data["Longitude"].median()),
        step=0.000001,
        format="%.6f"
    )



# --------------------------------------------------
# 6. INPUT VALIDATION
# --------------------------------------------------

st.divider()
st.header("💰 House Price Prediction")

prediction = None

if ave_bedrms > ave_rooms:

    st.warning(
        "Average bedrooms cannot exceed average rooms. "
        "Please adjust your inputs."
    )

elif ave_rooms <= 0 or ave_bedrms <= 0 or ave_occup <= 0:

    st.warning(
        "Rooms, bedrooms and occupancy must be greater than zero."
    )

else:

    # Create input DataFrame in exact model feature order
    input_data = pd.DataFrame([{
        "MedInc": med_inc,
        "HouseAge": house_age,
        "AveRooms": ave_rooms,
        "AveBedrms": ave_bedrms,
        "Population": population,
        "AveOccup": ave_occup,
        "Latitude": latitude,
        "Longitude": longitude
    }], columns=feature_names)

    # Generate prediction
    prediction = model.predict(input_data)[0]

    # Convert prediction into dollars
    predicted_price = prediction * 100000

    st.metric(
        label="Estimated Median House Value",
        value=f"${predicted_price:,.2f}"
    )

    st.caption(
        "This is a machine learning estimate, "
        "not an actual property valuation."
    )


# --------------------------------------------------
# 7. HOUSE PRICE DISTRIBUTION
# --------------------------------------------------

st.divider()
st.subheader("California House Price Distribution")

fig, ax = plt.subplots(figsize=(10, 5))

house_prices = housing_df["MedHouseVal"] * 100000

ax.hist(
    house_prices,
    bins=40,
    edgecolor="black",
    alpha=0.7
)

# Display prediction line only when prediction is valid
if prediction is not None:

    ax.axvline(
        prediction * 100000,
        linestyle="--",
        linewidth=2,
        label="Your Predicted Price"
    )

    ax.legend()

ax.set_xlabel("House Price ($)")
ax.set_ylabel("Number of Houses")
ax.set_title("Distribution of California House Prices")

st.pyplot(fig)
plt.close(fig)



# --------------------------------------------------
# 8. WHAT-IF EXPLORER
# --------------------------------------------------

st.divider()
st.header("🔍 What-If Explorer")

st.write(
    "Explore how changing one house feature affects "
    "the predicted house price while keeping all other "
    "input values constant."
)

if prediction is not None:

    # Select the feature to investigate
    selected_feature = st.selectbox(
        "Choose a feature to vary:",
        options=feature_names,
        index=0,
        format_func=lambda x: {
            "MedInc": "Median Income",
            "HouseAge": "House Age",
            "AveRooms": "Average Rooms",
            "AveBedrms": "Average Bedrooms",
            "Population": "Population",
            "AveOccup": "Average Occupancy",
            "Latitude": "Latitude",
            "Longitude": "Longitude"
        }[x]
    )

    # Store current input values
    current_inputs = input_data.iloc[0].to_dict()

    # Generate 30 values across the selected feature's range
    feature_values = np.linspace(
        feature_data[selected_feature].min(),
        feature_data[selected_feature].max(),
        30
    )

    # Keep other features unchanged
    scenario_data = pd.DataFrame(
        [current_inputs.copy() for _ in range(30)]
    )

    scenario_data[selected_feature] = feature_values

    # Maintain the exact model feature order
    scenario_data = scenario_data[feature_names]

    # Predict prices for all 30 scenarios
    scenario_predictions = model.predict(scenario_data) * 100000

    # Create What-If chart
    what_if_fig, what_if_ax = plt.subplots(figsize=(10, 5))

    what_if_ax.plot(
        feature_values,
        scenario_predictions,
        marker="o",
        linewidth=2,
        label="Predicted House Price"
    )

    # Mark the current feature value
    current_value = current_inputs[selected_feature]

    what_if_ax.axvline(
        current_value,
        color="red",
        linestyle="--",
        linewidth=2,
        label=f"Current Value: {current_value:.3f}"
    )

    what_if_ax.set_xlabel(selected_feature)
    what_if_ax.set_ylabel("Predicted House Price ($)")
    what_if_ax.set_title(
        f"What-If Analysis: {selected_feature} vs House Price"
    )

    what_if_ax.grid(True, alpha=0.3)
    what_if_ax.legend()

    what_if_fig.tight_layout()

    st.pyplot(what_if_fig)
    plt.close(what_if_fig)

    st.caption(
        "The chart varies one feature across 30 values "
        "within the dataset range. All other inputs remain fixed."
    )

else:

    st.info(
        "Please enter valid house details to use the What-If Explorer."
    )


# --------------------------------------------------
# 9. CALIFORNIA HOUSING MAP
# --------------------------------------------------

st.divider()
st.header("🗺️ California Housing Map")

st.write(
    "Explore the geographical distribution of "
    "2,000 sampled housing records across California."
)

# Select 2,000 houses for visualization
map_data = housing_df[["Latitude", "Longitude"]].sample(
    n=2000,
    random_state=42
)

# Streamlit map
st.map(
    map_data,
    latitude="Latitude",
    longitude="Longitude",
    zoom=5
)

st.caption(
    "Map points represent housing records from the California "
    "Housing dataset, not exact individual property addresses."
)



# --------------------------------------------------
# 10. WHAT DRIVES PRICE?
# --------------------------------------------------

st.divider()
st.header("📊 What Drives House Prices?")

st.write(
    "The Random Forest model evaluates multiple housing "
    "features to estimate median house values. The chart "
    "below shows how important each feature was to the model."
)

# Extract feature importance from the trained model
importance_df = pd.DataFrame({
    "Feature": feature_names,
    "Importance": model.feature_importances_
})

importance_df = importance_df.sort_values(
    by="Importance",
    ascending=True
)

# Feature importance chart
importance_fig, importance_ax = plt.subplots(figsize=(10, 5))

importance_ax.barh(
    importance_df["Feature"],
    importance_df["Importance"]
)

importance_ax.set_xlabel("Feature Importance")
importance_ax.set_ylabel("Housing Features")
importance_ax.set_title("Random Forest Feature Importance")
importance_ax.grid(axis="x", alpha=0.3)

importance_fig.tight_layout()

st.pyplot(importance_fig)
plt.close(importance_fig)

# Display importance values
st.subheader("Feature Importance Values")

display_importance = importance_df.sort_values(
    by="Importance",
    ascending=False
).copy()

display_importance["Importance"] = (
    display_importance["Importance"].round(4)
)

st.dataframe(
    display_importance,
    use_container_width=True,
    hide_index=True
)

# Plain-language explanation
st.subheader("Understanding the Results")

top_feature = display_importance.iloc[0]["Feature"]
top_importance = display_importance.iloc[0]["Importance"]

st.write(
    f"**{top_feature}** is the most influential feature "
    f"in this trained Random Forest model, with an importance "
    f"score of {top_importance:.4f}."
)

st.write(
    "The What-If Explorer complements this chart by showing "
    "how the model's prediction changes when one feature "
    "is varied while the remaining inputs stay constant."
)

st.info(
    "Feature importance describes how the model uses features "
    "for prediction. It does not establish causation or guarantee "
    "that changing a feature will change an actual property's value."
)
