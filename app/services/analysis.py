import google.generativeai as genai
from app.core.config import settings
import logging

logger = logging.getLogger(__name__)

# Configure Gemini
genai.configure(api_key=settings.GEMINI_API_KEY)

def analyze_sector(sector: str, market_data: str) -> str:
    """
    Analyzes the provided market data using Google Gemini to generate a structured report.
    """
    logger.info(f"Analyzing sector: {sector}")
    
    # List of models to try in order of preference
    models_to_try = [
        'gemini-2.0-flash',
        'gemini-flash-latest',
        'gemini-pro-latest'
    ]

    prompt = f"""
    You are an expert market analyst specializing in the Indian market.
    
    Task: Analyze the following market data snippets for the '{sector}' sector in India and produce a comprehensive, structured investment and trade opportunity report.
    
    Market Data:
    {market_data}
    
    Requirements:
    1. CRITICAL: Format the output as a clean, properly formatted Markdown report.
    2. Include the following sections:
       - **Executive Summary**: Brief overview of the current state.
       - **Key Trends**: What is happening right now?
       - **Trade Opportunities**: Specific areas for investment or trade.
       - **Risks & Challenges**: Potential pitfalls.
       - **Future Outlook**: Predictions for the near term.
    3. Be professional, objective, and insight-driven.
    4. If the market data is insufficient, state that clearly but try to provide general known insights about the sector in India as well.
    5. Ensure all headings, lists, and emphasis are using standard Markdown syntax.
    """

    for model_name in models_to_try:
        try:
            logger.info(f"Attempting to generate analysis with model: {model_name}")
            model = genai.GenerativeModel(model_name)
            response = model.generate_content(prompt)
            
            if response.text:
                logger.info(f"Successfully generated analysis with {model_name}")
                cleaned_text = response.text.replace("```markdown", "").replace("```", "").strip()
                return cleaned_text
                
        except Exception as e:
            logger.warning(f"Failed to generate with {model_name}: {e}")
            continue
            
    # If all models fail
    error_msg = "Failed to generate analysis with all available models."
    logger.error(error_msg)
    return f"Error: {error_msg} Please try again later."
