import os
from huggingface_hub import InferenceClient

class ReviewAnalysisAgent:
    def __init__(self):
        self.api_token = os.getenv("HUGGINGFACE_TOKEN")
        self.client = InferenceClient(token=self.api_token)

    def analyze_reviews(self, text_summary):
        """
        Analyzes sentiment of a product review summary or title.
        """
        if not self.api_token:
            return {"error": "Missing HUGGINGFACE_TOKEN"}
        
        # Truncate if too long
        text = text_summary[:512]

        try:
        
            response = self.client.text_classification(text, model="cardiffnlp/twitter-roberta-base-sentiment-latest")
            
            
            if isinstance(response, list) and len(response) > 0:
                return response[0]
            return response
        except Exception as e:
            return {"error": str(e)}
