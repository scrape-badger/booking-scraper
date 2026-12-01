#!/usr/bin/env bash
# Find a destination ID with the ScrapeBadger Booking.com Scraper API.
# Run:  SCRAPEBADGER_API_KEY=your_key bash examples/curl/destinations.sh
# Docs: https://docs.scrapebadger.com/api-reference/endpoint/booking/search-destinations

curl -sS --max-time 120 -G "https://scrapebadger.com/v1/booking/destinations" \
  -H "X-API-Key: $SCRAPEBADGER_API_KEY" \
  --data-urlencode 'query=amsterd'
