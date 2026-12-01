"""Search properties with the ScrapeBadger Booking.com Scraper API.

Run:  SCRAPEBADGER_API_KEY=your_key python examples/python/search.py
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
        "location": "Rome",
        "checkin": (date.today() + timedelta(days=30)).isoformat(),
        "checkout": (date.today() + timedelta(days=33)).isoformat(),
        "adults": 2,
        "currency": "EUR",
    },
    timeout=120,
)
response.raise_for_status()
print(json.dumps(response.json(), indent=2, ensure_ascii=False))
