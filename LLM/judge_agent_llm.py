import os
from dotenv import load_dotenv
from crewai import LLM
load_dotenv()


judge_agent_llm = LLM(
    model='gemini/gemini-2.5-flash',
    api_key=os.getenv("GOOGLE_API_KEY_4"),
    temperature=0.1

)