import os
import requests

API_KEY = os.environ.get("RESTCOUNTRIES_API_KEY")

if not API_KEY:
    print("No API key found. Set RESTCOUNTRIES_API_KEY and try again.")
    exit()

response = requests.get(
  "https://api.restcountries.com/countries/v5/region/Europe?response_fields=names.common,population",
  headers={'Authorization': f'Bearer {API_KEY}'}
)

country_data = response.json()["data"]["objects"]

top10_cmn_ctry_names = []
for row_num, country in enumerate(country_data):
        if row_num <= 10:
            top10_cmn_ctry_names.append(country["names"]["common"])

for country_name in top10_cmn_ctry_names:
    print(country_name)


