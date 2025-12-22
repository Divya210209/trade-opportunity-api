from fastapi import FastAPI, Depends, HTTPException,Request
from slowapi.errors import RateLimitExceeded
from slowapi.middleware import SlowAPIMiddleware

from app.auth import verify_api_key
from app.rate_limiter import limiter
from app.services.search import search_market_news
from app.services.gemini import analyze_with_gemini
from app.utils.markdown import generate_markdown

app = FastAPI(
    title="Trade Opportunities API",
    description="Analyzes Indian market sectors and returns trade insights",
    version="1.0"
)

app.state.limiter = limiter
app.add_middleware(SlowAPIMiddleware)

@app.exception_handler(RateLimitExceeded)
async def rate_limit_handler(request, exc):
    raise HTTPException(status_code=429, detail="Rate limit exceeded")

@app.get("/analyze/{sector}")
@limiter.limit("5/minute")
async def analyze_sector(
    request: Request,      # REQUIRED for SlowAPI
    sector: str,
    api_key: str = Depends(verify_api_key)
):
    if not sector.isalpha():
        raise HTTPException(status_code=400, detail="Invalid sector name")

    market_data = await search_market_news(sector)
    analysis = await analyze_with_gemini(sector, market_data)
    markdown_report = generate_markdown(sector, analysis)

    return {
        "sector": sector,
        "report_markdown": markdown_report
    }