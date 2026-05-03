FROM python:3.9-slim

# Set the working directory
WORKDIR /app

# Copy the requirements file into the container
COPY requirements.txt .

# Install the dependencies
RUN pip install --no-cache-dir -r requirements.txt

# Copy the rest of the application code
COPY . .

# Expose the port the app runs on
EXPOSE 5000

# Train the model if it hasn't been trained (optional but good for a fresh container)
RUN python model.py

# Command to run the Flask app
CMD ["python", "app.py"]
