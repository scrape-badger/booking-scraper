"""Get guest reviews with the ScrapeBadger Booking.com Scraper API.

Run:  SCRAPEBADGER_API_KEY=your_key python examples/python/reviews.py
Docs: https://docs.scrapebadger.com/api-reference/endpoint/booking/get-reviews
"""

import json
import os

import requests

API_KEY = os.environ["SCRAPEBADGER_API_KEY"]

country_code = "it"
slug = "radisson-collection-roma-antica"

response = requests.get(
    f"https://scrapebadger.com/v1/booking/properties/{country_code}/{slug}/reviews",
    headers={"X-API-Key": API_KEY},
    params={
        "sort": "NEWEST_FIRST",
        "limit": 10,
    },
    timeout=120,
)
response.raise_for_status()
print(json.dumps(response.json(), indent=2, ensure_ascii=False))
