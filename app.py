import streamlit as st
import google.generativeai as genai
import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Configure the AI API
genai.configure(api_key=os.environ.get("GEMINI_API_KEY"))

# --- Frontend UI ---
st.title("☀️ Solar Setup Estimator AI")
st.write("Select the appliances you want to power to get a recommended rooftop solar setup.")

# Input fields
fans = st.number_input("Number of Ceiling Fans", min_value=0, value=2)
lights = st.number_input("Number of LED Lights", min_value=0, value=4)
tv = st.checkbox("1 LED TV")
fridge = st.checkbox("1 Refrigerator")

if st.button("Generate Solar Estimate"):
    with st.spinner("Calculating requirements..."):
        try:
            # Hardcoded to the model you verified works on your account
            model = genai.GenerativeModel('models/gemini-robotics-er-1.6-preview')
            
            # Build the prompt
            prompt = f"""
            You are a solar energy expert. A user wants to power the following appliances:
            - {fans} ceiling fans
            - {lights} LED lights
            - TV: {'Yes' if tv else 'No'}
            - Refrigerator: {'Yes' if fridge else 'No'}
            
            Estimate the total daily wattage required. Then, recommend a basic solar panel setup 
            (number and wattage of panels) and inverter size (in kVA) for a standard home. 
            Keep the answer clear, easy to understand, and formatted with bullet points.
            """
            
            # Call the API and display the result
            response = model.generate_content(prompt)
            st.subheader("Your Recommended Setup:")
            st.write(response.text)
            
        except Exception as e:
            st.error(f"Error calculating setup: {e}")