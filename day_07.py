import requests
import os
import csv
from datetime import datetime
import matplotlib.pyplot as plt

apiurl = "https://api.coingecko.com/api/v3/coins/markets"
params = {
    'vs_currency': 'usd',
    'order': 'market_cap_desc',
    'per_page': 10,
    'page': 1,
    'sparkline': False
}
csvfile = "cryptoprices.csv"

def fetchcryptodata():
    response = requests.get(apiurl, params=params)
    return response.json()

def saveToCsv(data):
    fileExists = os.path.isfile(csvfile)
    with open(csvfile, 'a', newline='') as f:
        writer = csv.writer(f)
        if not fileExists:
            writer.writerow(["timestamp", "coin", "price"])
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        for coin in data:
            writer.writerow([timestamp, coin["id"], coin["current_price"]])
    print("data saved to csv")

def plotgraph(coinid):
    times = []
    prices = []
    with open(csvfile, newline='') as f:
        reader = csv.DictReader(f)
        for row in reader:
            if row["coin"] == coinid:
                times.append(row["timestamp"])
                prices.append(float(row["price"]))
    if not times:
        print(f"no data found for {coinid}")
        return
    plt.figure(figsize=(10, 5))
    plt.plot(times, prices, marker='o')
    plt.title(f"{coinid.upper()} Price Over Time")
    plt.xlabel("Timestamp")
    plt.ylabel("Price (USD)")
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.grid()
    plt.show()

def main():
    print("fetching live crypto data....")
    cryptodata = fetchcryptodata()
    saveToCsv(cryptodata)
    print("-" * 30)
    for coin in cryptodata:
        print(f"{coin['id']} - ${coin['current_price']}")
    print("-" * 30)
    choice = input("enter the coin name to get graph: ").strip().lower()
    if choice:
        plotgraph(choice)

if __name__ == "__main__":
    main()
