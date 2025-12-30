import os
from dotenv import load_dotenv
import requests

load_dotenv()

API_URL = "https://router.huggingface.co/hf-inference/models/google/pegasus-cnn_dailymail"
headers = {"Authorization": f"Bearer {os.environ.get('HF_TOKEN', '')}"}

test_text = "In today's rapidly evolving business environment, organizations are constantly seeking ways to gain a competitive advantage."

payload = {
    "inputs": test_text,
    "parameters": {
        "max_length": 250,
        "min_length": 50,
        "do_sample": False
    }
}

print("Testing HuggingFace API...")
print(f"Token present: {bool(os.environ.get('HF_TOKEN'))}")
print(f"Token: {os.environ.get('HF_TOKEN')[:10]}..." if os.environ.get('HF_TOKEN') else "No token")

try:
    response = requests.post(API_URL, headers=headers, json=payload, timeout=60)
    print(f"\nStatus Code: {response.status_code}")
    print(f"Response: {response.text}")
    
    if response.status_code == 200:
        result = response.json()
        print(f"\n✅ Success! Summary: {result[0]['summary_text']}")
    else:
        print(f"\n❌ Error: {response.status_code}")
        
except Exception as e:
    print(f"\n❌ Exception: {e}")
