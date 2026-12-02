from fastapi import FastAPI
import requests
from bs4 import BeautifulSoup

app = FastAPI()

@app.get("/news")
def get_news(page: int =1, limit:int = 5 ):
    url = "https://mffoodmart.com/shop/"

    response = requests.get(url)

    soup = BeautifulSoup(response.text, "html.parser")

    title = []

    for item in soup.find_all("h3", class_="wd-entities-title"):
        title.append(item.text)


    #pagination logic
    start = (page -1) * limit
    end = start + limit
    return {
        "page": page,
        "limit": limit,
        "total": len(title),
        "news": title[start:end]
    }