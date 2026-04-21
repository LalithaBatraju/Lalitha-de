import requests
import sqlite3
from datetime import datetime

conn = sqlite3.connect("crypto.db")
cursor = conn.cursor()

print("Connected to database")

cursor.execute("""
               CREATE TABLE IF NOT EXISTS crypto_prices (
               id  INTEGER PRIMARY KEY AUTOINCREMENT,
               coin TEXT,
               price_usd REAL,
               recorded_at TEXT
               )
               """)
conn.commit()
print("Table Ready!!")

coins = ["bitcoin", "ethereum", "dogecoin"]
coins_string = ",".join(coins)
url = f"https://api.coingecko.com/api/v3/simple/price?ids={coins_string}&vs_currencies=usd"

response = requests.get(url)
data = response.json()

time_now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

for coin in coins:
    price = data[coin]["usd"]

    cursor.execute("""
                   INSERT INTO crypto_prices (coin, price_usd, recorded_at)
                   VALUES (?, ?, ?)
                   """, (coin, price, time_now))
    print(f"Inserted {coin}: ${price}")

conn.commit()
print("All data Saved to database")

print("\n Data in database:")
cursor.execute("SELECT * FROM crypto_prices")
rows = cursor.fetchall()

for row in rows:
    print(row)

print("\nQuery 1 - Latest Bitcoin Price:")
cursor.execute("""
               SELECT coin, price_usd, recorded_at
               FROM crypto_prices
               WHERE coin = 'bitcoin'
               ORDER BY recorded_at DESC
               LIMIT 1
               """)
print(cursor.fetchone())

print("\n Query 2 - Avg Price per coin:")
cursor.execute("""
               SELECT coin, ROUND(AVG(price_usd), 2) as avg_price FROM crypto_prices GROUP BY coin
               """)
for row in cursor.fetchall():
    print(row)

print("\n Query 3 - Total Records:")
cursor.execute("""
               SELECT COUNT(*) FROM crypto_prices
               """)
print("Total rows: ", cursor.fetchone()[0])

conn.close()