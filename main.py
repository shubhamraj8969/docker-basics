# main.py
from fastapi import FastAPI
from pydantic import BaseModel
from app.translator import TranslationService
from typing import Union

app = FastAPI(title="Translator API")

class TranslateRequest(BaseModel):
    english: str   # keep "a" to match your requested format

translator = TranslationService()  # will lazy-load model on first /translate call


@app.post("/translate")
def translate_text(req: TranslateRequest):
    translation = translator.translate(req.english)
    return {"english": req.english, "german": translation}
