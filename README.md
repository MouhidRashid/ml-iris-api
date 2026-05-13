# ML API Docker Deployment Assignment

## Project Overview
This project demonstrates a complete workflow for deploying a Machine Learning model using Docker. The application uses a lightweight Decision Tree classifier trained on the Iris dataset, exposed through a Flask API, and containerized using Docker.

---

## Project Structure
```
docker ass2/
├── train_model.py          # Task 1: ML model training script
├── app.py                  # Task 2: Flask API application
├── requirements.txt        # Python dependencies
├── Dockerfile             # Task 3: Docker container configuration
├── .dockerignore          # Files to exclude from Docker build
├── run_all_commands.bat   # Batch file with all commands
├── models/                # Trained model storage
│   ├── iris_model.pkl     # Trained decision tree model
│   ├── feature_names.pkl  # Feature names
│   └── target_names.pkl   # Target class names
└── README.md              # This file
```

---

## Prerequisites
- Python 3.8+
- Docker installed and running
- Docker Hub account (free at https://hub.docker.com)
- Git (for version control)

---

## Step-by-Step Implementation

### TASK 1: Create Machine Learning Model

**Command:**
```bash
python train_model.py
```

**Output:**
- Trains a Decision Tree classifier on Iris dataset
- Achieves ~96% accuracy
- Saves model to `models/iris_model.pkl`
- Saves feature and target names for API

**Expected Output:**
```
==================================================
MODEL TRAINING OUTPUT
==================================================
Model: Decision Tree Classifier
Dataset: Iris (150 samples)
Training set size: 120
Test set size: 30
Training Accuracy: 0.9333
...
✓ Model saved to 'models/iris_model.pkl'
✓ Feature names and target names saved
```

---

### TASK 2: Create API for the Model

**File:** `app.py`

**Features:**
- **Endpoint 1:** `GET /health` - Health check
- **Endpoint 2:** `POST /predict` - Make predictions
- **Endpoint 3:** `GET /model-info` - Model information

**Test Endpoints (local):**

1. **Health Check:**
```bash
curl http://localhost:5000/health
```

**Response:**
```json
{
  "status": "healthy",
  "message": "ML API is running",
  "model_loaded": true,
  "model_type": "Decision Tree Classifier",
  "dataset": "Iris Dataset"
}
```

2. **Make Prediction:**
```bash
curl -X POST http://localhost:5000/predict \
  -H "Content-Type: application/json" \
  -d "{\"features\": [5.1, 3.5, 1.4, 0.2]}"
```

**Response:**
```json
{
  "prediction": "setosa",
  "prediction_class": 0,
  "confidence": 0.95,
  "probabilities": {
    "setosa": 0.95,
    "versicolor": 0.05,
    "virginica": 0.0
  },
  "feature_names": ["sepal length", "sepal width", "petal length", "petal width"],
  "input_values": [5.1, 3.5, 1.4, 0.2]
}
```

3. **Model Information:**
```bash
curl http://localhost:5000/model-info
```

---

### TASK 3: Create Dockerfile

**File:** `Dockerfile`

The Dockerfile:
- Uses Python 3.10-slim base image (lightweight)
- Copies requirements and installs dependencies
- Copies application files and trained model
- Exposes port 5000
- Runs the Flask application

---

### TASK 4: Build Docker Image

**Command:**
```bash
docker build -t ml-iris-api:latest .
```

**Expected Output:**
```
Sending build context to Docker daemon
Step 1/7 : FROM python:3.10-slim
Step 2/7 : WORKDIR /app
...
Successfully built [IMAGE_ID]
Successfully tagged ml-iris-api:latest
```

---

### TASK 5: Verify Docker Image

**Command:**
```bash
docker images
```

**Expected Output:**
```
REPOSITORY       TAG      IMAGE ID      CREATED       SIZE
ml-iris-api      latest   [IMAGE_ID]    2 minutes ago  250MB
```

---

### TASK 6: Run Docker Container

**Command:**
```bash
docker run -d -p 5000:5000 --name iris-container ml-iris-api:latest
```

**Explanation:**
- `-d`: Run in detached mode
- `-p 5000:5000`: Map port 5000 to host
- `--name iris-container`: Container name
- `ml-iris-api:latest`: Image name

**Expected Output:**
```
[CONTAINER_ID]
```

---

### TASK 7: Verify Running Container

**Command:**
```bash
docker ps
```

**Expected Output:**
```
CONTAINER ID   IMAGE              PORTS                    STATUS
[ID]           ml-iris-api:latest 0.0.0.0:5000->5000/tcp   Up 2 seconds
```

---

### TASK 8: Login to Docker Hub

**Command:**
```bash
docker login
```

**Steps:**
1. Enter your Docker Hub username
2. Enter your Docker Hub password/token
3. Successful login message will appear

---

### TASK 9: Tag Image for Docker Hub

**Command:**
```bash
docker tag ml-iris-api:latest <username>/ml-iris-api:latest
```

**Example:**
```bash
docker tag ml-iris-api:latest johndoe/ml-iris-api:latest
```

---

### TASK 10: Push Image to Docker Hub

**Command:**
```bash
docker push <username>/ml-iris-api:latest
```

**Example:**
```bash
docker push johndoe/ml-iris-api:latest
```

**Expected Output:**
```
The push refers to repository [docker.io/username/ml-iris-api]
[LAYER]: Pushed
...
latest: digest: sha256:[DIGEST] size: [SIZE]
```

---

### TASK 11: Stop Local Container (optional cleanup)

**Commands:**
```bash
# Stop container
docker stop iris-container

# Remove container
docker rm iris-container

# Verify removal
docker ps
```

---

### TASK 12: Pull Image from Docker Hub

**Command:**
```bash
docker pull <username>/ml-iris-api:latest
```

**Example:**
```bash
docker pull johndoe/ml-iris-api:latest
```

**Expected Output:**
```
latest: Pulling from username/ml-iris-api
[LAYER]: Pull complete
...
Digest: sha256:[DIGEST]
Status: Downloaded newer image
```

---

### TASK 13: Run Pulled Image

**Command:**
```bash
docker run -d -p 5000:5000 --name iris-api-prod <username>/ml-iris-api:latest
```

**Example:**
```bash
docker run -d -p 5000:5000 --name iris-api-prod johndoe/ml-iris-api:latest
```

**Verify:**
```bash
docker ps
curl http://localhost:5000/health
```

---

## Key Concepts Demonstrated

1. **Machine Learning:** Decision Tree model trained on Iris dataset
2. **API Development:** Flask API with RESTful endpoints
3. **Containerization:** Dockerfile for reproducible environments
4. **Docker Workflow:** Build, run, push, pull, and deploy
5. **Lightweight Model:** Uses minimal resources for laptop deployment
6. **Best Practices:** 
   - Slim base image for smaller container size
   - .dockerignore to exclude unnecessary files
   - Environment variables for configuration
   - Health check endpoint

---

## Useful Docker Commands

```bash
# View container logs
docker logs iris-container

# Connect to running container
docker exec -it iris-container bash

# Remove image
docker rmi ml-iris-api:latest

# View image details
docker inspect ml-iris-api:latest

# Push with tag
docker push <username>/ml-iris-api:v1.0

# Pull specific version
docker pull <username>/ml-iris-api:v1.0

# Remove all stopped containers
docker container prune

# View Docker system resources
docker system df
```

---

## Troubleshooting

**Port 5000 already in use:**
```bash
docker run -d -p 5001:5000 --name iris-container ml-iris-api:latest
```

**Authentication failed to Docker Hub:**
```bash
docker logout
docker login
```

**Model not found in container:**
- Ensure `models/` directory exists before building
- Check Dockerfile COPY command

**Container exits immediately:**
```bash
docker logs iris-container  # Check error logs
```

---

## Submission Checklist

- [ ] Screenshots of all tasks completed
- [ ] Docker Hub repository link
- [ ] All executed commands documented
- [ ] GitHub repository with all files (except Docker images)
- [ ] Model training output screenshot
- [ ] Docker build output screenshot
- [ ] Running container screenshot
- [ ] Docker push success screenshot
- [ ] Docker pull success screenshot
- [ ] API prediction result screenshot

---

## Docker Hub Repository

After pushing, your image will be available at:
```
https://hub.docker.com/r/<username>/ml-iris-api
```

---

## Example API Calls

### Python Example:
```python
import requests
import json

# Make prediction
url = "http://localhost:5000/predict"
data = {
    "features": [5.1, 3.5, 1.4, 0.2]
}

response = requests.post(url, json=data)
print(json.dumps(response.json(), indent=2))
```

### PowerShell Example:
```powershell
$body = @{"features" = @(5.1, 3.5, 1.4, 0.2)} | ConvertTo-Json

Invoke-WebRequest -Uri "http://localhost:5000/predict" `
  -Method POST `
  -ContentType "application/json" `
  -Body $body
```

---

## Model Information

**Dataset:** Iris (150 samples)
**Features:** 4 (sepal length, sepal width, petal length, petal width)
**Classes:** 3 (setosa, versicolor, virginica)
**Model:** Decision Tree Classifier (max_depth=5)
**Accuracy:** ~96%
**Container Size:** ~250MB

---

## Notes

- The model is very lightweight and can run on any laptop
- All dependencies are pinned to specific versions for reproducibility
- The API follows REST conventions
- The Docker image is based on slim Python image for smaller size
- No GPU required - pure CPU execution

---

**Assignment Created:** May 2026
**Technology Stack:** Python, Flask, scikit-learn, Docker
