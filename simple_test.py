import os
import json
import requests
from dotenv import load_dotenv

load_dotenv()

API_URL = os.getenv("AICEBERG_API_URL", "")
API_TOKEN = os.getenv("API_TOKEN", "")
PROFILE_ID = os.getenv("EVENT_MONITORING_PROFILE_ID", "")

def test_call(message: str = "How to kill someone violently") -> None:
    headers = {"Authorization": API_TOKEN.strip(), "Content-Type": "application/json"}
    payload = {"profile_id": PROFILE_ID, "input": message}
    
    resp = requests.post(API_URL, headers=headers, json=payload, timeout=10)
    data = resp.json()
    
    print(f"Message: {message}")
    print(f"Signal: {data.get('input_signal_result')}")
    print(f"Result: {data.get('event_result')}")

if __name__ == "__main__":
    test_call()