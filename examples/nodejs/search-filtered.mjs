// Search with filters and sorting with the ScrapeBadger Booking.com Scraper API.
//
// The same endpoint with Booking's own filters (4-star, breakfast included) and sorted
// by guest review score.
//
// Run:  SCRAPEBADGER_API_KEY=your_key node examples/nodejs/search-filtered.mjs  (Node.js 18+)
// Docs: https://docs.scrapebadger.com/api-reference/endpoint/booking/search

const params = new URLSearchParams({
  location: 'Amsterdam',
  checkin: new Date(Date.now() + 45 * 864e5).toISOString().slice(0, 10),
  checkout: new Date(Date.now() + 47 * 864e5).toISOString().slice(0, 10),
  adults: '2',
  filters: 'class=4;mealplan=1',
  sort: 'bayesian_review_score',
  currency: 'EUR',
});

const response = await fetch(`https://scrapebadger.com/v1/booking/search?${params}`, {
  headers: { 'X-API-Key': process.env.SCRAPEBADGER_API_KEY },
  signal: AbortSignal.timeout(120000),
});
if (!response.ok) {
  throw new Error(`HTTP ${response.status}: ${await response.text()}`);
}
console.log(JSON.stringify(await response.json(), null, 2));
