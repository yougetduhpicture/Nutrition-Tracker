import os
from dotenv import load_dotenv
from google import genai
from google.genai import types

from schemas import MealAnalysis

load_dotenv()

client = genai.Client(api_key=os.environ["GEMINI_API_KEY"])
MODEL = os.getenv("GEMINI_MODEL", "gemini-2.5-flash")

PROMPT = """You are a nutritionist. Identify every food item in this photo.
For each item, estimate the portion weight in grams, calories and macros.
If the photo contains no food, return an empty items list and total_kcal 0."""


async def analyze_food(image_bytes: bytes, mime_type: str) -> MealAnalysis:
    response = await client.aio.models.generate_content(
        model=MODEL,
        contents=[
            types.Part.from_bytes(data=image_bytes, mime_type=mime_type),
            PROMPT,
        ],
        config=types.GenerateContentConfig(
            response_mime_type="application/json",
            thinking_config=types.ThinkingConfig(thinking_budget=0),
            response_schema=MealAnalysis,
        ),
    )
    return MealAnalysis.model_validate_json(response.text)