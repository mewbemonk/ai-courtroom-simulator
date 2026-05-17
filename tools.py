from langchain_community.tools import DuckDuckGoSearchResults
from crewai.tools import tool


search_query = DuckDuckGoSearchResults()

@tool
def search_tool(query):
    """Search the internet for latest info"""
    return search_query.run(query)