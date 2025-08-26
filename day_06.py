import requests
import os
import textwrap
from bs4 import BeautifulSoup
from PIL import Image,ImageDraw,ImageFont


baseurl="https://quotes.toscrape.com/"
outputdir="quotes"


def fetchQuotes():
    response=requests.get(baseurl)
    soup=BeautifulSoup(response.text,"html.parser")
    quotes=soup.select("div.quote")

    quote_data=[]

    for q in quotes[:5]:
        text=q.find("span",class_="text").text.strip("“”")
        author=q.find("small",class_="author").text

        quote_data.append((text,author))

    return quote_data

def create_Image(text,author,index):
    width,height=800,400
    background_color="#e4b227"
    textColor="#2C2A2A"

    image=Image.new("RGB",(width,height),background_color)
    draw=ImageDraw.Draw(image)

    font=ImageFont.load_default()
    authorFont=ImageFont.load_default()

    wrapped=textwrap.fill(text,width=60)
    authorText=f"-{author}"

    y_text=60
    draw.text((40, y_text),wrapped,font=font,fill=textColor)
    y_text+=wrapped.count("\n")*15+40
    draw.text((500,y_text),authorText,font=font,fill=textColor)

    #saveimage
    if not os.path.exists(outputdir):
        os.makedirs(outputdir)
    
    filename=os.path.join(outputdir,f"quote_{index+1}.png")
    image.save(filename)
    print(f"saved : {filename}")


def main():
    quotes=fetchQuotes()
    for index,(text,author) in enumerate(quotes):
        create_Image(text,author,index)

if __name__=="__main__":
    main()