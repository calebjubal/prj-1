from fastapi import APIRouter
from models.sentence_model import SentenceInput, CleanedOutput
from functions.text_cleaner import clean_and_tokenize

router = APIRouter(prefix="/api", tags=["Text Processing"])

@router.post("/remove_stopwords", response_model=CleanedOutput)
def remove_stopwords(data: SentenceInput):
    tokens = clean_and_tokenize(data.text)
    return CleanedOutput(original=data.text, tokens=tokens)
