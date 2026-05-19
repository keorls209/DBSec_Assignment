# Use an official Python runtime as a parent image
FROM python:3.10-slim

# Set the working directory inside the container
WORKDIR /app

# Copy the dependencies file from the host's src folder to the container
COPY src/requirements.txt .

# Install the Python dependencies
RUN pip install --no-cache-dir -r requirements.txt

# Copy the rest of the application source code from src into the container
COPY src/ .

# Expose the port the Flask app runs on
EXPOSE 5001

# Command to run the application
CMD ["python", "app.py"]