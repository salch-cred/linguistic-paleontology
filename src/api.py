from fastapi import FastAPI
from pydantic import BaseModel
from typing import List
from src.fossil_analysis import calculate_extinction_prob

app = FastAPI(title="Linguistic Paleontology API")

class WordFrequency(BaseModel):
    frequencies: List[float]

@app.post("/analyze")
def analyze(data: WordFrequency):
    prob = calculate_extinction_prob(data.frequencies)
    return {"extinction_probability": float(prob)}
