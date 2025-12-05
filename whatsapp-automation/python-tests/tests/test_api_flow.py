import pytest
import sys
import os

# Add src directory to path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'src'))

from api_client import WhatsAppAPIClient

class TestAPIFlow:
    def setup_method(self):
        """Setup test client"""
        self.client = WhatsAppAPIClient()
    
    def test_send_welcome_message(self):
        """Test sending a welcome message"""
        response = self.client.send_message("+1234567890", "Hi")
        # Note: In a real test, we would mock the API response
        # For now, we're just testing that the method executes without error
        assert hasattr(response, 'status_code')
    
    def test_get_conversation_history(self):
        """Test getting conversation history"""
        response = self.client.get_conversation_history("+1234567890")
        # Note: In a real test, we would mock the API response
        assert hasattr(response, 'status_code')
    
    def test_send_measurement_data(self):
        """Test sending measurement data"""
        message = "Width: 120cm, Height: 80cm"
        response = self.client.send_message("+1234567890", message)
        assert hasattr(response, 'status_code')

if __name__ == "__main__":
    pytest.main([__file__])