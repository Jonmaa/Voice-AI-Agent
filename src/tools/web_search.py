from langchain.tools import tool
from ddgs import DDGS


@tool
def web_search(query: str) -> str:
    """
    Search for information on the internet using DuckDuckGo.
    Use it when you need current information or data you don't know.
    
    Args:
        query: The search query. Example: "AI news 2024"
    
    Returns:
        Search results as text.
    """
    try:
        # Create DuckDuckGo client (new ddgs package)
        ddgs = DDGS()
        # Search and get the first 5 results
        results = list(ddgs.text(query, max_results=5))
        
        if not results:
            return f"No results found for: {query}"
        
        # Format the results
        formatted_results = []
        for i, result in enumerate(results, 1):
            title = result.get('title', 'No title')
            body = result.get('body', 'No description')
            url = result.get('href', '')
            
            formatted_results.append(
                f"{i}. **{title}**\n"
                f"   {body}\n"
                f"   URL: {url}"
            )
        
        return f"Results for '{query}':\n\n" + "\n\n".join(formatted_results)
        
    except Exception as e:
        return f"Error searching: {str(e)}"


# TEST CODE
if __name__ == "__main__":
    print("=" * 50)
    print("WEB SEARCH TEST")
    print("=" * 50)
    
    # Test a search
    result = web_search.invoke("latest artificial intelligence news")
    print(result)
    
    print("\n✅ Test completed!")
