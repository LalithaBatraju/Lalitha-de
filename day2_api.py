import requests

response = requests.get("https://randomuser.me/api/")
data = response.json()
person = data["results"][0]
print("Name:", person["name"]["first"], person["name"]["last"])
print("Email:", person["email"])
print("City:", person["location"]["city"])