from fastapi import FastAPI
import requests
from bs4 import BeautifulSoup
import time

app = FastAPI()

#cache stroage
cache_data = []
last_fetch = 0

@app.get("/news")
def get_news():
    global cache_data, last_fetch

    start = time.time()

    if time.time() - last_fetch > 60:
        print("Fatching Fresh data")
        url = "https://mffoodmart.com/shop/"

        response = requests.get(url)

        soup = BeautifulSoup(response.text, "html.parser")

        cache_data = [
            item.text for item in soup.find_all("h3", class_="wd-entities-title")
        ]

        last_fetch = time.time()
    else:
        print("Using cache data")

    end = time.time()
    time_taken = round(end-start, 4)

    print("Time taken: ", time_taken)

    return {
        "time_taken": time_taken,
        "data": cache_data
    }