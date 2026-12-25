import os
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI

# Load API keys from .env
load_dotenv()

api_key = os.getenv("OPENROUTER_API_KEY")
model = os.getenv("OPENROUTER_MODEL")

if not api_key or not model:
    raise ValueError("OpenRouter API key or model is missing!")

# Connect to OpenRouter
llm = ChatOpenAI(
    model=model,
    api_key=api_key,
    base_url="https://openrouter.ai/api/v1",
    temperature=0.3
)

# Send a test message
response = llm.invoke("Hello! Introduce yourself in one sentence.")

print("\nAI Response:")
print(response.content)