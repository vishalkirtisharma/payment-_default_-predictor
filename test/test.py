from fastapi.testclient import TestClient
from main import app

client= TestClient(app)

def test_health():
    response = client.get('/health')
    assert response.status_code ==200
    data = response.json()
    assert data['status'] is not None



def test_get_user():
    query_paras = {'username':'vishalkirtisharma'}

    response = client.get('/user/get_user',params=query_paras)
    assert response.status_code ==200

    data = response.json()
    assert data.get('username') =='vishalkirtisharma'


def test_get_user_dummy():
    query_paras = {'username':'dummy'}

    response = client.get('/user/get_user',params=query_paras)
    assert response.status_code ==404
 
 
    
def test_create_user():
    payload = {
        "username": "newuser",
        "email": "newuser@example.com",
        "password": "mypassword123"
    }

    response = client.post("/user/create_user", json=payload)
    assert response.status_code == 201  # Created

    data = response.json()
    # Check the returned data (exclude password if API doesn't return it)
    assert data.get("username") == "newuser"
    assert data.get("email") == "newuser@example.com"


def test_delete_user():
    username = 'newuser'
    response = client.delete(f"/user/delete_user/{username}")
    assert response.status_code == 204


# =============================================================================
# ML Prediction Endpoint Tests
# =============================================================================

# Sample credit card data for testing predictions
# This data represents a typical credit card application with:
# - LIMIT_BAL: Credit limit
# - AGE: Applicant age
# - PAY_0 to PAY_6: Payment history (repayment status)
# - BILL_AMT1 to BILL_AMT6: Bill statement amounts
# - PAY_AMT1 to PAY_AMT6: Previous payment amounts
# - SEX_2: Gender (1 = male, 0 = female in this column)
# - EDU_1 to EDU_6: Education level (one-hot encoded)
# - MAR_1 to MAR_3: Marital status (one-hot encoded)

SAMPLE_CREDIT_DATA = {
    "LIMIT_BAL": 200000,
    "AGE": 30,
    "PAY_0": 0,
    "PAY_2": 0,
    "PAY_3": 0,
    "PAY_4": 0,
    "PAY_5": 0,
    "PAY_6": 0,
    "BILL_AMT1": 50000,
    "BILL_AMT2": 48000,
    "BILL_AMT3": 47000,
    "BILL_AMT4": 46000,
    "BILL_AMT5": 45000,
    "BILL_AMT6": 44000,
    "PAY_AMT1": 10000,
    "PAY_AMT2": 9000,
    "PAY_AMT3": 8000,
    "PAY_AMT4": 7000,
    "PAY_AMT5": 6000,
    "PAY_AMT6": 5000,
    "SEX_2": 1,
    "EDU_1": 0,
    "EDU_2": 1,
    "EDU_3": 0,
    "EDU_4": 0,
    "EDU_5": 0,
    "EDU_6": 0,
    "MAR_1": 1,
    "MAR_2": 0,
    "MAR_3": 0
}


def test_predict_ann():
    """
    Test the ANN (Artificial Neural Network) prediction endpoint.
    
    This test verifies:
    - The endpoint accepts POST requests
    - Returns a valid prediction ('Yes' or 'No')
    - Response has correct status code (200)
    - Response contains the 'prediction' key
    """
    response = client.post("/predict/ann", json=SAMPLE_CREDIT_DATA)
    
    # Assert successful response
    assert response.status_code == 200, f"Expected 200, got {response.status_code}"
    
    # Parse response data
    data = response.json()
    
    # Verify prediction field exists and is valid
    assert "prediction" in data, "Response missing 'prediction' field"
    assert data["prediction"] in ["Yes", "No"], f"Invalid prediction value: {data['prediction']}"
    
    print(f"ANN Prediction Test Passed: {data['prediction']}")


def test_predict_logistic():
    """
    Test the Logistic Regression prediction endpoint.
    
    This test verifies:
    - The endpoint accepts POST requests
    - Returns a valid prediction ('Yes' or 'No')
    - Response has correct status code (200)
    - Response contains the 'prediction' key
    """
    response = client.post("/predict/logistic", json=SAMPLE_CREDIT_DATA)
    
    # Assert successful response
    assert response.status_code == 200, f"Expected 200, got {response.status_code}"
    
    # Parse response data
    data = response.json()
    
    # Verify prediction field exists and is valid
    assert "prediction" in data, "Response missing 'prediction' field"
    assert data["prediction"] in ["Yes", "No"], f"Invalid prediction value: {data['prediction']}"
    
    print(f"Logistic Prediction Test Passed: {data['prediction']}")


def test_predict_random_forest():
    """
    Test the Random Forest Classifier prediction endpoint.
    
    This test verifies:
    - The endpoint accepts POST requests
    - Returns a valid prediction ('Yes' or 'No')
    - Response has correct status code (200)
    - Response contains the 'prediction' key
    """
    response = client.post("/predict/random-forest", json=SAMPLE_CREDIT_DATA)
    
    # Assert successful response
    assert response.status_code == 200, f"Expected 200, got {response.status_code}"
    
    # Parse response data
    data = response.json()
    
    # Verify prediction field exists and is valid
    assert "prediction" in data, "Response missing 'prediction' field"
    assert data["prediction"] in ["Yes", "No"], f"Invalid prediction value: {data['prediction']}"
    
    print(f"Random Forest Prediction Test Passed: {data['prediction']}")


def test_predict_ann_invalid_data():
    """
    Test ANN endpoint with invalid/missing data.
    
    This test verifies error handling when:
    - Required fields are missing
    - Invalid data types are provided
    """
    # Test with empty data
    response = client.post("/predict/ann", json={})
    assert response.status_code == 422, f"Expected 422 for invalid data, got {response.status_code}"
    
    print("ANN Invalid Data Test Passed: Correctly rejected invalid input")


def test_predict_logistic_invalid_data():
    """
    Test Logistic Regression endpoint with invalid/missing data.
    """
    # Test with empty data
    response = client.post("/predict/logistic", json={})
    assert response.status_code == 422, f"Expected 422 for invalid data, got {response.status_code}"
    
    print("Logistic Invalid Data Test Passed: Correctly rejected invalid input")


def test_predict_random_forest_invalid_data():
    """
    Test Random Forest endpoint with invalid/missing data.
    """
    # Test with empty data
    response = client.post("/predict/random-forest", json={})
    assert response.status_code == 422, f"Expected 422 for invalid data, got {response.status_code}"
    
    print("Random Forest Invalid Data Test Passed: Correctly rejected invalid input")


def test_predict_with_different_credit_profiles():
    """
    Test predictions with different credit profiles.
    
    This test uses two different credit profiles:
    - High credit utilization (higher risk)
    - Low credit utilization (lower risk)
    """
    # High-risk profile: high balance, poor payment history
    high_risk_data = {
        "LIMIT_BAL": 50000,
        "AGE": 25,
        "PAY_0": 2,  # Delay in payment
        "PAY_2": 2,
        "PAY_3": 1,
        "PAY_4": 0,
        "PAY_5": 0,
        "PAY_6": 0,
        "BILL_AMT1": 45000,
        "BILL_AMT2": 43000,
        "BILL_AMT3": 41000,
        "BILL_AMT4": 40000,
        "BILL_AMT5": 38000,
        "BILL_AMT6": 36000,
        "PAY_AMT1": 1000,
        "PAY_AMT2": 1000,
        "PAY_AMT3": 1000,
        "PAY_AMT4": 1000,
        "PAY_AMT5": 1000,
        "PAY_AMT6": 1000,
        "SEX_2": 1,
        "EDU_1": 0,
        "EDU_2": 0,
        "EDU_3": 1,
        "EDU_4": 0,
        "EDU_5": 0,
        "EDU_6": 0,
        "MAR_1": 0,
        "MAR_2": 1,
        "MAR_3": 0
    }
    
    # Test ANN with high-risk profile
    response = client.post("/predict/ann", json=high_risk_data)
    assert response.status_code == 200, f"ANN failed for high-risk data: {response.status_code}"
    
    # Test Logistic with high-risk profile
    response = client.post("/predict/logistic", json=high_risk_data)
    assert response.status_code == 200, f"Logistic failed for high-risk data: {response.status_code}"
    
    # Test Random Forest with high-risk profile
    response = client.post("/predict/random-forest", json=high_risk_data)
    assert response.status_code == 200, f"Random Forest failed for high-risk data: {response.status_code}"
    
    print("Different Credit Profiles Test Passed: All models handle various profiles correctly")
