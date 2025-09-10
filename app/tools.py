import os
import requests

from dotenv import load_dotenv

# Load .env
load_dotenv()

SERPAPI_KEY = os.getenv("SERPAPI_API_KEY")
OPENWEATHER_KEY = os.getenv("OPENWEATHER_API_KEY")
# Weather tool
def get_weather(city: str):
    api_key = os.getenv("OPENWEATHER_API_KEY")
    if not api_key:
        return "Weather API key not set."
    url = f"http://api.openweathermap.org/data/2.5/weather?q={city}&appid={api_key}&units=metric"
    resp = requests.get(url)
    if resp.status_code != 200:
        return f"Error: {resp.json().get('message', 'unknown error')}"
    data = resp.json()
    return f"Weather in {city}: {data['main']['temp']}°C, {data['weather'][0]['description']}"

# Web search tool (SerpAPI)
def web_search(query, num_results=5):
    """
    Wrapper around SerpAPI search.
    Returns a formatted string combining top search results.
    """
    if not SERPAPI_KEY:
        return "SERPAPI_KEY not set in .env"

    params = {
        "engine": "google",
        "q": query,
        "api_key": SERPAPI_KEY,
        "num": num_results
    }

    try:
        r = requests.get("https://serpapi.com/search.json", params=params, timeout=8)
        r.raise_for_status()
        data = r.json()
    except Exception as e:
        return f"Web search failed: {e}"

    results = []
    for item in data.get("organic_results", [])[:num_results]:
        title = item.get("title", "")
        link = item.get("link", "")
        snippet = item.get("snippet") or item.get("snippet_text") or ""
        results.append(f"{title}: {snippet} ({link})")

    if not results:
        return "No results found."

    # Join all snippets into a single string
    return " | ".join(results)
