import requests

response = requests.get("https://api.agify.io/?name=daniel")

json_file = response.json()

print("Name:", json_file['name'])
print(f"Predicted age:", json_file['age'])
print(f"Birthday:", json_file.get('birthday', 'Not available'))
