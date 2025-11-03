from fastapi import FastAPI
from fastapi.responses import HTMLResponse
from pathlib import Path
from routers import text_router

app = FastAPI(
    title="spaCy Text Cleaning API",
    description="An API for text preprocessing using spaCy with modular architecture",
    version="1.0.0"
)

# Include text processing router
app.include_router(text_router.router)


@app.get("/", response_class=HTMLResponse)
def root():
        """Serve the landing page from index.html with embedded Swagger UI and spaCy info."""
        index_path = Path(__file__).parent / "index.html"
        if index_path.exists():
                return index_path.read_text(encoding="utf-8")
        # Fallback minimal page if index.html isn't available
        return "<html><body><h1>spaCy Text Cleaning API</h1><p>index.html not found.</p></body></html>"
