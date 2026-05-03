# AI-Based Air Quality Prediction and Explanation System

An end-to-end Software Engineering in AI (SEAI) project aligning with **Sustainable Development Goal 13: Climate Action**. This system predicts the Air Quality Index (AQI) based on atmospheric pollutant data (CO2, NO2, SO2) using a Machine Learning model and uses Generative AI to provide human-readable, actionable explanations of the pollution levels, causes, and health advice.

## Project Structure

- `model.py`: Script to generate mock data and train a Random Forest Regressor for AQI prediction.
- `llm_explainer.py`: Integration with Gemini GenAI to provide context-aware explanations of the predicted AQI.
- `app.py`: Flask REST API serving the `/predict` and `/explain` endpoints.
- `Dockerfile`: Containerization instructions to build and run the application.
- `run.sh`: Helper bash script to easily build and start the Docker container.
- `requirements.txt`: Python package dependencies.
- `Research_Paper.md`: Academic manuscript documenting the methodology and impact.

## Quick Start (Local Development)

### 1. Set up Virtual Environment
```bash
python -m venv venv
# Windows
venv\Scripts\activate
# macOS/Linux
source venv/bin/activate
```

### 2. Install Dependencies
```bash
pip install -r requirements.txt
```

### 3. Train the Model
The repository requires a trained model to serve predictions. Generate it by running:
```bash
python model.py
```
This will create `aqi_model.pkl`.

### 4. Run the API
To fully utilize the `/explain` endpoint, you need a Gemini API key.
```bash
# Windows
set GEMINI_API_KEY="your_actual_api_key_here"
# macOS/Linux
export GEMINI_API_KEY="your_actual_api_key_here"

python app.py
```
The API will start on `http://127.0.0.1:5000`.

## Docker Containerization

To run the application using Docker, ensure Docker Desktop is running, then execute:

```bash
# Make the script executable (macOS/Linux)
chmod +x run.sh

# Run the script
./run.sh
```

Alternatively, run the Docker commands manually:
```bash
docker build -t aqi-predictor .
docker run -p 5000:5000 -e GEMINI_API_KEY="your_api_key_here" aqi-predictor
```

## API Endpoints

### 1. `/predict` (POST)
Predicts the AQI based on pollutants.
**Request body:**
```json
{
  "CO2": 120.5,
  "NO2": 45.2,
  "SO2": 20.1
}
```

### 2. `/explain` (POST)
Returns the predicted AQI alongside a human-readable Generative AI explanation.
**Request body:**
```json
{
  "CO2": 120.5,
  "NO2": 45.2,
  "SO2": 20.1
}
```

## Deployment and Version Control

### Pushing to GitHub
```bash
git init
git add .
git commit -m "Initial commit: Complete AI-based AQI prediction system"
git branch -M main
git remote add origin <your_github_repo_link>
git push -u origin main
```

### Pushing to DockerHub
```bash
docker login
docker build -t <your_dockerhub_username>/aqi-predictor:v1 .
docker push <your_dockerhub_username>/aqi-predictor:v1
```

## License
MIT
