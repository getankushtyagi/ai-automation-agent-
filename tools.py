# external tool like google search etc 

from langchain.tools import tool
from serpapi import GoogleSearch
import os


@tool
def search_tool(query: str) -> str:
    """Search Google for job listings and salary information. Use this when you need to find job postings or salary data."""
    params = {
        "q": query,
        "api_key": os.getenv('SERPAPI_API_KEY'),
        "engine": "google"
    }
    search = GoogleSearch(params)
    result = search.get_dict()
    
    jobs = []
    
    if "organic_results" in result:
        for r in result["organic_results"][:5]:
            jobs.append({
                "title": r.get("title"),
                "link": r.get("link"),
                "snippet": r.get("snippet")
            })
    
    if not jobs:
        return "No job results found for this query."
    
    # Format results as a string for the agent
    formatted_results = "\n\n".join([
        f"Title: {job['title']}\nLink: {job['link']}\nDescription: {job['snippet']}"
        for job in jobs
    ])
    
    return formatted_results