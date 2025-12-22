import httpx

async def search_market_news(sector: str) -> str:
    query = f"{sector} sector India market news"
    url = "https://duckduckgo.com/?q=" + query + "&ia=web"

    async with httpx.AsyncClient(timeout=10) as client:
        response = await client.get(url)

    return f"Recent market trends and news related to {sector} sector in India."