from duckduckgo_search import DDGS
import logging

logger = logging.getLogger(__name__)

def get_market_data(sector: str) -> str:
    """
    Searches for latest market trends and trade opportunities for a specific sector in India.
    Aggregates search results into a single string context.
    """
    logger.info(f"Fetching market data for sector: {sector}")
    query = f"latest trade opportunities market trends {sector} sector India investment news"
    
    results_text = ""
    try:
        with DDGS() as ddgs:
            # Get top 10 results
            results = list(ddgs.text(query, region='in-en', safesearch='off', max_results=10))
            
            if not results:
                return f"No recent market data found for {sector} in India."

            for i, r in enumerate(results):
                results_text += f"Source {i+1}: {r.get('title', 'No Title')}\n"
                results_text += f"Summary: {r.get('body', 'No Content')}\n"
                results_text += f"URL: {r.get('href', 'No URL')}\n\n"
                
    except Exception as e:
        logger.error(f"Error fetching data from DuckDuckGo: {e}")
        return f"Error retrieving market data: {str(e)}"

    return results_text
