import os
from dotenv import load_dotenv
from crewai import LLM
load_dotenv()


case_analyst_agent_llm = LLM(
    model='gemini/gemini-2.5-flash',
    api_key=os.getenv("GOOGLE_API_KEY_1"),
    temperature=0.1

)
