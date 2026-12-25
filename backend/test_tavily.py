import os
from dotenv import load_dotenv
from tavily import TavilyClient

# Load environment variables
load_dotenv()

api_key = os.getenv("TAVILY_API_KEY")

if not api_key:
    raise ValueError("Tavily API key is missing!")

# Connect to Tavily
tavily = TavilyClient(api_key=api_key)

# Search the web
response = tavily.search(
    query="Latest developments in Artificial Intelligence 2026",
    max_results=3
)

print("\nTavily Search Results:\n")

for result in response["results"]:
    print("Title:", result["title"])
    print("URL:", result["url"])
    print("Content:", result["content"][:300])
    print("-" * 60)