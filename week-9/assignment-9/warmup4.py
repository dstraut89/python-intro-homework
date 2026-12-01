import requests

def urlcorrection(url):
    repairedURL = (f"https://{url}")
    return repairedURL

user_url = input("What url are you seeking to see if it is real?: ").lower().strip()

if user_url[:7] != "https://":
    user_url = urlcorrection(user_url)
    
if user_url == "" or user_url == "none":
    user_url = ("https://thisurldoesnotexist.example.com")


  
try:
    response = requests.get(user_url)
    if response. status_code == 200:
        print(f"The URL you typed in {user_url} does exist. Use your browser and check it out.")
    elif response.status_code != 200:
        print(f"The URL you typed in {user_url} does not exist. Request failed: status {response.status_code}")
except requests.exceptions.RequestException as e:
    print(f"Network error: Server not available, Check connection and try again. Error code:{e}")