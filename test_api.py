"""
Test script for ML API endpoints
Run this after starting the Flask app or Docker container
"""

import requests
import json
from datetime import datetime

API_BASE_URL = "http://localhost:5000"

def print_section(title):
    """Print formatted section header"""
    print("\n" + "="*60)
    print(f"  {title}")
    print("="*60)

def test_health():
    """Test health check endpoint"""
    print_section("TEST 1: Health Check Endpoint")
    try:
        response = requests.get(f"{API_BASE_URL}/health")
        print(f"Status Code: {response.status_code}")
        print("Response:")
        print(json.dumps(response.json(), indent=2))
        return response.status_code == 200
    except Exception as e:
        print(f"Error: {e}")
        return False

def test_model_info():
    """Test model information endpoint"""
    print_section("TEST 2: Model Information Endpoint")
    try:
        response = requests.get(f"{API_BASE_URL}/model-info")
        print(f"Status Code: {response.status_code}")
        print("Response:")
        print(json.dumps(response.json(), indent=2))
        return response.status_code == 200
    except Exception as e:
        print(f"Error: {e}")
        return False

def test_prediction(features, description=""):
    """Test prediction endpoint"""
    print_section(f"TEST: Prediction - {description}")
    try:
        data = {"features": features}
        response = requests.post(
            f"{API_BASE_URL}/predict",
            json=data,
            headers={"Content-Type": "application/json"}
        )
        print(f"Status Code: {response.status_code}")
        print("Request:")
        print(json.dumps({"features": features}, indent=2))
        print("\nResponse:")
        print(json.dumps(response.json(), indent=2))
        return response.status_code == 200
    except Exception as e:
        print(f"Error: {e}")
        return False

def test_invalid_input():
    """Test error handling with invalid input"""
    print_section("TEST: Error Handling - Invalid Input")
    try:
        data = {"features": [1, 2, 3]}  # Only 3 features instead of 4
        response = requests.post(
            f"{API_BASE_URL}/predict",
            json=data,
            headers={"Content-Type": "application/json"}
        )
        print(f"Status Code: {response.status_code}")
        print("Response:")
        print(json.dumps(response.json(), indent=2))
        return response.status_code == 400
    except Exception as e:
        print(f"Error: {e}")
        return False

def main():
    """Run all tests"""
    print("\n" + "="*60)
    print("  ML API COMPREHENSIVE TEST SUITE")
    print("="*60)
    print(f"  API Base URL: {API_BASE_URL}")
    print(f"  Timestamp: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print("="*60)
    
    # Test cases
    tests = [
        ("Health Check", test_health),
        ("Model Info", test_model_info),
        ("Invalid Input", test_invalid_input),
    ]
    
    # Add prediction tests with different samples
    prediction_tests = [
        ([5.1, 3.5, 1.4, 0.2], "Setosa Sample"),
        ([6.0, 2.9, 4.5, 1.5], "Versicolor Sample"),
        ([7.1, 3.0, 5.9, 2.1], "Virginica Sample"),
    ]
    
    # Run all tests
    results = []
    for test_name, test_func in tests:
        result = test_func()
        results.append((test_name, result))
    
    for features, description in prediction_tests:
        result = test_prediction(features, description)
        results.append((f"Prediction: {description}", result))
    
    # Print summary
    print_section("TEST SUMMARY")
    passed = sum(1 for _, result in results if result)
    total = len(results)
    print(f"\nPassed: {passed}/{total}")
    print("\nDetailed Results:")
    for test_name, result in results:
        status = "✓ PASS" if result else "✗ FAIL"
        print(f"  {status}: {test_name}")
    
    print("\n" + "="*60)
    if passed == total:
        print("  ✓ ALL TESTS PASSED!")
    else:
        print(f"  ✗ {total - passed} test(s) failed")
    print("="*60 + "\n")

if __name__ == "__main__":
    main()
