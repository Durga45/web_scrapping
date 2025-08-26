import requests
import sqlite3
from datetime import datetime

apiurl = "https://api.coingecko.com/api/v3/coins/markets"
params = {
    'vs_currency': 'usd',
    'order': 'market_cap_desc',
    'per_page': 10,
    'page': 1,
    'sparkline': False
}

dbName = "crypto.db"

def fetchcryptodata():
    response = requests.get(apiurl, params=params)
    return response.json()

def createTable():
    conn = sqlite3.connect(dbName)
    cursor = conn.cursor()
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS crypto_prices (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            timestamp TEXT,
            coin TEXT,
            price REAL
        )
    ''')
    conn.commit()
    conn.close()

def savetodb(data):
    conn = sqlite3.connect(dbName)
    cursor = conn.cursor()
    timestamp = datetime.now().strftime("%Y-%m-%d %H-%M-%S")
    for coin in data:
        cursor.execute('''
            INSERT INTO crypto_prices (timestamp, coin, price)
            VALUES (?, ?, ?)
        ''', (timestamp, coin['id'], coin['current_price']))
    conn.commit()
    conn.close()
    print("price saved to database")

def searchCoin(coin_name):
    conn = sqlite3.connect(dbName)
    cursor = conn.cursor()
    cursor.execute('''
        SELECT timestamp, price FROM crypto_prices
        WHERE coin = ?
        ORDER BY timestamp DESC
        LIMIT 1
    ''', (coin_name,))
    result = cursor.fetchone()
    conn.close()
    print("result raw:", result)

def main():
    createTable()
    print("1.fetch and store crypto data")
    print("2. search latest price for a coin")
    choice = input("choose an option:").strip()
    if choice == '1':
        data = fetchcryptodata()
        savetodb(data)
    elif choice == '2':
        coinname = input("enter coin name:").strip().lower()
        searchCoin(coinname)
    else:
        print("invalid option..")

main()
