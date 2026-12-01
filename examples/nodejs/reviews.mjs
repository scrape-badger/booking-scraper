// Get guest reviews with the ScrapeBadger Booking.com Scraper API.
//
// Run:  SCRAPEBADGER_API_KEY=your_key node examples/nodejs/reviews.mjs  (Node.js 18+)
// Docs: https://docs.scrapebadger.com/api-reference/endpoint/booking/get-reviews

const countryCode = 'it';
const slug = 'radisson-collection-roma-antica';
const params = new URLSearchParams({
  sort: 'NEWEST_FIRST',
  limit: '10',
});

const response = await fetch(`https://scrapebadger.com/v1/booking/properties/${encodeURIComponent(countryCode)}/${encodeURIComponent(slug)}/reviews?${params}`, {
  headers: { 'X-API-Key': process.env.SCRAPEBADGER_API_KEY },
  signal: AbortSignal.timeout(120000),
});
if (!response.ok) {
  throw new Error(`HTTP ${response.status}: ${await response.text()}`);
}
console.log(JSON.stringify(await response.json(), null, 2));
