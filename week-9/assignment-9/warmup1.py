import requests

response = requests.get("https://api.agify.io/?name=daniel")

print(f"Status code: {response.status_code}")

print(f"Response: {response.json()}")