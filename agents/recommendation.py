import os
import google.generativeai as genai

class RecommendationAgent:
    def __init__(self):
        self.api_key = os.getenv("GEMINI_API_KEY")
        if self.api_key:
            genai.configure(api_key=self.api_key)

    def recommend(self, user_query, search_results, price_analysis, sentiment_analysis):
        if not self.api_key:
            return "Error: Missing GEMINI_API_KEY. Cannot generate recommendation."

        model = genai.GenerativeModel('gemini-flash-latest')

        prompt = f"""
        You are an expert shopping assistant.
        User Query: "{user_query}"

        Here is the data gathered by your sub-agents:

        1. Search Results (Top items):
        {search_results[:3] if isinstance(search_results, list) else search_results}

        2. Price Analysis (Best Deal):
        {price_analysis.get('lowest_price') if isinstance(price_analysis, dict) else price_analysis}

        3. Sentiment Analysis (Sample):
        {sentiment_analysis}

        Based on this, provide a comprehensive recommendation. 
        - Highlight the best option for the money.
        - Mention any quality concerns based on sentiment (if applicable).
        - Provide a final "Buy this" suggestion.
        
        FORMATTING RULES:
        - DO NOT use emojis.
        - DO NOT use markdown headers (like # or ##). Use capitalized text for section headers.
        - Use **double asterisks** for bold text (e.g., **Bold This**).
        - Keep the layout clean and professional.
        """

        try:
            response = model.generate_content(prompt)
            return response.text
        except Exception as e:
            return f"Error generating recommendation: {str(e)}"
