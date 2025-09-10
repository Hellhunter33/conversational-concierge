#!/bin/bash
set -e

# Create folders
mkdir -p app
touch app/__init__.py

# .gitignore
cat <<EOGIT > .gitignore
# Python
__pycache__/
*.pyc
*.pyo
*.pyd
*.db

# venv
venv/

# Environment variables
.env

# IDE
.vscode/
.idea/
EOGIT

# requirements.txt
cat <<EOREQ > requirements.txt
langgraph --pre
langchain
fastapi
uvicorn
python-dotenv
requests
openai
google-search-results
EOREQ

# .env.example
cat <<EOENV > .env.example
# Copy to .env and fill with your keys

OPENAI_API_KEY=sk-xxxx
SERPAPI_API_KEY=your-serpapi-key
OPENWEATHER_API_KEY=your-openweather-key
EOENV

# README.md
cat <<EOREAD > README.md
# Conversational Concierge

Smart conversational agent for a Napa Valley wine business.

## Features
- Answers questions from business FAQ
- Provides live web search (via SerpAPI)
- Provides real-time weather (via OpenWeatherMap)
- Built with Python, FastAPI, and LangGraph

## Setup
\`\`\`bash
git clone <your-repo-url>
cd conversational-concierge
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
cp .env.example .env   # then edit with your keys
\`\`\`

## Run
\`\`\`bash
uvicorn app.agent_app:app --reload --port 8001
\`\`\`

## Test
\`\`\`bash
curl -X POST http://127.0.0.1:8001/agent/query \\
  -H "Content-Type: application/json" \\
  -d '{"query":"What wines do you have?"}'
\`\`\`
EOREAD

# app/faq.md
cat <<EOFAQ > app/faq.md
# Napa Valley Wine Business - FAQ

Q: Where is your winery located?
A: We are located in Napa Valley, California. Address: 123 Vine Rd, Napa, CA.

Q: What varieties of wine do you produce?
A: We produce Cabernet Sauvignon, Chardonnay, Pinot Noir, and Rosé.

Q: How can I arrange a tasting?
A: Call us at +1-555-123-4567 or book online via our reservations page.

Q: Shipping policy
A: We ship to most US states; shipping fees vary.
EOFAQ

echo "✅ Project scaffold created. Next steps:"
echo "1. Create your venv: python3 -m venv venv && source venv/bin/activate"
echo "2. Install dependencies: pip install -r requirements.txt"
echo "3. Copy .env.example to .env and add your keys"
echo "4. Start coding in app/agent_app.py and app/tools.py"
