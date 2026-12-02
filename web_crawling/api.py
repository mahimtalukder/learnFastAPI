from fastapi import FastAPI
import requests
from bs4 import BeautifulSoup

app = FastAPI()

@app.get("/news")
def get_news():
    url = "https://mffoodmart.com/shop/"

    response = requests.get(url)

    soup = BeautifulSoup(response.text, "html.parser")

    title = []

    for item in soup.find_all("h3", class_="wd-entities-title"):
        title.append(item.text)

    return {
        "news": title
    }