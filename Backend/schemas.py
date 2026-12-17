from pydantic import BaseModel, Field


class FoodItem(BaseModel):
    name: str = Field(description="Name of the food, e.g. 'white rice'")
    grams: int = Field(description="Estimated portion weight in grams")
    kcal: int = Field(description="Estimated calories for this portion")
    protein_g: float
    carbs_g: float
    fat_g: float


class MealAnalysis(BaseModel):
    items: list[FoodItem]
    total_kcal: int
    confidence: str = Field(description="'low', 'medium' or 'high'")