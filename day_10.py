import fitz

def readpdf(filepath):
    doc=fitz.open(filepath)
    all_text=""

    for pagenum in range(len(doc)):
        page=doc[pagenum]
        all_text+=page.get_text()
    
    doc.close()
    return all_text

if __name__=="__main__":
    filepath="test.pdf"
    try:
        content=readpdf(filepath)
        print("-"*30)
        print(content)
        print("-"*30)
    except Exception as e:
        print("Failed to read pdf, chnage that method")