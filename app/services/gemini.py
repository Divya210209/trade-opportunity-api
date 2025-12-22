import google.generativeai as genai
from app.config import GEMINI_API_KEY

genai.configure(api_key=GEMINI_API_KEY)

async def analyze_with_gemini(sector: str, market_data: str) -> str:
    model = genai.GenerativeModel("gemini-pro")

    prompt = f"""
Analyze the Indian {sector} sector using the information below.
Provide:
- Market overview
- Key trends
- Trade opportunities
- Risks
- Short-term outlook

Market data:
{market_data}
"""

    response = model.generate_content(prompt)
    return response.text