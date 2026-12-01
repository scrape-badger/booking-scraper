"""Search with filters and sorting with the ScrapeBadger Booking.com Scraper API.

The same endpoint with Booking's own filters (4-star, breakfast included) and sorted by
guest review score.

Run:  SCRAPEBADGER_API_KEY=your_key python examples/python/search-filtered.py
Docs: https://docs.scrapebadger.com/api-reference/endpoint/booking/search
"""

import json
import os
from datetime import date, timedelta

import requests

API_KEY = os.environ["SCRAPEBADGER_API_KEY"]

response = requests.get(
    "https://scrapebadger.com/v1/booking/search",
    headers={"X-API-Key": API_KEY},
    params={
        "location": "Amsterdam",
        "checkin": (date.today() + timedelta(days=45)).isoformat(),
        "checkout": (date.today() + timedelta(days=47)).isoformat(),
        "adults": 2,
        "filters": "class=4;mealplan=1",
        "sort": "bayesian_review_score",
        "currency": "EUR",
    },
    timeout=120,
)
response.raise_for_status()
print(json.dumps(response.json(), indent=2, ensure_ascii=False))
