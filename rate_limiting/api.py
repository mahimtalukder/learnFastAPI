from fastapi import FastAPI, Request
from slowapi import Limiter
from slowapi.util import get_remote_address
from slowapi.errors import RateLimitExceeded
from fastapi.responses import JSONResponse

app = FastAPI()

#Limiter configuration
limiter = Limiter(key_func=get_remote_address) #this will track every api request based on the remote address of the client making the request.
app.state.limiter = limiter

#Error Handle
@app.exception_handler(RateLimitExceeded)
def rate_limit_handler(request: Request, exc: RateLimitExceeded):
    return JSONResponse(
        status_code=429,
        content={"details": "Too many Requests."},
    )

#Rate limiter API
@app.get("/data")
@limiter.limit("5/minute") #this will limit the api request to 5 requests per minute.
def get_data(request: Request):
    return {
        "message": "Data retrieved successfully."
    }