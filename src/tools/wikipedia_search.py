from langchain.tools import tool
import wikipedia


# Configure Wikipedia in English
wikipedia.set_lang("en")


@tool
def search_wikipedia(query: str) -> str:
    """
    Search for information on Wikipedia about a topic.
    Use it to get encyclopedic information about people,
    places, concepts, historical events, etc.
    
    Args:
        query: The topic to search. Example: "Albert Einstein"
    
    Returns:
        A summary of the Wikipedia article.
    """
    try:
        # Search the term on Wikipedia
        # This returns a list of related article titles
        search_results = wikipedia.search(query, results=3)
        
        if not search_results:
            return f"No information found about: {query}"
        
        # Try to get the summary of the first result
        try:
            # Get the summary (first paragraphs of the article)
            summary = wikipedia.summary(
                search_results[0],  # First result
                sentences=5,         # Limit to 5 sentences
                auto_suggest=True    # Auto-correct spelling errors
            )
            
            return f"📚 **{search_results[0]}**\n\n{summary}"
            
        except wikipedia.DisambiguationError as e:
            # If there's ambiguity (multiple articles with the same name)
            options = e.options[:5]  # First 5 options
            return (
                f"The term '{query}' is ambiguous. "
                f"Did you mean one of these?\n"
                f"- " + "\n- ".join(options)
            )
            
    except wikipedia.PageError:
        return f"No exact article found for: {query}"
    except Exception as e:
        return f"Error searching Wikipedia: {str(e)}"


# TEST CODE
if __name__ == "__main__":
    print("=" * 50)
    print("WIKIPEDIA TEST")
    print("=" * 50)
    
    # Test some searches
    queries = [
        "Albert Einstein",
        "Artificial Intelligence",
        "Python programming language"
    ]
    
    for query in queries:
        print(f"\n🔍 Searching: {query}")
        print("-" * 40)
        result = search_wikipedia.invoke(query)
        print(result[:500] + "..." if len(result) > 500 else result)
    
    print("\n✅ Test completed!")
