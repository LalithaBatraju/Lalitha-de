import requests
import csv
import os
from datetime import datetime

coins = ["bitcoin", "ethereum", "dogecoin", "solana", "cardano"]

coins_string = ",".join(coins)
url = f"https://api.coingecko.com/api/v3/simple/price?ids={coins_string}&vs_currencies=usd"
print(f"Fetching URL: {url}")

response = requests.get(url)
data = response.json()

print(f"raw data: {data}")

file_exists = os.path.exists("crypto_prices.csv")

with open ("crypto_prices.csv", "a", newline ="") as file:
    writer = csv.writer(file)
    if not file_exists:
        writer.writerow(["Coin", "Price_usd", "Recorded at"])
    time_now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    for coin in coins:
        price = data[coin]["usd"]
        writer.writerow([coin, price, time_now])
        print(f"Saved {coin}: ${price}")
print("All coins saved to crypto_prices.csv!")