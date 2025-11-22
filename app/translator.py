# app/translator.py
from transformers import pipeline
from typing import Optional

class TranslationService:
    """
    Small wrapper around the transformers pipeline for en->de translation.
    Lazy-loads the pipeline on first use to avoid heavy startup cost if not needed.
    """
    def __init__(self, model_name: str = "Helsinki-NLP/opus-mt-en-de"):
        self.model_name = model_name
        self._pipe: Optional[pipeline] = None

    def _ensure_loaded(self):
        if self._pipe is None:
            # load the translation pipeline (this will download model the first time)
            self._pipe = pipeline("translation", model=self.model_name)

    def translate(self, text: str) -> str:
        """Translate English text to German and return the translated string."""
        if not isinstance(text, str):
            raise ValueError("text must be a string")
        self._ensure_loaded()
        outputs = self._pipe(text, max_length=512)
        # pipeline returns a list of dicts like [{"translation_text": "..."}]
        return outputs[0]["translation_text"]
