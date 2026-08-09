import os
from dotenv import load_dotenv
from agents.product_search import ProductSearchAgent
from agents.price_comparison import PriceComparisonAgent
from agents.review_analysis import ReviewAnalysisAgent
from agents.recommendation import RecommendationAgent

# Load environment variables
load_dotenv()

def main():
    print("--- Agentic AI E-Commerce Assistant ---")
    
    # Check for keys
    if not os.getenv("SERPAPI_KEY"):
        print("Warning: SERPAPI_KEY not found in .env")
    if not os.getenv("HUGGINGFACE_TOKEN"):
        print("Warning: HUGGINGFACE_TOKEN not found in .env")
    if not os.getenv("GEMINI_API_KEY"):
        print("Warning: GEMINI_API_KEY not found in .env")

    query = input("Enter your shopping query (e.g., 'best noise cancelling headphones under $300'): ")
    
    print(f"\n[1] Product Search Agent working on: '{query}'...")
    search_agent = ProductSearchAgent()
    products = search_agent.search(query)
    
    if isinstance(products, dict) and "error" in products:
        print(f"Error in search: {products['error']}")
        return

    print(f"Found {len(products)} products.")

    print("\n[2] Price Comparison Agent analyzing...")
    price_agent = PriceComparisonAgent()
    price_analysis = price_agent.compare_prices(products)
    
    best_deal = price_analysis.get("lowest_price")
    if best_deal:
        print(f"Best price found: {best_deal.get('title')} at {best_deal.get('price')}")

    print("\n[3] Review Analysis Agent checking sentiment...")
    review_agent = ReviewAnalysisAgent()
    # Analyze the top result's title/snippet as a proxy for reviews since we don't have full review text
    sentiment_result = {}
    if products:
        top_product = products[0]
        text_to_analyze = f"{top_product.get('title')} {top_product.get('source')}"
        print(f"Analyzing sentiment for: {text_to_analyze}...")
        sentiment_result = review_agent.analyze_reviews(text_to_analyze)
        print(f"Sentiment result: {sentiment_result}")

    print("\n[4] Recommendation Agent synthesizing...")
    rec_agent = RecommendationAgent()
    final_recommendation = rec_agent.recommend(query, products, price_analysis, sentiment_result)
    
    print("\n" + "="*50)
    print("FINAL RECOMMENDATION")
    print("="*50)
    print(format_text(final_recommendation))

def format_text(text):

    import re
    
    # ANSI escape codes
    BOLD = '\033[1m'
    END = '\033[0m'
    
    # Remove emojis (simple range for common emojis)
    # This is a basic regex, might not catch everything but covers most
    text = re.sub(r'[^\x00-\x7F]+', '', text)
    
    # Replace **text** with ANSI bold
    text = re.sub(r'\*\*(.*?)\*\*', f'{BOLD}\\1{END}', text)
    
    # Replace *text* with just text (remove single asterisks)
    text = re.sub(r'\*(.*?)\*', r'\1', text)
    
    # Remove markdown headers #
    text = re.sub(r'^#+\s*', '', text, flags=re.MULTILINE)
    
    return text

if __name__ == "__main__":
    main()
