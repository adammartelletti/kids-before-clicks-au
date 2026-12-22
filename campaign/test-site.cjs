// Use the production hostname for measurement.js. No network passthrough.
const assert = require('node:assert/strict');
const { chromium } = require('./test-browser.cjs');
const headers = require('./test-headers.cjs');
const site = 'https://kidsbeforeclicks.au';
const { readFileSync } = require('node:fs');
const endpoint = 'https://www.googletagmanager.com/gtag/js';
const tag = endpoint + '?id=G-QF5BVD1ETH';
const captions = '/roblox-chat.vtt';
const vtt = readFileSync('public' + captions, 'utf8');
const cueCount = vtt.split(/\r?\n[ \t]*\r?\n/).filter(block =>
  /^(?:[^\n]*\n)?(?:\d{2,}:)?\d{2}:\d{2}\.\d{3}[ \t]+-->/.test(block)
).length;
assert(cueCount > 0, 'Expected timed cues in ' + captions);
const other = 'https://parent.invalid';

async function check(browser, width) {
  const page = await browser.newPage({ viewport: { width, height: 850 }, serviceWorkers: 'block' });
  page.setDefaultTimeout(30000);
  let contactHeaders = headers;
  const unexpected = [];
  // Frame URLs can change before a route runs. Chromium records the initiating
  // document's loader ID even across reloads of the same home page.
  const cdp = await page.context().newCDPSession(page);
  const tags = [];
  const expectedTags = [];
  const servedTags = [];
  cdp.on('Network.requestWillBeSent', ({ request, loaderId }) => {
    const url = new URL(request.url);
    if (url.origin + url.pathname === endpoint) {
      tags.push({ loaderId, url: request.url });
    }
  });
  await cdp.send('Network.enable');
  async function checkTags(enabled = false) {
    if (enabled) {
      // Resource timing belongs to this document and records completed loads.
      await page.waitForFunction(url => performance.getEntriesByType('resource')
        .some(entry => entry.initiatorType === 'script' && entry.name.startsWith(url)), endpoint);
    }
    const { frameTree: { frame } } = await cdp.send('Page.getFrameTree');
    if (enabled) {
      assert.equal(new URL(frame.url).pathname, '/');
      assert(frame.loaderId && !expectedTags.some(t => t.loaderId === frame.loaderId));
      expectedTags.push({ loaderId: frame.loaderId, url: tag });
    }
    assert.deepEqual(tags, expectedTags);
    assert.deepEqual(servedTags, expectedTags.map(t => t.url));
  }
  const films = [];
  page.on('pageerror', error => unexpected.push(error.message));
  await page.context().route('**/*', route => {
    const request = route.request();
    const url = new URL(request.url());
    if (request.method() === 'GET') {
      if ([site, other].includes(url.origin) && url.pathname === '/parent') {
        return route.fulfill({ contentType: 'text/html', body: '<iframe src="' + site + '/contact/"></iframe>' });
      }
      if (url.origin === site) {
        const path = 'public' + url.pathname.replace(/\/$/, '/index.html');
        return route.fulfill({ headers: url.pathname === '/contact/' ? contactHeaders : headers, path });
      }
      if (url.origin + url.pathname === endpoint) {
        servedTags.push(url.href);
        return route.fulfill({ contentType: 'application/javascript', body: '' });
      }
      if (url.origin === 'https://www.youtube-nocookie.com' && url.pathname.startsWith('/embed/')) {
        films.push(url.href);
        return route.fulfill({ contentType: 'text/html', body: '<p>Offline player</p>' });
      }
    }
    unexpected.push(request.method() + ' ' + url.origin + url.pathname);
    return route.abort();
  });

  await page.goto(site + '/');
  await checkTags();
  assert.equal(films.length, 0);
  await page.click('#play-ella');
  await page.frameLocator('#screen iframe').getByText('Offline player').waitFor();
  assert.equal(films.length, 1);
  assert.equal(await page.getAttribute('#screen iframe', 'referrerpolicy'), 'origin');
  await page.click('#close-player');
  assert.equal(await page.locator('#screen iframe').count(), 0);
  assert(await page.locator('#play-ella:focus').count());

  async function toggle(choice) {
    await Promise.all([page.waitForEvent('load'), page.click('#measurement [value=' + choice + ']')]);
    const state = choice === 'yes' ? 'On.' : 'Off.';
    await page.locator('#measurement output').filter({ hasText: state }).waitFor();
  }
  await checkTags();
  await toggle('yes');
  await checkTags(true);
  const nav = page.getByRole('navigation', { name: 'Main' });
  if (await nav.locator('summary').isVisible()) await nav.locator('summary').click();
  await nav.getByRole('link', { name: 'Contact us' }).click();
  await page.waitForURL(site + '/contact/');
  await checkTags();
  await nav.getByRole('link', { name: 'For parents' }).click();
  await page.waitForURL(site + '/#guides');
  assert(await page.locator('#guides').isVisible());
  await checkTags(true);
  await toggle('no');
  await checkTags();
  await page.click('a[href="/roblox-parental-controls/"]');
  await page.waitForURL(site + '/roblox-parental-controls/');
  await checkTags();
  assert.equal(await page.locator('video track[kind="captions"]').evaluate(track => track.src),
    site + captions);
  // Keep the play promise inside a bounded wait, including on a stalled decoder.
  await page.waitForFunction(async () => {
    const video = document.querySelector('video');
    video.muted = true;
    video.textTracks[0].mode = 'showing';
    await video.play();
    return true;
  });
  await page.waitForFunction(() => {
    const video = document.querySelector('video');
    if (video.error) throw Error(video.error.message);
    if (video.querySelector('track').readyState === HTMLTrackElement.ERROR) throw Error('Captions failed');
    return video.currentTime > 0 && video.querySelector('track').readyState === HTMLTrackElement.LOADED;
  });
  assert.equal(await page.locator('video').evaluate(video => video.textTracks[0].cues.length), cueCount);
  await checkTags();
  assert.equal(films.length, 1);

  // Use identical Contact bytes for all cases. A missing element alone is
  // insufficient: require a successful response and Chromium's block signal.
  async function frame(parent, policy, blocked) {
    contactHeaders = policy;
    const child = site + '/contact/';
    const isChild = request => request.isNavigationRequest() && request.url() === child;
    const [response, failure] = await Promise.all([
      page.waitForResponse(response => isChild(response.request())),
      blocked && page.waitForEvent('requestfailed', isChild),
      page.goto(parent + '/parent', { waitUntil: 'load' }),
    ]);
    assert.equal(response.status(), 200);
    const contact = page.frameLocator('iframe').locator('#contact');
    if (blocked) {
      assert.match(failure.failure().errorText, /^net::ERR_BLOCKED_BY_RESPONSE\b/);
      assert.equal(await contact.count(), 0);
    } else {
      await contact.waitFor();
    }
  }
  const csp = 'content-security-policy';
  const xfo = 'x-frame-options';
  const unrestricted = { ...headers };
  delete unrestricted[csp];
  delete unrestricted[xfo];
  await frame(site, headers, false);
  await frame(other, unrestricted, false);
  await frame(other, { ...unrestricted, [csp]: headers[csp] }, true);
  await frame(other, { ...unrestricted, [xfo]: headers[xfo] }, true);
  await frame(other, headers, true);
  await checkTags();
  assert.equal(films.length, 1);
  assert.deepEqual(unexpected, []);
  await page.close();
  console.log(width, 'film, consent, navigation, captions and framing passed');
}

(async () => {
  const browser = await chromium.launch({ channel: process.env.KBC_BROWSER_CHANNEL });
  try {
    for (const width of [320, 1440]) await check(browser, width);
  } finally { await browser.close(); }
})().catch(error => { console.error(error); process.exitCode = 1; });
