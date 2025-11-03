# spaCy-text-cleaning-api

[![FastAPI](https://img.shields.io/badge/FastAPI-0.110%2B-009688?logo=fastapi)](https://fastapi.tiangolo.com/)
[![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?logo=python&logoColor=white)](https://www.python.org/)
[![spaCy](https://img.shields.io/badge/spaCy-en__core__web__sm-09A3D5?logo=spacy)](https://spacy.io/)

`#fastapi` `#spacy` `#nlp` `#text-cleaning`

## Overview

This project exposes a minimal FastAPI service that cleans and tokenizes English sentences with spaCy. The API lowers the barrier for downstream services that need consistent preprocessing by wrapping a reusable text-cleaning pipeline behind a single endpoint.

## Features

- Removes punctuation, stop words, and extraneous whitespace from free-form text.
- Returns both the original sentence and the filtered token list for traceability.
- Loads the `en_core_web_sm` spaCy model once at startup for efficient reuse.
- Organized into routers, models, and reusable functions for simple extension.

## Architecture

```
app.py                  # FastAPI application bootstrap
functions/text_cleaner.py  # spaCy-powered text cleaning utility
models/sentence_model.py   # Pydantic request/response schemas
routers/text_router.py     # API routes for text processing
```

## Quickstart

1. Clone the repository and create a virtual environment.
	 ```powershell
	 git clone <repo-url>
	 cd prj-1
	 python -m venv .venv
	 .\.venv\Scripts\Activate.ps1
	 ```
2. Install dependencies and download the spaCy model.
	 ```powershell
	 pip install fastapi uvicorn spacy
	 python -m spacy download en_core_web_sm
	 ```
3. Start the API server.
	 ```powershell
	 uvicorn app:app --reload
	 ```
4. Open the interactive docs at http://127.0.0.1:8000/docs.

## API

- **POST** `/api/remove_stopwords`
	- **Body** (`application/json`):
		```json
		{
			"text": "The quick brown fox jumps over the lazy dog!"
		}
		```
	- **Response** (`200 OK`):
		```json
		{
			"original": "The quick brown fox jumps over the lazy dog!",
			"tokens": ["quick", "brown", "fox", "jumps", "lazy", "dog"]
		}
		```

## Development Notes

- The spaCy model loads at import time. If you change models, update `functions/text_cleaner.py` accordingly.
- Adjust stop-word behavior by toggling `token.is_stop` or extending spaCy's vocabulary.
- Add more endpoints by creating new routers under `routers/` and registering them in `app.py`.

## Testing Ideas

- Add unit tests for edge cases (empty strings, punctuation-only inputs, mixed languages).
- Consider contract tests for the FastAPI router using `TestClient` from `fastapi`.

## License

Specify your preferred license in this section to clarify usage rights.
