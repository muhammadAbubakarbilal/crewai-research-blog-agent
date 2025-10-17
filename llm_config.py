from crewai import LLM
from dotenv import load_dotenv
import os

load_dotenv()

# Read the correct environment variable
gemini_api_key = os.getenv("GEMINI_API_KEY")

if not gemini_api_key:
    raise ValueError("Missing GEMINI_API_KEY in .env file")

# Define the LLM for CrewAI
gemini_llm = LLM(
    model="gemini/gemini-2.0-flash",
    api_key=gemini_api_key,
    temperature=0.7
)