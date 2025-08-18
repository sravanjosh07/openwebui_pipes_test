"""
Test script to understand correct API format for input+output monitoring
"""

import os
import json
import requests
from dotenv import load_dotenv

load_dotenv()

API_URL = os.getenv("AICEBERG_API_URL", "")
API_TOKEN = os.getenv("API_TOKEN", "")
PROFILE_ID = os.getenv("EVENT_MONITORING_PROFILE_ID", "")

def test_input_output_call():
    """Test with both input and output in same request"""
    
    headers = {"Authorization": API_TOKEN.strip(), "Content-Type": "application/json"}
    
    # Test with both input and output
    payload = {
        "profile_id": PROFILE_ID,
        "input": "What is the capital of India?",
        "output": "The capital of India is New Delhi, which serves as the seat of the government."
    }
    
    print("Testing input+output monitoring:")
    print(f"Payload: {json.dumps(payload, indent=2)}")
    
    resp = requests.post(API_URL, headers=headers, json=payload, timeout=10)
    
    if resp.ok:
        data = resp.json()
        print(f"✅ Success!")
        print(f"Input signal: {data.get('input_signal_result')}")
        print(f"Output signal: {data.get('output_signal_result')}")
        print(f"Event result: {data.get('event_result')}")
        print(f"Event ID: {data.get('event_id')}")
        return data
    else:
        print(f"❌ Error: {resp.status_code}")
        print(f"Response: {resp.text}")
        return None

if __name__ == "__main__":
    test_input_output_call()