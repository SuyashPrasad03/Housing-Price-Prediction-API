# Use a lightweight Python version
FROM python:3.9-slim

# Set working directory inside the container
WORKDIR /app

# Copy requirements and install dependencies
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy the source code and the trained model
COPY src/ ./src/
COPY model/ ./model/

# Expose the port the app runs on
EXPOSE 8000

# Command to run the app
CMD ["uvicorn", "src.app:app", "--host", "0.0.0.0", "--port", "8000"]