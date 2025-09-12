
# Conversational Concierge – Project Report

## 1. Problem Approach

The goal was to build a **smart conversational agent** for a Napa Valley wine business that could:

* Answer questions about the business from a predefined knowledge base (FAQ).
* Provide real-time updates like weather.
* Perform web searches to retrieve the latest relevant information.

The key requirements were **accuracy, speed, flexibility**, and optional integration with a simple UI.

**Initial approach:**

1. Use **Python** as the programming language.
2. Create a **virtual environment** for dependency management.
3. Use **LangGraph** (preferred) to build the agent.
4. Create small, modular **tools** for web search and weather retrieval.
5. Implement **FastAPI** to expose the agent as an HTTP API.
6. Optionally, create a **Streamlit UI** for interactive user input.

---

## 2. Solution Implementation

### a. Project Setup

* Created a **virtual environment** and installed required packages (`LangGraph`, `LangChain`, `FastAPI`, `requests`, `python-dotenv`, `streamlit`).
* Added `.env` file to store API keys for:

  * OpenAI (LLM)
  * SerpAPI (web search)
  * OpenWeatherMap (weather)

### b. Knowledge Base

* Created `faq.md` containing **domain-specific knowledge** about wines, tasting, and shipping policies.
* Seeded the agent with this file to answer business-related questions without hitting external APIs.

### c. Tools

* **Web Search**: `web_search(query)` uses SerpAPI to retrieve relevant links and snippets.
* **Weather**: `get_weather(city)` uses OpenWeatherMap API for current weather information.

### d. Agent Creation

* Used `create_react_agent` from **LangGraph** to:

  * Read from the FAQ.
  * Call tools for real-time info (weather, web search).
  * Respond in a natural, conversational way.
* Exposed the agent through **FastAPI** at `/agent/query`.

### e. User Interface

* Built a simple **Streamlit UI** at `app/ui.py`:

  * Input box for user questions.
  * Displays the agent's response.
  * Supports all types of queries: business info, weather, and web search.

---

## 3. Challenges and Solutions

| Challenge                                                            | Solution                                                                                                             |
| -------------------------------------------------------------------- | -------------------------------------------------------------------------------------------------------------------- |
| **Dynamic queries** combining business info, weather, and web search | Implemented LangGraph agent with ReAct pattern to call the correct tool depending on the query.                      |
| **API key management**                                               | Used `.env` and `python-dotenv` to load keys securely without committing them to Git.                                |
| **Web search limited responses**                                     | Adjusted `num_results` in SerpAPI and parsed multiple organic results to provide more content.                       |
| **FastAPI and Streamlit integration**                                | Ensured FastAPI server runs on port 8001 and Streamlit on 8501; added clear instructions in README for running both. |
| **Errors due to missing imports or keys**                            | Added environment checks and explicit imports; tested tools independently before integrating.                        |

---

## 4. Improvements / Future Experiments

1. **Add NER (Named Entity Recognition)**

   * Extract locations, wine types, and dates dynamically to improve context-specific responses (e.g., “weather in Napa” vs. “weather in San Francisco”).

2. **Conversation memory**

   * Track user interactions for follow-up questions, like a persistent chat history.

3. **Enhanced web search parsing**

   * Summarize top search results using LLM instead of returning raw snippets.

4. **Deployment improvements**

   * Containerize with Docker for easy deployment.
   * Use a cloud server for continuous availability.

5. **Expanded knowledge base**

   * Include detailed wine descriptions, pairing suggestions, and reviews for richer answers.

6. **UI enhancements**

   * Interactive elements like clickable links, images of wines, and a history sidebar.

---

**Conclusion:**

The project successfully built a **flexible, dynamic conversational agent** that integrates business knowledge with real-time information. While the basic version works well for demo purposes, the above improvements could make it a production-ready smart concierge.
