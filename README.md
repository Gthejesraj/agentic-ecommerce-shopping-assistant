# Agentic AI E-Commerce Assistant

This project is Part 3 of a second Generative AI coursework lab built in a Kaggle-style competition format. The goal was to create an agentic shopping assistant that decomposes a user query into product search, price comparison, review sentiment, and final recommendation steps.

## Overview

The app is a command-line multi-agent assistant. A product-search agent fetches shopping results with SerpApi, a price-comparison agent ranks products by parsed price, a review-analysis agent uses a Hugging Face sentiment model, and a recommendation agent synthesizes the final buying advice with Gemini.

## What I Built

- Built a modular agent structure for search, pricing, sentiment, and recommendations.
- Integrated SerpApi for Google Shopping results.
- Added Hugging Face inference for review/title sentiment analysis.
- Used Gemini to synthesize the final recommendation.
- Added environment-variable checks and terminal-friendly formatting.

## Project Structure

```text
.
├── agents/
│   ├── price_comparison.py
│   ├── product_search.py
│   ├── recommendation.py
│   └── review_analysis.py
├── main.py
├── requirements.txt
├── .env.example
├── README.md
└── .gitignore
```

## How to Run

```bash
pip install -r requirements.txt
cp .env.example .env
python main.py
```

Add your API keys to `.env` before running:

```text
SERPAPI_KEY=your_serpapi_key
HUGGINGFACE_TOKEN=your_huggingface_token
GEMINI_API_KEY=your_gemini_api_key
```

Secrets and virtual environments are excluded from git.
