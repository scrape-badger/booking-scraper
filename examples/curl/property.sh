#!/usr/bin/env bash
# Get property details with the ScrapeBadger Booking.com Scraper API.
# Run:  SCRAPEBADGER_API_KEY=your_key bash examples/curl/property.sh
# Docs: https://docs.scrapebadger.com/api-reference/endpoint/booking/get-property

curl -sS --max-time 120 -G "https://scrapebadger.com/v1/booking/properties/it/radisson-collection-roma-antica" \
  -H "X-API-Key: $SCRAPEBADGER_API_KEY"
