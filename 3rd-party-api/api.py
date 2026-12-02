# import requests

# response = requests.get("https://jsonplaceholder.typicode.com/posts")

# deta = response.json()

# print(deta[:2])

from fastapi import FastAPI, HTTPException
import requests

app = FastAPI()

#GET ALL data
@app.get("/posts")
def get_posts():
    url = "https://jsonplaceholder.typicode.com/posts"

    response = requests.get(url)

    return response.json()

#GET one data
@app.get("/post/{id}")
def get_post(id: int):
    url = f"https://jsonplaceholder.typicode.com/posts/{id}"

    response = requests.get(url)

    if response.status_code != 200:
        raise HTTPException(status_code=404, detail="Data not found")

    return response.json()



