import pytest
from fastapi.testclient import TestClient
from server_gemini import app
from tests.mock_data.pet_status import PetStatus

client = TestClient(app)

def test_autonomous_behavior():
    response = client.post(
        "/pet/plan", 
        headers={"Content-Type": "application/json"}, 
        json=PetStatus
    )
    assert response.status_code == 200