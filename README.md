# WhatsApp Automation Framework

This is a multi-layer automation framework for testing a complex WhatsApp chatbot system with:
- Customer onboarding
- Measurement logic (OCR + manual input + help + site visit)
- HITL (Human-in-the-loop) steps
- Two-agent parallel processing
- Rulebook validation
- Stock check
- Quotation generation
- PDF creation
- Payment flow
- Payment verification
- Installation scheduling

## Framework Structure

### 🌟 Layer 1: WhatsApp Chatbot API Automation (Postman/Newman)
Tests the real conversation flow including:
- Step-by-step bot replies
- Validations
- Routing logic
- Message formats
- Error messages
- Branching paths
- OCR scenarios
- HITL scenarios
- Payment sequences

### 🌟 Layer 2: Rule Engine Validation (Python)
Validates business rules including:
- Glass rulebook
- Feasibility checks
- Panel sizes
- Stabilizer logic
- ERP mapping
- Price calculation
- Quotation PDF logic

### 🌟 Layer 3: Integration Testing (Botium)
End-to-end conversation testing:
- Multi-turn dialogues
- Utterance variations
- Context handling
- Parallel agent interactions

## 📁 Directory Structure

```
whatsapp-automation/
├─ postman/                 # Layer 1: API tests
│  ├─ collection_whatsapp.json
│  └─ env.json
├─ python-tests/           # Layer 2: Rule validation
│  ├─ requirements.txt
│  ├─ config.yaml
│  ├─ data/
│  │  ├─ measurements.csv
│  │  └─ conversation_cases.csv
│  ├─ src/
│  │  ├─ api_client.py
│  │  ├─ rule_validator.py
│  │  └─ ocr_simulator.py
│  └─ tests/
│     ├─ test_api_flow.py
│     ├─ test_rulebook.py
│     └─ test_ocr_flow.py
├─ botium/                 # Layer 3: Conversation tests
│  ├─ botium.json
│  ├─ convo/
│  │  └─ 001_measurement_convo.convo.txt
│  └─ utterances/
│     └─ greetings.txt
└─ .github/workflows/      # CI/CD pipelines
   └─ run-tests.yml
```

## 🚀 Setup Instructions

### Layer 1: Postman/Newman Setup
1. Install Node.js
2. Install Newman: `npm install -g newman`
3. Update environment variables in `postman/env.json`
4. Run tests: `newman run postman/collection_whatsapp.json -e postman/env.json`

### Layer 2: Python Rule Validation Setup
1. Install Python 3.9+
2. Install dependencies: `pip install -r python-tests/requirements.txt`
3. Update configuration in `python-tests/config.yaml`
4. Run tests: `python -m pytest python-tests/tests/ -v`

### Layer 3: Botium Setup
1. Install Node.js
2. Install Botium CLI: `npm install -g botium-cli`
3. Update configuration in `botium/botium.json`
4. Run tests: `botium-cli run --convos botium/convo --config botium/botium.json`

## 🔄 CI/CD Pipeline

GitHub Actions workflow runs all test layers automatically:
- On every push to main branch
- On every pull request to main branch
- Weekly on Mondays at 2 AM

Test results are archived as artifacts for review.

## 🎯 Test Coverage

### Customer Journey Testing
1. **Onboarding Flow**: Name/Email validation, incorrect input handling
2. **Measurement Flow**: 
   - Customer knows measurements → validation
   - Input type → Image/Text
   - OCR extraction (confidence >= 0.65)
   - OCR failure → HITL review
   - Needs help → measurement guide
   - Cannot measure → site visit booking
   - Inspector data capture
3. **Parallel Processing**:
   - Technical Agent: Rulebook validation, feasibility check
   - Stock Agent: Availability check, alternative suggestions
   - Supervisor merge
4. **Installation Details**: Address capture, scheduling
5. **Quotation**: PDF creation, HITL approval, return modified quote
6. **Customer Decision**: Accept/Reject, payment flow, screenshot upload, payment validation (HITL), installation scheduling

## 📞 WhatsApp Endpoint

Bot URL: http://13.127.205.128:8502/# chatbot_automation
