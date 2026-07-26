# ☀️ Solar Setup Estimator AI

## a. Overview and Problem Statement
**App Name:** Solar Setup Estimator AI
**What it does:** This web application allows homeowners to input their standard household appliances and instantly receive a calculated, AI-generated estimate of the required solar panel capacity and inverter size needed to power them.
**The real problem it solves (and for whom):** Transitioning a home to solar power requires calculating exact daily energy loads to size the inverter and panels correctly, which can be a highly confusing mathematical hurdle for the average person. I built this tool to solve a real problem I personally faced when calculating the requirements to install a solar panel setup on my own home rooftop. It automates the load analysis for anyone looking to make the switch to renewable energy.

## b. Live Deployment
🔗 **Live URL:** [https://solar-estimator-ai-dnptzkksoynojg6dnldpb2.streamlit.app](https://solar-estimator-ai-dnptzkksoynojg6dnldpb2.streamlit.app)

## c. Features List
*   **Appliance Selection Interface:** Users can customize their load by inputting the number of ceiling fans, LED lights, and toggling heavy appliances like TVs and Refrigerators.
*   **Dynamic Load Calculation:** Automatically processes the inputs to determine the total daily wattage requirement (in kWh).
*   **AI-Powered Setup Recommendation:** Generates a professional, easy-to-read breakdown of the exact solar panel wattage and inverter capacity (in kVA) needed to support the user's specific load.

## d. The AI Feature
**What it does:** The core AI acts as a virtual solar energy consultant. It takes the structured input data from the user interface, performs the necessary energy consumption math, and outputs a formatted, practical installation recommendation.
**System Prompt / Instructions behind it:**
> "You are a solar energy expert. A user wants to power the following appliances: [User Inputs dynamically inserted here]. Estimate the total daily wattage required. Then, recommend a basic solar panel setup (number and wattage of panels) and inverter size (in kVA) for a standard home. Keep the answer clear, easy to understand, and formatted with bullet points."

## e. Tools, Services, and AI Models Used
*   **Language:** Python
*   **Frontend Framework & Hosting:** Streamlit / Streamlit Community Cloud
*   **AI Provider & SDK:** Google Generative AI (`google-generativeai` package)
*   **AI Model:** Gemini (`models/gemini-robotics-er-1.6-preview`)
*   **Environment Management:** `python-dotenv`

## f. Screenshots of the App in Action
*(Note to Grader: Please see the repository files for full resolution images)*
1. **The User Interface & Inputs:**
   *(Upload a screenshot of the main screen with numbers entered)*
2. **AI Processing:**
   *(Upload a screenshot of the 'Calculating requirements...' spinner)*
3. **The Final Output:**
   *(Upload a screenshot of the generated load analysis and recommendation)*

## g. How to Run the Project Locally
To run this project on your own machine:
1. Clone the repository: `git clone https://github.com/samsuplax22-bit/solar-estimator-ai.git`
2. Navigate to the project directory: `cd solar-estimator-ai`
3. Install dependencies: `pip install -r requirements.txt`
4. Set up environment variables: Create a `.env` file in the root directory and add your Google AI API key: `GEMINI_API_KEY="your_api_key_here"`. (Ensure this file is in your `.gitignore`).
5. Start the application: `python -m streamlit run app.py`
6. Open your browser and navigate to `http://localhost:8501`.
