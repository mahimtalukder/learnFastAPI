from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from config import settings

app = FastAPI()

origin = {
    settings.env_origin
}

app.add_middleware(
    CORSMiddleware,
    allow_origins=origin, #allowed frontend
    allow_credentials=True,
    allow_methods=["*"], #GET PUT, POST, DELETE
    allow_headers=["*"]
)

@app.get("/")
def home():
    return {
        "message": "CORS Eable"
    }