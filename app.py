from fastapi import FastAPI
from routers import text_router

app = FastAPI(
    title="spaCy Text Cleaning API",
    description="An API for text preprocessing using spaCy with modular architecture",
    version="1.0.0"
)

# Include text processing router
app.include_router(text_router.router)
