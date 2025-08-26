import requests
import os
import csv
from datetime import datetime
import matplotlib.pyplot as plt
import schedule
import time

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

def job():
    print("fetching data hourly...")
    crypData=fetchcryptodata()
    saveToCsv(crypData)
schedule.every().hour.at(":00").do(job)

while True:
    schedule.run_pending()
    time.sleep()





