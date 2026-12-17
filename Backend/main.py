from fastapi import FastAPI, UploadFile, File, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from google.genai import errors
from pydantic import ValidationError

from schemas import MealAnalysis
from services.vision import analyze_food

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],
    allow_methods=["POST"],
    allow_headers=["*"],
)

ALLOWED_TYPES = {"image/jpeg", "image/png", "image/webp"}
MAX_BYTES = 5 * 1024 * 1024


@app.post("/api/meals/analyze", response_model=MealAnalysis)
async def analyze_meal(photo: UploadFile = File(...)):
    if photo.content_type not in ALLOWED_TYPES:
        raise HTTPException(400, "Unsupported image type")

    data = await photo.read()
    if len(data) > MAX_BYTES:
        raise HTTPException(413, "Image too large")

    try:
        return await analyze_food(data, photo.content_type)
    except errors.APIError as e:
        if e.code == 429:
            raise HTTPException(429, "Daily AI limit reached, try again later")
        raise HTTPException(502, "AI service error")
    except ValidationError:
        raise HTTPException(502, "AI returned an unexpected format")# main.py
import base64
from fastapi import FastAPI, UploadFile, File, HTTPException
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],  # your Vite dev server
    allow_methods=["POST"],
    allow_headers=["*"],
)

ALLOWED_TYPES = {"image/jpeg", "image/png", "image/webp"}
MAX_BYTES = 5 * 1024 * 1024  # 5 MB


@app.post("/api/meals/analyze")
async def analyze_meal(photo: UploadFile = File(...)):
    if photo.content_type not in ALLOWED_TYPES:
        raise HTTPException(400, "Unsupported image type")

    data = await photo.read()
    if len(data) > MAX_BYTES:
        raise HTTPException(413, "Image too large")

    image_b64 = base64.b64encode(data).decode()

    # TODO: send image_b64 to the vision model here
    # result = await analyze_with_ai(image_b64, photo.content_type)

    return {"filename": photo.filename, "size": len(data)}