import requests
import yaml
import os

class WhatsAppAPIClient:
    def __init__(self, config_path="config.yaml"):
        # Load configuration
        with open(config_path, 'r') as file:
            self.config = yaml.safe_load(file)
        
        self.base_url = self.config['api']['base_url']
        self.api_key = self.config['api']['api_key']
        self.session = requests.Session()
        self.session.headers.update({
            'Authorization': f'Bearer {self.api_key}',
            'Content-Type': 'application/json'
        })
    
    def send_message(self, phone_number, message):
        """
        Send a message to the WhatsApp chatbot
        """
        url = f"{self.base_url}/webhook"
        payload = {
            "phoneNumber": phone_number,
            "message": message
        }
        
        response = self.session.post(url, json=payload)
        return response
    
    def get_conversation_history(self, phone_number):
        """
        Get conversation history for a phone number
        """
        url = f"{self.base_url}/conversation/{phone_number}"
        response = self.session.get(url)
        return response

# Example usage
if __name__ == "__main__":
    client = WhatsAppAPIClient()
    response = client.send_message("+1234567890", "Hello")
    print(response.status_code)
    print(response.json())