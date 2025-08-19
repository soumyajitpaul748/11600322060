from fastapi import FastAPI, HTTPException, status
from fastapi.responses import RedirectResponse
from fastapi.middleware.cors import CORSMiddleware

from models import URLRequest, URLResponse
from middleware import LoggingMiddleware
from utils import save_url, get_url

app = FastAPI()

# CORS Middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"], 
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Custom Logging Middleware
app.add_middleware(LoggingMiddleware)


@app.post("/shorten", response_model=URLResponse)
def shorten_url(request: URLRequest):
    shortcode, expiry = save_url(request.long_url, request.validity_minutes, request.custom_code)
    short_url = f"http://localhost:8000/{shortcode}"
    return URLResponse(short_url=short_url, expiry=str(expiry))


@app.get("/{shortcode}")
def redirect_url(shortcode: str):
    long_url, error = get_url(shortcode)
    if error:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=error)
    return RedirectResponse(long_url)









