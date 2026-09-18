from fastapi import FastAPI, UploadFile, File, HTTPException
from fastapi.staticfiles import StaticFiles
import os
import shutil #file and folder opataration

app = FastAPI()

#Setp 1: Ensure uploads folder exist or not
UPLOAD_DIR  = "uploads"

if not os.path.exists(UPLOAD_DIR):
    os.makedirs(UPLOAD_DIR)

# Setp 2: Static file set-up
#URL: http://127.0.0.1:8080/files/<file_name>
app.mount("/files", StaticFiles(directory=UPLOAD_DIR), name="files")

#setp 3: Upload file api
@app.post("/upload")
def upload_file(file: UploadFile= File(...)):
    filename = file.filename
    file_path = os.path.join(UPLOAD_DIR, filename)

    if not filename:
        raise HTTPException(
            status_code=400,
            detail="File not selected"
        )

    with open(file_path, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)

        return {
            "message": "File successfully uploaded",
            "fileNmae": filename,
            "file_url": f"http://127.0.0.1:8000/files/{filename}"
        }

#setp 4: Get file url api
@app.get("/get-files/{file_name}")
def get_file(file_name: str):
    file_path = os.path.join(UPLOAD_DIR, file_name)

    if not os.path.exists(file_path):
        raise HTTPException(
            status_code=404,
            detail="file not found"
        )

    return {
        "file_url": f"http://127.0.0.1:8000/files/{file_name}"
    }

@app.get("/")
def home():
    return {
        "message": "File uploaded api running"
    }
