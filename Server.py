from fastapi import FastAPI, Query
from PIL import Image, ImageFile
import requests
from io import BytesIO
import os

# Allow large images
Image.MAX_IMAGE_PIXELS = None
ImageFile.LOAD_TRUNCATED_IMAGES = True

app = FastAPI()

# Your public bucket image URL
IMAGE_URL = "https://nbg1.your-objectstorage.com/script-game/NewPhoto.new.new.jpg"

# Load image once
response = requests.get(IMAGE_URL)
response.raise_for_status()
img = Image.open(BytesIO(response.content)).convert("RGB")

@app.get("/pixel")
def get_pixel(index: int = Query(...)):
    x = index % img.width
    y = index // img.width
    r, g, b = img.getpixel((x, y))
    return {"r": r, "g": g, "b": b}

if __name__ == "__main__":
    import uvicorn
    port = int(os.environ.get("PORT", 10000))  # Render sets PORT automatically
    uvicorn.run(app, host="0.0.0.0", port=port)