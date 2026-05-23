from langchain_community.tools import DuckDuckGoSearchResults
from crewai.tools import tool
import time

search_query = DuckDuckGoSearchResults(
    num_results=1
)

@tool
def search_tool(query: str):
    """Search the internet for legal information"""

    time.sleep(2)

    try:
        results = search_query.run(query)

        
        return str(results)[:200]

    except Exception as e:
        return f"Search failed: {str(e)}"