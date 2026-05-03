import pandas as pd
import numpy as np
from sklearn.ensemble import RandomForestRegressor
from sklearn.model_selection import train_test_split
from sklearn.metrics import mean_squared_error
import joblib

def generate_mock_data(n_samples=1000):
    """
    Generate synthetic data for CO2, NO2, SO2, and calculate a mock AQI.
    This simulates an environmental dataset for SDG 13 analysis.
    """
    np.random.seed(42)
    
    # Generate random pollutant levels
    # CO2 typically 300-1000 ppm (scaled down here for simplicity to index scale)
    co2 = np.random.uniform(50, 200, n_samples)
    # NO2 typically 10-100 ppb
    no2 = np.random.uniform(10, 150, n_samples)
    # SO2 typically 5-80 ppb
    so2 = np.random.uniform(5, 100, n_samples)
    
    # Calculate a mock AQI: simple weighted linear combination with some noise
    # Higher pollutants = higher AQI (worse air quality)
    aqi = (co2 * 0.4) + (no2 * 0.8) + (so2 * 1.2) + np.random.normal(0, 5, n_samples)
    
    # Cap AQI to realistic ranges (e.g., 0 to 500)
    aqi = np.clip(aqi, 0, 500)
    
    df = pd.DataFrame({
        'CO2': co2,
        'NO2': no2,
        'SO2': so2,
        'AQI': aqi
    })
    
    return df

def train_model():
    print("Generating mock dataset...")
    df = generate_mock_data(2000)
    
    X = df[['CO2', 'NO2', 'SO2']]
    y = df['AQI']
    
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
    
    print("Training Random Forest Regressor...")
    model = RandomForestRegressor(n_estimators=100, random_state=42)
    model.fit(X_train, y_train)
    
    predictions = model.predict(X_test)
    mse = mean_squared_error(y_test, predictions)
    print(f"Model trained successfully. Mean Squared Error: {mse:.2f}")
    
    # Save the model
    model_filename = 'aqi_model.pkl'
    joblib.dump(model, model_filename)
    print(f"Model saved to {model_filename}")

if __name__ == "__main__":
    train_model()
