# app/agent_app.py
import os
from fastapi import FastAPI, Body
from pydantic import BaseModel
from dotenv import load_dotenv
from .tools import web_search, get_weather

load_dotenv()
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")  # Required if using an LLM later

# Load FAQ
FAQ_PATH = "app/faq.md"
with open(FAQ_PATH, "r") as f:
    FAQ_TEXT = f.read()

# FastAPI app
app = FastAPI(title="Napa Valley Conversational Concierge")

# Optional: predefined cities for weather detection
CITIES = ["Napa", "San Francisco", "Los Angeles", "Sacramento"]

def extract_city_from_query(query):
    """Simple city detection from query (keyword-based)"""
    for city in CITIES:
        if city.lower() in query.lower():
            return city
    return "Napa"  # default

@app.post("/agent/query")
async def query_agent(payload: dict = Body(...)):
    query = payload.get("query", "").strip()
    if not query:
        return {"answer": "No query provided."}

    answers = []

    # --- FAQ checks ---
    if "wine" in query.lower():
        answers.append("We produce Cabernet Sauvignon, Chardonnay, Pinot Noir, and Rosé.")
    if "location" in query.lower() or "winery" in query.lower():
        answers.append("We are located in Napa Valley, California. Address: 123 Vine Rd, Napa, CA.")
    if "tasting" in query.lower():
        answers.append("Call us at +1-555-123-4567 or book online via our reservations page.")
    if "shipping" in query.lower():
        answers.append("We ship to most US states; shipping fees vary.")

    # --- Weather check ---
    if "weather" in query.lower():
        city = extract_city_from_query(query)
        weather_info = get_weather(city)
        answers.append(weather_info)

    # --- Web search check ---
    if any(word in query.lower() for word in ["search", "news", "latest"]):
        search_results = web_search(query, num_results=5)
        answers.append(search_results)

    # --- Fallback ---
    if not answers:
        answers.append("I’m not sure, but I can search the web for you.")
        answers.append(web_search(query, num_results=5))

    # Combine all answers
    combined_answer = " | ".join(answers)
    return {"answer": combined_answer}
