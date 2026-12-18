from fastapi import FastAPI, UploadFile, File, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from google.genai import errors
from pydantic import ValidationError

from schemas import MealAnalysis
from services.ai_connect import analyze_food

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
async def analyze_meal(image: UploadFile = File(...)):
    if image.content_type not in ALLOWED_TYPES:
        raise HTTPException(400, "Unsupported image type")

    data = await image.read()
    if len(data) > MAX_BYTES:
        raise HTTPException(413, "Image too large")

    try:
        return await analyze_food(data, image.content_type)
    except errors.APIError as e:
        if e.code == 429:
            raise HTTPException(429, "Daily AI limit reached, try again later")
        raise HTTPException(502, "AI service error")
    except ValidationError:
        raise HTTPException(502, "AI returned an unexpected format")