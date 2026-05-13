"""
Task 2: Flask API for ML Model Serving
This API exposes endpoints for model predictions and health checks.
"""

from flask import Flask, request, jsonify
import pickle
import numpy as np
import os
from sklearn.datasets import load_iris
from sklearn.tree import DecisionTreeClassifier
from sklearn.model_selection import train_test_split

app = Flask(__name__)

# Load the trained model and feature names
MODEL_PATH = 'models/iris_model.pkl'
FEATURES_PATH = 'models/feature_names.pkl'
TARGETS_PATH = 'models/target_names.pkl'

def train_model_fallback():
    """Train model on-the-fly if pickle loading fails"""
    print("Training model fallback...")
    iris = load_iris()
    X_train, X_test, y_train, y_test = train_test_split(
        iris.data, iris.target, test_size=0.2, random_state=42
    )
    model = DecisionTreeClassifier(max_depth=5, random_state=42)
    model.fit(X_train, y_train)
    feature_names = iris.feature_names
    target_names = iris.target_names
    print(f"Fallback model trained. Accuracy: {model.score(X_test, y_test)}")
    return model, feature_names, target_names

# Load model on startup
model_loaded = False
try:
    with open(MODEL_PATH, 'rb') as f:
        model = pickle.load(f)
    with open(FEATURES_PATH, 'rb') as f:
        feature_names = pickle.load(f)
    with open(TARGETS_PATH, 'rb') as f:
        target_names = pickle.load(f)
    model_loaded = True
    print("Model loaded from pickle")
except Exception as e:
    print(f"Error loading model: {e}. Using fallback training...")
    model, feature_names, target_names = train_model_fallback()
    model_loaded = True


# Endpoint 1: Health Check
@app.route('/health', methods=['GET'])
def health():
    """
    Health check endpoint to verify the API is running.
    Returns: JSON with status and model information
    """
    return jsonify({
        'status': 'healthy',
        'message': 'ML API is running',
        'model_loaded': model_loaded,
        'model_type': 'Decision Tree Classifier',
        'dataset': 'Iris Dataset'
    }), 200


# Endpoint 2: Predictions
@app.route('/predict', methods=['POST'])
def predict():
    """
    Prediction endpoint that accepts iris features and returns prediction.
    
    Expected JSON input:
    {
        "features": [sepal_length, sepal_width, petal_length, petal_width]
    }
    
    Returns: JSON with prediction, probability, and feature names
    """
    try:
        if not model_loaded:
            return jsonify({
                'error': 'Model not loaded'
            }), 500
        
        data = request.get_json()
        
        if not data or 'features' not in data:
            return jsonify({
                'error': 'Invalid input. Please provide "features" as a list of 4 values.'
            }), 400
        
        features = np.array(data['features']).reshape(1, -1)
        
        if features.shape[1] != 4:
            return jsonify({
                'error': f'Expected 4 features, got {features.shape[1]}'
            }), 400
        
        # Make prediction
        prediction = model.predict(features)[0]
        probabilities = model.predict_proba(features)[0]
        
        return jsonify({
            'prediction': target_names[prediction],
            'prediction_class': int(prediction),
            'confidence': float(probabilities[prediction]),
            'probabilities': {
                target_names[i]: float(probabilities[i]) 
                for i in range(len(target_names))
            },
            'feature_names': list(feature_names),
            'input_values': list(data['features'])
        }), 200
    
    except Exception as e:
        return jsonify({
            'error': str(e)
        }), 500


# Endpoint 3: Model Information
@app.route('/model-info', methods=['GET'])
def model_info():
    """
    Returns information about the deployed model.
    Returns: JSON with model details and feature information
    """
    if not model_loaded:
        return jsonify({'error': 'Model not loaded'}), 500
    
    return jsonify({
        'model_type': 'Decision Tree Classifier',
        'dataset': 'Iris Dataset',
        'features': list(feature_names),
        'classes': list(target_names),
        'num_features': int(len(feature_names)),
        'num_classes': int(len(target_names)),
        'model_parameters': {
            'max_depth': int(model.get_depth()),
            'n_leaves': int(model.get_n_leaves())
        }
    }), 200


if __name__ == '__main__':
    # Run on 0.0.0.0 to allow external connections
    app.run(host='0.0.0.0', port=5000, debug=False)
