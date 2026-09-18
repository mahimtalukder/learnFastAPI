from fastapi import FastAPI, HTTPException, Depends
from jose import jwt, JWTError
from fastapi.security import OAuth2PasswordBearer, OAuth2PasswordRequestForm
from datetime import datetime, timezone, timedelta
import bcrypt

app = FastAPI()

#JWT Config
SECRET_KEY = "mysecret"
ALGORITHM = "HS256"
ACCESS_TOKEN_EXPIRE_MINUTES = 30


#oauth setup
oauth2_schema = OAuth2PasswordBearer(tokenUrl="login")

#hash password
def hash_password(password:str) -> str:
    pwd_bytes = password.encode('utf-8')
    salt = bcrypt.gensalt()
    return bcrypt.hashpw(pwd_bytes, salt).decode('utf-8')

#dummy user db
db= {
    "mahimtalukder": {
        "username": "mahimtalukder",
        "hashed_password": hash_password("1234")
    }
}


#verify password
def verify_password(plain_password: str, hashed_password: str):
    print(f"Plain Password: {plain_password} hashed_password: {hashed_password}")
    return bcrypt.checkpw(plain_password.encode('utf-8'), hashed_password.encode('utf-8'))
    

#Create Token
def create_token(data: dict):
    to_encode = data.copy()
    expire = datetime.now(timezone.utc) + timedelta(minutes=30)

    to_encode.update({
        "exp":expire
    })

    token = jwt.encode(to_encode, SECRET_KEY, algorithm=ALGORITHM)

    return token

#Login API(OAuth2 form)
@app.post("/login")
def login(form_data: OAuth2PasswordRequestForm = Depends()):
    user = db.get(form_data.username)
    print(user)
    if not user or not verify_password(form_data.password, user["hashed_password"]):
        raise HTTPException(
            status_code=400,
            detail="Invalid username or pssword"
        )

    access_token = create_token({
        "sub": form_data.username
    })

    return {
        "access_token": access_token,
        "token_type": "bearer"
    }



#token verify
def verify_token(token:str = Depends(oauth2_schema)):
    try: 
        payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])

        username: str = payload.get("sub")

        if username is None:
            raise HTTPException(
                status_code=401,
                detail="Invalid token or missing token"
            )
        return username
    except JWTError:
        raise HTTPException(
            status_code=401,
            detail="Invalid token"
        )

#Protected Route
@app.get("/protected")
def protected_route(username: str = Depends(verify_token)):
    return {
        "message": "Access granted",
        "username": username
    }

    

