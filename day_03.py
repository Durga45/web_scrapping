import json
import requests
from bs4 import BeautifulSoup
from urllib.parse import urljoin

baseurl = "https://books.toscrape.com/"
startPage = "catalogue/page-1.html"  # fixed typo
outputPage = "books_data.json"
targetCount = 70

def scrapePage(url):
    try:
        response = requests.get(url, timeout=10)
        response.raise_for_status()
    except requests.RequestException as e:
        print(f"Failed to fetch URL: {url} -> {e}")
        return [], None

    soup = BeautifulSoup(response.text, "html.parser")
    books = []

    for article in soup.select("article.product_pod"):
        titletag = article.select_one("h3 > a")
        title = titletag.get("title")
        price = article.select_one("p.price_color").text.strip()
        books.append({"title": title, "price": price})

    nextLink = soup.select_one("li.next > a")
    nextUrl = urljoin(url, nextLink.get("href")) if nextLink else None

    return books, nextUrl

def main():
    collected = []
    currentUrl = urljoin(baseurl, startPage)

    while len(collected) < targetCount and currentUrl:
        print(f"Scraping: {currentUrl}")
        books, nextUrl = scrapePage(currentUrl)
        collected.extend(books)
        currentUrl = nextUrl

    collected = collected[:targetCount]
    print(f"Scraped {len(collected)} books")

    with open(outputPage, "w", encoding="utf-8") as f:
        json.dump(collected, f, indent=2)

    print(f"Data saved to {outputPage}")

if __name__ == "__main__":
    main()
