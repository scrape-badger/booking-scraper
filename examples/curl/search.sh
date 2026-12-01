#!/usr/bin/env bash
# Search properties with the ScrapeBadger Booking.com Scraper API.
# Run:  SCRAPEBADGER_API_KEY=your_key bash examples/curl/search.sh
# Docs: https://docs.scrapebadger.com/api-reference/endpoint/booking/search

curl -sS --max-time 120 -G "https://scrapebadger.com/v1/booking/search" \
  -H "X-API-Key: $SCRAPEBADGER_API_KEY" \
  --data-urlencode 'location=Rome' \
  --data-urlencode "checkin=$(date -u -d '+30 days' +%F 2>/dev/null || date -u -v+30d +%F)" \
  --data-urlencode "checkout=$(date -u -d '+33 days' +%F 2>/dev/null || date -u -v+33d +%F)" \
  --data-urlencode 'adults=2' \
  --data-urlencode 'currency=EUR'
