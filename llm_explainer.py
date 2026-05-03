import os
import google.generativeai as genai

def generate_explanation(aqi, co2, no2, so2):
    """
    Uses Generative AI to provide a human-readable explanation of the AQI,
    possible causes based on pollutants, and health advice.
    """
    # Check if the API key is available
    api_key = os.environ.get("GEMINI_API_KEY")
    if not api_key:
        print("Warning: GEMINI_API_KEY not found. Returning fallback explanation.")
        return get_fallback_explanation(aqi, co2, no2, so2)

    try:
        genai.configure(api_key=api_key)
        # Using the recommended model for text generation
        model = genai.GenerativeModel('gemini-1.5-flash')

        prompt = f"""
        You are an environmental AI assistant focused on Sustainable Development Goal 13: Climate Action.
        The current Air Quality Index (AQI) is predicted to be {aqi:.2f}.
        The pollutant levels are:
        - CO2: {co2:.2f} ppm
        - NO2: {no2:.2f} ppb
        - SO2: {so2:.2f} ppb

        Please provide a short, human-readable report including:
        1. Pollution level interpretation (e.g., Good, Moderate, Unhealthy, Hazardous) based on the AQI.
        2. Possible causes for these specific pollutant levels (e.g., traffic, industrial emissions).
        3. Health advice and preventive measures for the public.
        
        Keep the explanation concise and easy to understand.
        """
        
        response = model.generate_content(prompt)
        return response.text
    except Exception as e:
        print(f"Error calling Gemini API: {e}")
        return get_fallback_explanation(aqi, co2, no2, so2)

def get_fallback_explanation(aqi, co2, no2, so2):
    """
    A simple rule-based fallback if the LLM API fails or key is missing.
    """
    if aqi <= 50:
        level = "Good"
        advice = "Air quality is satisfactory, and air pollution poses little or no risk."
    elif aqi <= 100:
        level = "Moderate"
        advice = "Air quality is acceptable. However, there may be a risk for some people, particularly those who are unusually sensitive to air pollution."
    elif aqi <= 150:
        level = "Unhealthy for Sensitive Groups"
        advice = "Members of sensitive groups may experience health effects. The general public is less likely to be affected."
    else:
        level = "Unhealthy to Hazardous"
        advice = "Health alert: The risk of health effects is increased for everyone. Avoid prolonged outdoor exertion."
        
    explanation = (
        f"**Pollution Level Interpretation**: {level} (AQI: {aqi:.2f})\n\n"
        f"**Possible Causes**: High levels of CO2 ({co2:.2f}), NO2 ({no2:.2f}), and SO2 ({so2:.2f}) "
        f"are typically caused by vehicle emissions, industrial activities, and burning of fossil fuels.\n\n"
        f"**Health Advice**: {advice}"
    )
    return explanation
