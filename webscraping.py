import requests
from bs4 import BeautifulSoup

def get_cnn_headlines():
    url = "https://edition.cnn.com/"
    headers = {"User-Agent": "Mozilla/5.0"}
    
    res = requests.get(url, headers=headers)
    soup = BeautifulSoup(res.text, "html.parser")
    
    headlines = []
    
    for item in soup.select("span.container__headline-text"):
        text = item.get_text(strip=True)
        if text:
            headlines.append(text)
    
    return headlines

if __name__ =="__main__()":
    for news in get_cnn_headlines():
        print(news)