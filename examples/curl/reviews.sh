#!/usr/bin/env bash
# Get guest reviews with the ScrapeBadger Booking.com Scraper API.
# Run:  SCRAPEBADGER_API_KEY=your_key bash examples/curl/reviews.sh
# Docs: https://docs.scrapebadger.com/api-reference/endpoint/booking/get-reviews

curl -sS --max-time 120 -G "https://scrapebadger.com/v1/booking/properties/it/radisson-collection-roma-antica/reviews" \
  -H "X-API-Key: $SCRAPEBADGER_API_KEY" \
  --data-urlencode 'sort=NEWEST_FIRST' \
  --data-urlencode 'limit=10'
