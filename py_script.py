import requests



json_payload = {
    'model': 'llama3.2',
    'prompt': 'Hello, this is a test to check if it works!',
    'stream': False
    }

send_prompt = requests.post(
    'http://.../api/generate',
    json=json_payload
)

ai_response = send_prompt.json()

print(ai_response['response'])
