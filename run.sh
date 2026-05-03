#!/bin/bash

echo "Building Docker image..."
docker build -t aqi-predictor:latest .

echo "Running Docker container on port 5000..."
docker run -p 5000:5000 aqi-predictor:latest
