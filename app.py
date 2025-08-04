import streamlit as st
from sklearn.linear_model import LinearRegression
import numpy as np

# Sample dataset
# Heights (in cm) and Weights (in kg)
X = np.array([[140], [150], [160], [170], [180], [190]])
y = np.array([35, 45, 55, 65, 75, 85])

# Train model
model = LinearRegression()
model.fit(X, y)

# Streamlit UI
st.title("Weight Predictor from Height")
st.write("Enter your height in centimeters:")

height_input = st.number_input("Height (cm)", min_value=100, max_value=250, value=170)

if st.button("Predict Weight"):
    prediction = model.predict([[height_input]])
    st.success(f"Predicted Weight: {prediction[0]:.2f} kg")
