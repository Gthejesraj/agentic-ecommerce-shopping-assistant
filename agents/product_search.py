import os
from serpapi import GoogleSearch

class ProductSearchAgent:
    def __init__(self):
        self.api_key = os.getenv("SERPAPI_KEY")

    def search(self, query):
        if not self.api_key:
            return {"error": "Missing SERPAPI_KEY"}
        
        params = {
            "engine": "google_shopping",
            "q": query,
            "api_key": self.api_key,
            "num": 5
        }

        try:
            print(f"  (Sending request to SerpApi for '{query}'...)")
            
            
            search = GoogleSearch(params)
            results = search.get_dict()
            
            if "error" in results:
                return {"error": f"SerpApi Error: {results['error']}"}
                
            shopping_results = results.get("shopping_results", [])
            
            products = []
            for item in shopping_results:
                products.append({
                    "title": item.get("title"),
                    "price": item.get("price"),
                    "link": item.get("link"),
                    "thumbnail": item.get("thumbnail"),
                    "source": item.get("source"),
                    "rating": item.get("rating"),
                    "reviews": item.get("reviews")
                })
            return products
        except Exception as e:
            return {"error": str(e)}
