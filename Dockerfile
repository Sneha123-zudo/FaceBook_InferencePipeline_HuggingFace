# Step 1: Use an official Python base image
FROM python:3.10-slim

# Step 2: Set a working directory inside the container
WORKDIR /app

# Step 3: Copy your project files into the container
COPY . /app

# Step 4: Install dependencies
RUN pip install --default-timeout=100 --no-cache-dir -r requirements.txt

# Step 5: Expose the port FastAPI runs on
EXPOSE 8000

# Step 6: Run the FastAPI app with Uvicorn
CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]
