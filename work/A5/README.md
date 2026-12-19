# A5 · Australian search and measurement baseline

19 December 2026, Perth time · Public website audit for the coordinator and four-week review. Keep this record in the work queue. No site copy change proposed.

## Search

All 21 pages passed the public checks. **Google index status remains unknown for all 21.** No authorised read-only reporting session was available for Search Console or Google Analytics 4 (GA4).

| Search Console evidence | Pages |
| --- | ---: |
| Confirmed indexed | 0 confirmed |
| Confirmed pending | 0 confirmed |
| Unknown | 21 |

The zeros count available confirmations. Actual totals could differ. An earlier property verification and a working sitemap do not establish Google’s indexing decisions.

- The live [robots file](https://kidsbeforeclicks.au/robots.txt) allows all crawlers at the root and points to the [sitemap](https://kidsbeforeclicks.au/sitemap.xml). The XML parsed with 21 distinct HTTPS locations matching the full set of generated HTML routes.
- Each URL returned HTTP 200 directly over HTTPS. Each had one canonical in the document head resolving to its own URL. No blocking `noindex` or `none` appeared in robots or Googlebot meta directives or X-Robots-Tag headers.
- The pages had 21 distinct titles, 21 distinct descriptions and one H1 each. All 21 HTML responses and the [measurement script](https://kidsbeforeclicks.au/measurement.js) matched the checkout byte for byte.

## Consent

The [live site](https://kidsbeforeclicks.au/) offered analytics on six pages. The other 15 stayed excluded, including the urgent help guide.

| Starting state | Pages attempting to load the Google tag | Pages with no attempt |
| --- | ---: | ---: |
| No saved choice | 0 | 21 |
| Saved refusal | 0 | 21 |
| Saved permission | 6 | 15 |
| Permission plus Global Privacy Control | 0 | 21 |
| Permission plus Do Not Track | 0 | 21 |

Each permitted load attempted one tag request. The queued configuration omitted query strings and fragments from the page location and set an empty referrer. On the homepage, clicking to decline, enable and then withdraw saved each choice and produced zero, one and zero attempts respectively after reload. Withdrawal cleared a synthetic analytics cookie.

These checks establish what the site tried to load. Third-party traffic was blocked before transmission. Google’s script, actual cookie creation, event payloads, GA4 receipt and reporting remain unverified. The six eligible pages are a subset of the site and consenting visitors are a subset of readers. Missing analytics cannot establish zero readership.

## Repeat the checks

1. Fetch robots and parse the sitemap with an XML parser. Compare the location set with the routes from `public/**/index.html`, including the root. Fetch each without following redirects and inspect headers, head metadata and headings.
2. Use a clean Playwright Chromium context (tested on Chromium 148), block service workers and intercept requests before navigation. Allow only same-origin documents, scripts and styles. Count Google tag loader attempts and abort all external requests. Reuse live responses in memory for the scenario runs.
3. For each route clear local storage, then leave the preference absent or set `kbc.measurement.1` to `no` or `yes`. Open a fresh page for each row, setting the relevant navigator signal before scripts run. Use a synthetic query and fragment on the cached document. Check control visibility, loader count and queued configuration. Repeat the homepage clicks with a dummy cookie before withdrawal.
4. Local regression checks passed with `python3 campaign/check-site.py`, `node campaign/test-film.cjs` and `node campaign/test-measurement.cjs`. No rebuild was needed for this documentation change.

## Missing evidence and next review

- With read-only Search Console access, check sitemap processing and inspect the indexed version of each location using [Google URL Inspection](https://support.google.com/webmasters/answer/9012289?hl=en). Compare Google’s selected canonical with the declared one. Count only explicit waiting states as pending. Record known exclusions separately and retain unknowns for unavailable results.
- With read-only GA4 access, check the intended web stream and existing consented activity in [Google Realtime](https://support.google.com/analytics/answer/9271392?hl=en) and processed reports. An empty report is inconclusive. A controlled end-to-end check would require a separately approved test allowing transmission.
- For R3, compare Australian web search impressions and clicks by query theme and landing page for 21 November–18 December 2026 and 19 December 2026–15 January 2027 once both windows are complete. Check for partial coverage and changes to eligible pages first. Report consented guide views separately. Publish aggregates only.

All linked public sources accessed 19 December 2026. Google’s help pages describe the checks available to property users. They provide no evidence about this property.
