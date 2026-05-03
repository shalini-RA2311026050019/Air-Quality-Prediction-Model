# Final Deployment Guide: Air Quality Prediction System

This guide provides beginner-friendly, step-by-step instructions specifically designed for Windows users to deploy your SEAI project to both GitHub and DockerHub.

> [!IMPORTANT]
> **Before you begin:**
> - Ensure you have [Git installed](https://git-scm.com/download/win) on your computer.
> - Ensure [Docker Desktop](https://www.docker.com/products/docker-desktop/) is installed and currently running.
> - Open **Command Prompt** or **PowerShell** and navigate to your project folder using:
>   `cd C:\Users\shali\Downloads\Air-Quality-Prediction-Model-main`

---

## 1. GitHub Deployment (Version Control)

This step will save your code in a public GitHub repository. First, log in to [GitHub](https://github.com/) and create a new empty repository (do not add a README, `.gitignore`, or license during creation).

Run the following commands one by one in your terminal:

```bash
# Step 1: Initialize a new Git repository in your folder
git init

# Step 2: Configure your GitHub details
git config user.name "shalini-RA2311026050019"
git config user.email "shalinithamotharakkannan@gmail.com"

# Step 3: Add all your project files to the staging area
git add .

# Step 4: Commit the files with a descriptive message
git commit -m "Initial commit: Complete SEAI Air Quality Prediction project"

# Step 5: Rename the default branch to 'main'
git branch -M main

# Step 6: Connect your local folder to your GitHub repository
# (Make sure you create an empty repository named 'Air-Quality-Prediction-System' on GitHub first)
git remote add origin https://github.com/shalini-RA2311026050019/Air-Quality-Prediction-System.git

# Step 7: Push your code to GitHub
git push -u origin main
```

> [!NOTE]
> If a window pops up asking you to sign in to GitHub, enter your credentials to authorize the push.

---

## 2. Docker Build and Run (Containerization)

Now, we will build the application into a Docker container so it can run anywhere.

```bash
# Step 1: Build the Docker image
# The '.' at the end is required. It tells Docker to look for the Dockerfile in the current folder.
docker build -t aqi-predictor .

# Step 2: Run the container on port 5000
docker run -p 5000:5000 aqi-predictor
```

### Verification & Common Errors

**Verify it is running:**
Open your web browser and go to `http://localhost:5000`. You should see a message saying "AI-Based Air Quality Prediction System API (SDG 13)".

> [!WARNING]
> **Common Errors & Fixes:**
> - **Error:** `error during connect...` or `daemon not running`.
>   **Fix:** Docker is not running. Open the "Docker Desktop" application on your computer and wait for it to fully start.
> - **Error:** `Bind for 0.0.0.0:5000 failed: port is already allocated`.
>   **Fix:** Another app is using port 5000. Change the run command to use port 5001 instead: `docker run -p 5001:5000 aqi-predictor` (then access it via `http://localhost:5001`).

---

## 3. DockerHub Deployment (Public Access)

This step publishes your built container image so anyone can download and run it. First, create an account on [DockerHub](https://hub.docker.com/).

```bash
# Step 1: Log in to DockerHub from your terminal
# It will prompt you for your DockerHub Username and Password.
docker login

# Step 2: Tag the image with your specific DockerHub username
# Replace <YOUR_DOCKERHUB_USERNAME> with your actual username
docker tag aqi-predictor <YOUR_DOCKERHUB_USERNAME>/aqi-predictor:latest

# Step 3: Push the image to the public DockerHub registry
docker push <YOUR_DOCKERHUB_USERNAME>/aqi-predictor:latest
```

---

## 4. Verification (Testing the API)

Once your Docker container is running (from Section 2), you can test the API. Since this is a `POST` request, you cannot test it simply by typing it into a browser.

**Method A: Using PowerShell (Windows native)**
Open a new PowerShell window and paste this exact command:
```powershell
Invoke-RestMethod -Uri "http://localhost:5000/explain" -Method Post -ContentType "application/json" -Body '{"CO2": 150.0, "NO2": 55.0, "SO2": 22.5}'
```

**Method B: Using Postman or cURL**
```bash
curl -X POST http://localhost:5000/explain \
-H "Content-Type: application/json" \
-d "{\"CO2\": 150.0, \"NO2\": 55.0, \"SO2\": 22.5}"
```

### Expected Output
You should receive a clean JSON response similar to this:
```json
{
  "input": {
    "CO2": 150.0,
    "NO2": 55.0,
    "SO2": 22.5
  },
  "predicted_AQI": 135.24,
  "explanation": "**Pollution Level Interpretation**: Unhealthy for Sensitive Groups (AQI: 135.24)\n\n**Possible Causes**: High levels of CO2 (150.00), NO2 (55.00), and SO2 (22.50) are typically caused by vehicle emissions, industrial activities, and burning of fossil fuels.\n\n**Health Advice**: Members of sensitive groups may experience health effects. The general public is less likely to be affected."
}
```
*(Note: If you configured your `GEMINI_API_KEY` inside the Docker container, the explanation will be more detailed.)*
