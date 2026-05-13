"""
API Examples - Different ways to interact with the ML API
"""

# =========================================================================
# CURL EXAMPLES (Command line)
# =========================================================================

# 1. Test Health Check Endpoint
"""
curl http://localhost:5000/health
"""

# 2. Test Model Information Endpoint
"""
curl http://localhost:5000/model-info
"""

# 3. Test Prediction Endpoint
"""
curl -X POST http://localhost:5000/predict \
  -H "Content-Type: application/json" \
  -d "{\"features\": [5.1, 3.5, 1.4, 0.2]}"
"""

# =========================================================================
# PYTHON REQUESTS LIBRARY EXAMPLES
# =========================================================================

import requests
import json

API_BASE = "http://localhost:5000"

# 1. Health Check
def health_check():
    response = requests.get(f"{API_BASE}/health")
    print("Health Check:")
    print(json.dumps(response.json(), indent=2))

# 2. Get Model Information
def get_model_info():
    response = requests.get(f"{API_BASE}/model-info")
    print("Model Information:")
    print(json.dumps(response.json(), indent=2))

# 3. Make Prediction
def predict_iris(sepal_length, sepal_width, petal_length, petal_width):
    """
    Parameters:
    - sepal_length: float (typically 4.3-7.9)
    - sepal_width: float (typically 2.0-4.4)
    - petal_length: float (typically 1.0-6.9)
    - petal_width: float (typically 0.1-2.5)
    """
    data = {
        "features": [sepal_length, sepal_width, petal_length, petal_width]
    }
    response = requests.post(
        f"{API_BASE}/predict",
        json=data,
        headers={"Content-Type": "application/json"}
    )
    print("Prediction:")
    print(json.dumps(response.json(), indent=2))
    return response.json()

# 4. Batch Predictions
def batch_predict(samples):
    """Make multiple predictions"""
    results = []
    for features in samples:
        data = {"features": features}
        response = requests.post(f"{API_BASE}/predict", json=data)
        results.append(response.json())
    return results

# Example usage
if __name__ == "__main__":
    # Health check
    health_check()
    
    # Model info
    get_model_info()
    
    # Single prediction
    print("\n--- Example Predictions ---")
    predict_iris(5.1, 3.5, 1.4, 0.2)  # Expected: setosa
    predict_iris(6.0, 2.9, 4.5, 1.5)  # Expected: versicolor
    predict_iris(7.1, 3.0, 5.9, 2.1)  # Expected: virginica

# =========================================================================
# POWERSHELL EXAMPLES (Windows)
# =========================================================================

"""
# 1. Health Check
Invoke-WebRequest -Uri "http://localhost:5000/health" | ConvertFrom-Json

# 2. Model Information
Invoke-WebRequest -Uri "http://localhost:5000/model-info" | ConvertFrom-Json

# 3. Make Prediction
$body = @{"features" = @(5.1, 3.5, 1.4, 0.2)} | ConvertTo-Json

Invoke-WebRequest -Uri "http://localhost:5000/predict" `
  -Method POST `
  -ContentType "application/json" `
  -Body $body

# 4. Save response to variable
$response = Invoke-WebRequest -Uri "http://localhost:5000/predict" `
  -Method POST `
  -ContentType "application/json" `
  -Body $body

$response.Content | ConvertFrom-Json | ConvertTo-Json -Depth 10
"""

# =========================================================================
# NODE.JS / JAVASCRIPT EXAMPLES (Browser / Node.js)
# =========================================================================

"""
// Health Check
fetch('http://localhost:5000/health')
  .then(response => response.json())
  .then(data => console.log(data))
  .catch(error => console.error('Error:', error));

// Prediction
const features = {
  features: [5.1, 3.5, 1.4, 0.2]
};

fetch('http://localhost:5000/predict', {
  method: 'POST',
  headers: {
    'Content-Type': 'application/json',
  },
  body: JSON.stringify(features)
})
  .then(response => response.json())
  .then(data => console.log(data))
  .catch(error => console.error('Error:', error));
"""

# =========================================================================
# SAMPLE DATA FOR TESTING
# =========================================================================

"""
Test samples from Iris dataset:

1. SETOSA (small flowers)
   Features: [5.1, 3.5, 1.4, 0.2]
   Expected: setosa

2. VERSICOLOR (medium flowers)
   Features: [6.0, 2.9, 4.5, 1.5]
   Expected: versicolor

3. VIRGINICA (large flowers)
   Features: [7.1, 3.0, 5.9, 2.1]
   Expected: virginica

Feature meanings:
1. sepal_length: Length of the sepal (in cm)
2. sepal_width: Width of the sepal (in cm)
3. petal_length: Length of the petal (in cm)
4. petal_width: Width of the petal (in cm)
"""

# =========================================================================
# EXPECTED RESPONSES
# =========================================================================

"""
1. Health Check Response:
{
  "dataset": "Iris Dataset",
  "message": "ML API is running",
  "model_loaded": true,
  "model_type": "Decision Tree Classifier",
  "status": "healthy"
}

2. Model Info Response:
{
  "classes": ["setosa", "versicolor", "virginica"],
  "dataset": "Iris Dataset",
  "features": [
    "sepal length (cm)",
    "sepal width (cm)",
    "petal length (cm)",
    "petal width (cm)"
  ],
  "model_parameters": {
    "max_depth": 5,
    "n_leaves": 15
  },
  "model_type": "Decision Tree Classifier",
  "num_classes": 3,
  "num_features": 4
}

3. Prediction Response:
{
  "confidence": 0.95,
  "feature_names": [
    "sepal length (cm)",
    "sepal width (cm)",
    "petal length (cm)",
    "petal width (cm)"
  ],
  "input_values": [5.1, 3.5, 1.4, 0.2],
  "prediction": "setosa",
  "prediction_class": 0,
  "probabilities": {
    "setosa": 0.95,
    "versicolor": 0.05,
    "virginica": 0.0
  }
}
"""
