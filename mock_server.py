from flask import Flask, request, jsonify
import json

app = Flask(__name__)

# Store conversation history and state
conversations = {}
user_states = {}

@app.route('/webhook', methods=['POST'])
def webhook():
    data = request.get_json()
    
    phone_number = data.get('phoneNumber')
    message = data.get('message')
    
    # Special reset command
    if message.lower() == 'reset conversation':
        conversations[phone_number] = []
        user_states[phone_number] = 'welcome'
        return jsonify({
            'message': 'Conversation reset successfully',
            'status': 'success'
        })
    
    # Initialize conversation history for this phone number
    if phone_number not in conversations:
        conversations[phone_number] = []
        user_states[phone_number] = 'welcome'
    
    # Add incoming message to history
    conversations[phone_number].append({
        'direction': 'in',
        'message': message
    })
    
    # Generate response based on message content and user state
    response_text, next_state = generate_response(message, phone_number)
    
    # Update user state
    user_states[phone_number] = next_state
    
    # Add outgoing message to history
    conversations[phone_number].append({
        'direction': 'out',
        'message': response_text
    })
    
    # Return response
    return jsonify({
        'message': response_text,
        'status': 'success'
    })

@app.route('/conversation/<phone_number>', methods=['GET'])
def get_conversation(phone_number):
    if phone_number in conversations:
        return jsonify({
            'phoneNumber': phone_number,
            'messages': conversations[phone_number]
        })
    else:
        return jsonify({
            'phoneNumber': phone_number,
            'messages': []
        })

def generate_response(message, phone_number):
    """Generate appropriate response based on message content and user state"""
    message = message.strip()
    current_state = user_states.get(phone_number, 'welcome')
    
    # State machine for conversation flow
    if current_state == 'welcome':
        if message.lower() in ["hi", "hello", "hey"]:
            return "Welcome to our glass measurement service! What's your name?", 'awaiting_name'
    elif current_state == 'awaiting_name':
        # Accept any reasonable name
        if len(message.split()) <= 3 and len(message) > 1:
            return f"Thanks {message}! What's your email address?", 'awaiting_email'
    elif current_state == 'awaiting_email':
        # Email validation
        if "@" in message and "." in message:
            if "@" in message and "." in message.split("@")[1]:
                return "Great! Do you know your glass measurements?", 'awaiting_measurement_choice'
            else:
                return "Please provide a valid email address", 'awaiting_email'
    elif current_state == 'awaiting_measurement_choice':
        if message.lower() in ["yes", "yeah", "yep"]:
            return "Please provide the width and height in centimeters.", 'awaiting_measurements'
        elif message.lower() in ["no", "nope"]:
            return "That's okay. You can send a photo of your space and we'll measure it for you.", 'awaiting_photo'
    elif current_state == 'awaiting_measurements':
        # Measurement input
        if " " in message and message.replace(" ", "").replace("x", "").replace("cm", "").replace(",", "").isdigit():
            # Handle various formats
            clean_message = message.replace("cm", "").replace(",", "")
            if "x" in clean_message:
                parts = clean_message.split("x")
            else:
                parts = clean_message.split()
                
            if len(parts) >= 2:
                width, height = parts[0], parts[1]
                # Validate measurements (simple check)
                try:
                    w, h = int(width), int(height)
                    if w <= 150 and h <= 150:
                        return f"Thanks! Validating your measurements...\nYour glass size ({w}cm x {h}cm) is within our acceptable range. Proceeding to technical validation...", 'technical_validation'
                    else:
                        return f"Thanks! Validating your measurements...\nYour glass size ({w}cm x {h}cm) exceeds our maximum dimensions (150cm x 150cm). Would you like to adjust your measurements?", 'awaiting_measurements'
                except ValueError:
                    pass
    elif current_state == 'technical_validation' or current_state == 'stock_complete':
        if "proceed with payment" in message.lower():
            return "Please complete your payment using this link: https://payment.example.com/pay", 'awaiting_payment'
    elif current_state == 'awaiting_payment':
        if "screenshot" in message.lower():
            return "Thank you for uploading your payment screenshot. We're verifying your payment now.", 'payment_verification'
    
    # OCR failure simulation
    if message.lower() == "image":
        return "We're processing your image... OCR confidence is low. Transferring to human agent for review.", 'hitl_review'
    
    # Parallel processing simulation
    if "technical agent" in message.lower():
        return "Technical agent validating your request... Glass type identified as tempered glass. Feasibility check complete.", 'technical_complete'
    
    if "stock agent" in message.lower():
        return "Stock agent checking availability... Item is in stock. Ready for quotation generation.", 'stock_complete'
    
    # Default response based on current state
    state_prompts = {
        'welcome': "Welcome! Please say Hi to begin.",
        'awaiting_name': "What's your name?",
        'awaiting_email': "What's your email address?",
        'awaiting_measurement_choice': "Do you know your glass measurements? (yes/no)",
        'awaiting_measurements': "Please provide width and height in centimeters (e.g., 120 80 or 120x80).",
        'awaiting_photo': "Please send a photo of your space.",
        'technical_validation': "Proceeding with technical validation.",
        'awaiting_payment': "Please complete your payment.",
        'payment_verification': "Payment verified successfully!",
        'hitl_review': "Human agent will contact you shortly.",
        'technical_complete': "Technical validation complete.",
        'stock_complete': "Stock check complete."
    }
    
    return state_prompts.get(current_state, "I didn't understand that. Could you please rephrase?"), current_state

@app.route('/', methods=['GET'])
def health_check():
    return jsonify({
        'status': 'ok',
        'message': 'WhatsApp Bot Mock Server is running'
    })

@app.route('/health', methods=['GET'])
def health():
    return jsonify({
        'status': 'healthy'
    })

if __name__ == '__main__':
    print("Starting WhatsApp Bot Mock Server...")
    print("Server running on http://localhost:8502")
    print("Endpoints available:")
    print("  POST /webhook - Send messages to the bot")
    print("  GET /conversation/<phone_number> - Get conversation history")
    print("  GET / - Health check")
    print("  GET /health - Health endpoint")
    app.run(host='0.0.0.0', port=8502, debug=True)