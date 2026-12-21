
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
# 5. HOUSE INPUT SECTION
# --------------------------------------------------

st.divider()
st.header("🏡 Enter House Details")

st.write(
    "Enter the following values to estimate "
    "the median house price."
)

col1, col2 = st.columns(2)

with col1:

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


with col2:

    population = st.number_input(
        "Population",
        min_value=int(feature_data["Population"].min()),
        max_value=int(feature_data["Population"].max()),
        value=int(feature_data["Population"].median()),
        step=1
    )

    ave_occup = st.number_input(
        "Average Occupancy",
        min_value=float(feature_data["AveOccup"].min()),
        max_value=float(feature_data["AveOccup"].max()),
        value=float(feature_data["AveOccup"].median()),
        step=0.000001,
        format="%.6f"
    )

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
