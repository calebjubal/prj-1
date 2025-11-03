from pydantic import BaseModel, Field
from typing import List

class SentenceInput(BaseModel):
    text: str = Field(..., example="The quick brown fox jumps over the lazy dog!")

class CleanedOutput(BaseModel):
    original: str
    tokens: List[str]
    """Model representing the cleaned output with original text and token list."""