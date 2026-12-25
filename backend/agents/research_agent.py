import os
from pathlib import Path
from dotenv import load_dotenv
from tavily import TavilyClient

# Load environment variables from project root
BASE_DIR = Path(__file__).resolve().parents[2]
load_dotenv(BASE_DIR / ".env")


class ResearchAgent:

    def __init__(self):
        api_key = os.getenv("TAVILY_API_KEY")

        if not api_key:
            raise ValueError("Tavily API key is missing!")

        self.tavily = TavilyClient(api_key=api_key)

    def research(self, topic, max_results=5):

        print(f"\nResearching topic: {topic}")
        print("Searching the web...\n")

        try:
            response = self.tavily.search(
                query=topic,
                max_results=max_results,
                search_depth="basic"
            )

            research_results = []

            for result in response.get("results", []):

                research_results.append({
                    "title": result.get("title", ""),
                    "url": result.get("url", ""),
                    "content": result.get("content", ""),
                    "score": result.get("score", 0)
                })

            return research_results

        except Exception as error:
            print(f"Research error: {error}")
            return []


# Test the Research Agent
if __name__ == "__main__":

    agent = ResearchAgent()

    results = agent.research(
        topic="Latest developments in Generative AI in 2026",
        max_results=5
    )

    print("\n========== RESEARCH RESULTS ==========\n")

    for index, result in enumerate(results, start=1):

        print(f"Result {index}")
        print("Title:", result["title"])
        print("URL:", result["url"])
        print("Content:", result["content"][:400])
        print("-" * 60)