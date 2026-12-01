#1 import requests - fetch url (https://api.restcountries.com/countries/v5?response_fields=names.common,capitals,region,population)
#2 while loop - true for menu
'''
=== Country Explorer ===
1.        Search by name
2.      Filter by region
3.                  Quit
Choose an option  (1-3):
'''
#3 controller for option 1 Search by name
#4 controller for option 2 Filter by region
#5 handle missing data - use .get() or a conditional to display "N/A" so code doesn't crash.
#6 Handle errors - wrap API request (#1) in try/except and check the status code
import os
import requests

API_KEY = os.environ.get("RESTCOUNTRIES_API_KEY")

if not API_KEY:
    print("No API key found. Set RESTCOUNTRIES_API_KEY and try again.")
    exit()

url = "https://api.restcountries.com/countries/v5?response_fields=names.common,capitals,region,population"
params = {"fields": "name,capital,region,population"}

try:
    response = requests.get(url, params=params,headers={'Authorization': f'Bearer {API_KEY}'})
    response.raise_for_status()
    restcountry_data = response.json()["data"]["objects"]
except requests.exceptions.RequestException as e:
        print(f"Error fetching data: {e}")
        exit()

cleaned = []

for country in restcountry_data:
    cleaned.append({
        "name": country["names"]["common"],
        "capital": country["capitals"][0]["name"] if country.get("capitals") else "N/A",
        "region": country["region"],
        "population": country["population"]
    })

def search_name(data, search_term):
    namedlist = []
    for country in data:
        if search_term.strip().lower() in country["name"].strip().lower():
            namedlist.append(country)

    if len(namedlist) == 0:
            print("Unfortunately, That country name is not in the database, try a different name.")

    return namedlist

def filter_region(data, search_term):
    regionlist = []
    for country in data:
         if search_term.strip().lower() in country["region"].strip().lower():
            regionlist.append(country)

    print(f"\n{'Country':<20} {'Capital':<20} {'Region':<20} {'Population':>15}")
    print("-" * 76)
    sorted_countries = sorted(regionlist, key=lambda country: country["population"], reverse=True)
    for country in sorted_countries:
        print(f"{country['name']:<20} {country['capital']:<20} {country['region']:<20} {country['population']:>15,}")

while True:
    print("=== Country Explorer ===\n1.        Search by name\n2.      Filter by region\n3.                  Quit")
    user_choice = int(input("Choose an option  (1-3): "))

    if user_choice == 1:
        country_name = input("What country would you like to look up?: ").strip().lower()
        name_search = search_name(cleaned, country_name)
        for country in name_search:
                print(f"{country['name']} - Capital: {country['capital']} | Region: {country['region']} | Population: {country['population']}")
    elif user_choice == 2:
        region = input("What region would you like to look into?: ").strip().lower()
        region_filer = filter_region(cleaned, region)
    elif user_choice == 3:
        quit()
    else:
        print("That is an invalid entry, please try again")