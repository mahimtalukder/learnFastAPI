from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def home():
    return {
        "message": " Hollo World"
    }

@app.get("/add")
def add(a:int, b:int):
    return {
        "results": a + b
    }