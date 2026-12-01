#!/usr/bin/env bash
# Search with filters and sorting with the ScrapeBadger Booking.com Scraper API.
# The same endpoint with Booking's own filters (4-star, breakfast included) and sorted
# by guest review score.
# Run:  SCRAPEBADGER_API_KEY=your_key bash examples/curl/search-filtered.sh
# Docs: https://docs.scrapebadger.com/api-reference/endpoint/booking/search

curl -sS --max-time 120 -G "https://scrapebadger.com/v1/booking/search" \
  -H "X-API-Key: $SCRAPEBADGER_API_KEY" \
  --data-urlencode 'location=Amsterdam' \
  --data-urlencode "checkin=$(date -u -d '+45 days' +%F 2>/dev/null || date -u -v+45d +%F)" \
  --data-urlencode "checkout=$(date -u -d '+47 days' +%F 2>/dev/null || date -u -v+47d +%F)" \
  --data-urlencode 'adults=2' \
  --data-urlencode 'filters=class=4;mealplan=1' \
  --data-urlencode 'sort=bayesian_review_score' \
  --data-urlencode 'currency=EUR'
