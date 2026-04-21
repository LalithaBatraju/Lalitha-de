import requests
import csv
import os
from datetime import datetime

response = requests.get("https://api.coingecko.com/api/v3/simple/price?ids=bitcoin&vs_currencies=usd")
data = response.json()

price = data["bitcoin"]["usd"]
time_now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
file_exists = os.path.exists("bitcoin_prices.csv")

print(f"Bitcoin Price: ${price} at {time_now}")

with open("bitcoin_prices.csv", "a", newline="") as file:
    writer = csv.writer(file)
    if not file_exists:
        writer.writerow(["coin", "price_usd", "recorded at"])
    writer.writerow(["Bitcoin", price, time_now])


print("Saved to Bitcoin_prices.csv!")
