import requests
from bs4 import BeautifulSoup

url="https://en.wikipedia.org/wiki/Python_(programming_language)"

def getAllTheH2Headers(url):
    try:
        response=requests.get(url,timeout=10)
        response.raise_for_status()
    except requests.RequestException as e:
        print(f"failed to fetch page:\n {e}")
        return []
    soup=BeautifulSoup(response.text,"html.parser")
    h2Tags=soup.find_all("h2")
    print(h2Tags)
    headers=[]
    for tag in h2Tags:
        headertext=tag.get_text(strip=True)
        if headertext and headertext.lower() !="contents":
            headers.append(headertext)
    print(headers)

getAllTheH2Headers(url)