// Get room types and rates with the ScrapeBadger Booking.com Scraper API.
//
// Run:  SCRAPEBADGER_API_KEY=your_key node examples/nodejs/rooms.mjs  (Node.js 18+)
// Docs: https://docs.scrapebadger.com/api-reference/endpoint/booking/get-rooms

const countryCode = 'it';
const slug = 'radisson-collection-roma-antica';
const params = new URLSearchParams({
  checkin: new Date(Date.now() + 30 * 864e5).toISOString().slice(0, 10),
  checkout: new Date(Date.now() + 33 * 864e5).toISOString().slice(0, 10),
  adults: '2',
  currency: 'EUR',
});

const response = await fetch(`https://scrapebadger.com/v1/booking/properties/${encodeURIComponent(countryCode)}/${encodeURIComponent(slug)}/rooms?${params}`, {
  headers: { 'X-API-Key': process.env.SCRAPEBADGER_API_KEY },
  signal: AbortSignal.timeout(120000),
});
if (!response.ok) {
  throw new Error(`HTTP ${response.status}: ${await response.text()}`);
}
console.log(JSON.stringify(await response.json(), null, 2));
