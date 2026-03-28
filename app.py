import streamlit as st
import pickle
import pandas as pd

# Load the trained model
with open("final_model.pkl", "rb") as f:
    model = pickle.load(f)

# Title of the app
st.title("50 Startups Profit Prediction")

# Description
st.write("""
This app predicts the profit of a startup based on R&D Spend, Administration, and Marketing Spend.
""")

# Input fields
rd_spend = st.number_input("R&D Spend", min_value=0.0, value=100000.0, step=1000.0)
administration = st.number_input("Administration", min_value=0.0, value=120000.0, step=1000.0)
marketing_spend = st.number_input("Marketing Spend", min_value=0.0, value=300000.0, step=1000.0)

# Predict button
if st.button("Predict Profit"):
    # Prepare the input data as DataFrame
    input_data = pd.DataFrame({
        'ReDSpend': [rd_spend],
        'Administration': [administration],
        'MarketingSpend': [marketing_spend]
    })
    
    # Make prediction
    prediction = model.predict(input_data)[0]
    
    # Display the result
    st.success(f"Predicted Profit: ${prediction:,.2f}")