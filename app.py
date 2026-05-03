from flask import Flask, request, jsonify
import joblib
import pandas as pd
import os
from llm_explainer import generate_explanation

app = Flask(__name__)

# Load the trained model. If it doesn't exist, prompt the user to train it.
MODEL_FILE = 'aqi_model.pkl'
try:
    model = joblib.load(MODEL_FILE)
except FileNotFoundError:
    model = None
    print(f"Warning: {MODEL_FILE} not found. Please run 'python model.py' to generate the model first.")

@app.route('/')
def home():
    return jsonify({
        "status": "online",
        "message": "AI-Based Air Quality Prediction System API (SDG 13)",
        "endpoints": {
            "/predict": "POST - Pass CO2, NO2, SO2 to get AQI prediction.",
            "/explain": "POST - Pass CO2, NO2, SO2 to get AQI prediction with LLM explanation."
        }
    })

@app.route('/predict', methods=['POST'])
def predict():
    if not model:
        return jsonify({"error": "Model not loaded on server."}), 500

    data = request.get_json()
    if not data:
        return jsonify({"error": "No JSON data provided."}), 400

    try:
        co2 = float(data.get('CO2', 0))
        no2 = float(data.get('NO2', 0))
        so2 = float(data.get('SO2', 0))
    except ValueError:
        return jsonify({"error": "Invalid input format. Values must be numeric."}), 400

    # Create a DataFrame for prediction to match the feature names
    input_df = pd.DataFrame([{'CO2': co2, 'NO2': no2, 'SO2': so2}])
    
    predicted_aqi = model.predict(input_df)[0]

    return jsonify({
        "input": {
            "CO2": co2,
            "NO2": no2,
            "SO2": so2
        },
        "predicted_AQI": round(predicted_aqi, 2)
    })

@app.route('/explain', methods=['POST'])
def explain():
    if not model:
        return jsonify({"error": "Model not loaded on server."}), 500

    data = request.get_json()
    if not data:
        return jsonify({"error": "No JSON data provided."}), 400

    try:
        co2 = float(data.get('CO2', 0))
        no2 = float(data.get('NO2', 0))
        so2 = float(data.get('SO2', 0))
    except ValueError:
        return jsonify({"error": "Invalid input format. Values must be numeric."}), 400

    # Predict
    input_df = pd.DataFrame([{'CO2': co2, 'NO2': no2, 'SO2': so2}])
    predicted_aqi = model.predict(input_df)[0]
    
    # Generate explanation
    explanation = generate_explanation(predicted_aqi, co2, no2, so2)

    return jsonify({
        "input": {
            "CO2": co2,
            "NO2": no2,
            "SO2": so2
        },
        "predicted_AQI": round(predicted_aqi, 2),
        "explanation": explanation
    })

if __name__ == '__main__':
    # Running the app on host 0.0.0.0 for Docker compatibility
    app.run(host='0.0.0.0', port=5000, debug=True)
