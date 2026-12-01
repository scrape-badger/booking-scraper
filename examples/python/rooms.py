"""Get room types and rates with the ScrapeBadger Booking.com Scraper API.

Run:  SCRAPEBADGER_API_KEY=your_key python examples/python/rooms.py
Docs: https://docs.scrapebadger.com/api-reference/endpoint/booking/get-rooms
"""

import json
import os
from datetime import date, timedelta

import requests

API_KEY = os.environ["SCRAPEBADGER_API_KEY"]

country_code = "it"
slug = "radisson-collection-roma-antica"

response = requests.get(
    f"https://scrapebadger.com/v1/booking/properties/{country_code}/{slug}/rooms",
    headers={"X-API-Key": API_KEY},
    params={
        "checkin": (date.today() + timedelta(days=30)).isoformat(),
        "checkout": (date.today() + timedelta(days=33)).isoformat(),
        "adults": 2,
        "currency": "EUR",
    },
    timeout=120,
)
response.raise_for_status()
print(json.dumps(response.json(), indent=2, ensure_ascii=False))
