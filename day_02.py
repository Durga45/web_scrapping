import csv
import requests
from bs4 import BeautifulSoup

hnUrl="https://news.ycombinator.com/"
csvFile="hn_top20.csv"


def fetchTopPost():
    try:
        response=requests.get(hnUrl,timeout=10)
        response.raise_for_status()
    except requests.RequestException as e:
        print(f"Network error \n {e}")
        return []
    soup=BeautifulSoup(response.text,"html.parser")
    postlinks=soup.select("span.titleline >a")
    

    posts=[]
    for link in postlinks[:20]:
        title=link.text.strip()
        url=link.get("href").strip()
        # print(f"{title}\n{url}\n\n")
        posts.append({"title":title,"url":url})
    return posts

def saveToCsv(posts):
    if not posts:
        print("nothing to save ")
        return
    with open(csvFile,"w",newline="",encoding="utf-8")as f:
        writer=csv.DictWriter(f,fieldnames=["title","url"])
        writer.writeheader()
        writer.writerows(posts)
    print(f"saved to hackernews to {csvFile}")


def main():
    print("scrapping the hacker news portal...")
    posts=fetchTopPost()
    print("collected all data ...")
    saveToCsv(posts)

if __name__=="__main__":
    main()