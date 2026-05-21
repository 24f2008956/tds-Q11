from fastapi import FastAPI
from pydantic import BaseModel
from typing import List

from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()

# CORS FIX
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

class SentimentRequest(BaseModel):
    sentences: List[str]

def predict_sentiment(text: str) -> str:
    text = text.lower()

    happy_words = [
        "love", "great", "good", "awesome",
        "happy", "excellent", "amazing"
    ]

    sad_words = [
        "bad", "terrible", "sad", "hate",
        "worst", "awful", "poor"
    ]

    if any(word in text for word in happy_words):
        return "happy"

    if any(word in text for word in sad_words):
        return "sad"

    return "neutral"

@app.get("/")
async def root():
    return {"message": "API running"}

@app.post("/sentiment")
async def sentiment(data: SentimentRequest):

    results = []

    for sentence in data.sentences:
        results.append({
            "sentence": sentence,
            "sentiment": predict_sentiment(sentence)
        })

    return {"results": results}