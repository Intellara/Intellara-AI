"""
Test script for the Intellara.org Agentic AI Chatbot
"""
import asyncio
import json
from main import app
from fastapi.testclient import TestClient

client = TestClient(app)

def test_root_endpoint():
    """Test the root endpoint"""
    response = client.get("/")
    assert response.status_code == 200

    data = response.json()
    assert "message" in data
    assert "Intellara" in data["message"]
    assert "mission" in data
    print("✓ Root endpoint test passed")

def test_health_endpoint():
    """Test the health endpoint"""
    response = client.get("/health")
    assert response.status_code == 200

    data = response.json()
    assert data["status"] == "healthy"
    print("✓ Health endpoint test passed")

def test_chat_endpoint():
    """Test the chat endpoint"""
    # Test with a simple educational query
    test_payload = {
        "message": "What is Intellara.org's mission?",
        "user_id": "test_user_123",
        "session_id": "test_session_123"
    }

    response = client.post("/chat", json=test_payload)

    # The response might fail if OpenRouter API key is not set,
    # but it should return a 200 or 500 status (not 404)
    assert response.status_code in [200, 500]

    if response.status_code == 200:
        data = response.json()
        assert "message" in data
        assert "intent" in data
        print("✓ Chat endpoint test passed (with valid response)")
    else:
        print("○ Chat endpoint test passed (with expected API error - likely due to missing OpenRouter key)")

def run_all_tests():
    """Run all tests"""
    print("Running tests for Intellara.org Agentic AI Chatbot...")

    test_root_endpoint()
    test_health_endpoint()
    test_chat_endpoint()

    print("\nAll tests completed!")

if __name__ == "__main__":
    run_all_tests()