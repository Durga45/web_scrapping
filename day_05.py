import os
import requests
from bs4 import BeautifulSoup
from urllib.parse import urljoin
import re
import wget

baseurl="https://books.toscrape.com/"
imagedir="images"

def sanitizeFileName(title):
    return re.sub(r'[^\w\-_.]','',title).replace(" ","_")


def download_image(imgUrl,filename):
    try:
        response=requests.get(imgUrl,stream=True,timeout=10)
        response.raise_for_status()
        with open(filename,'wb')as f:
            for chunk in response.iter_content(1024):
                f.write(chunk)
    except Exception as e:
        print(f"Failed to download {filename} -{e}")

def scrapeAndDownloadImages():
    url=baseurl
    response=requests.get(url)
    soup=BeautifulSoup(response.text,"html.parser")
    books=soup.select("article.product_pod")[:10]

    if not os.path.exists(imagedir):
        os.makedirs(imagedir)
    
    for book in books:
        title=book.h3.a['title']
        relativeimageurl=book.find("img")["src"]
        img_Url=urljoin(baseurl,relativeimageurl)
        print(f"url-{img_Url}")

        filename=sanitizeFileName(title)+ ".jpg"
        filepath=os.path.join(imagedir,filename)
        print(f"filepath -{filepath}")

        print(f"downloading : {title}")
        # download_image(img_Url,filepath)
        wget.download(img_Url,filepath)
    print("all 10 books cover downloaded to images/")

if __name__=="__main__":
    scrapeAndDownloadImages()