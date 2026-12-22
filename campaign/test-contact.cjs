// Offline browser check. All requests are intercepted.
const headers = require('./test-headers.cjs');
const assert = require('node:assert/strict');
const { chromium } = require('./test-browser.cjs');
const { resolve } = require('node:path');
const origin = 'https://site.invalid';
const embed = 'https://www.vbt.io/ext/vbtforms.js?lang=en';
const mock = `
  document.querySelector('#vboutEmbedFormBox-203855').innerHTML =
    '<form novalidate><h1>Website enquiries</h1><label>First Name <input></label>' +
    '<label>Email <input type="email" class="required"></label>' +
    '<p><label>Message <textarea cols="60" class="required"></textarea></label></p>' +
    '<button type="submit">Send enquiry</button></form>';`;

async function check(browser, width, mode) {
  const page = await browser.newPage({ viewport: { width, height: 850 },
    javaScriptEnabled: mode !== 'disabled', serviceWorkers: 'block' });
  const unexpected = [];
  const requests = [];
  let release;
  const pending = new Promise(resolve => { release = resolve; });
  page.on('pageerror', error => unexpected.push(error.message));
  await page.context().route('**/*', async route => {
    const request = route.request();
    const url = new URL(request.url());
    if (request.method() === 'GET') {
      if (url.origin === origin) {
        const path = url.pathname === '/contact/' ? '/contact/index.html' : url.pathname;
        return route.fulfill({ headers, path: resolve('public' + path) });
      }
      if (url.href === embed) {
        requests.push(url.href);
        await pending;
        if (mode === 'blocked') return route.abort();
        return route.fulfill({ contentType: 'application/javascript', body: mock });
      }
    }
    unexpected.push(request.method() + ' ' + url.href);
    return route.abort();
  });
  await page.goto(origin + '/contact/');
  const email = page.getByRole('link', { name: 'hello@kidsbeforeclicks.au' });
  const status = page.getByRole('status');
  const load = page.getByRole('button', { name: 'Load contact form' });
  async function layout(state) {
    assert(await email.isVisible());
    assert.equal(await email.getAttribute('href'), 'mailto:hello@kidsbeforeclicks.au');
    assert(await page.evaluate(() => document.documentElement.scrollWidth <= innerWidth));
    if (process.env.CONTACT_PREVIEW) await page.screenshot({
      path: resolve(process.env.CONTACT_PREVIEW, width + '-' + state + '.png'), fullPage: true });
  }
  assert.deepEqual(requests, []);
  await layout(mode === 'disabled' ? mode : 'initial');
  if (mode === 'disabled') {
    assert(!await load.isVisible());
    assert.match(await page.locator('#contact').innerText(), /The form needs JavaScript/);
  } else {
    await page.clock.install();
    await email.focus();
    await page.keyboard.press('Tab');
    assert(await load.evaluate(el => el.matches(':focus-visible') && getComputedStyle(el).outlineStyle !== 'none'));
    await page.keyboard.press('Enter');
    await page.keyboard.press('Enter');
    await status.filter({ hasText: 'Loading contact form' }).waitFor();
    await layout('loading');
    if (mode === 'slow') {
      await page.clock.fastForward(13000);
      await status.filter({ hasText: 'longer than expected' }).waitFor();
      await layout('timeout');
    }
    release();
    if (mode === 'blocked') {
      await status.filter({ hasText: 'couldn’t load' }).waitFor();
      assert(await email.evaluate(el => el === document.activeElement));
    } else {
      await status.filter({ hasText: 'Contact form loaded' }).waitFor();
      const form = page.getByRole('form', { name: 'Website enquiries' });
      assert.equal(await page.getByRole('heading', { level: 1 }).count(), 1);
      const heading = form.getByRole('heading', { level: 3 });
      assert(await heading.evaluate(el => el === document.activeElement));
      await page.keyboard.press('Tab');
      const first = form.getByRole('textbox', { name: 'First Name' });
      assert(await first.evaluate(el => el === document.activeElement && !el.hasAttribute('aria-required')));
      await page.keyboard.press('Tab');
      const field = page.getByRole('textbox', { name: 'Email' });
      assert(await field.evaluate(el => el === document.activeElement));
      assert.equal(await field.getAttribute('aria-required'), 'true');
      for (const invalid of [true, false]) {
        await field.evaluate((el, state) => el.classList.toggle('vboutEmbedFormError', state), invalid);
        assert.equal(await field.getAttribute('aria-invalid'), String(invalid));
      }
      await page.keyboard.press('Tab');
      const message = form.getByRole('textbox', { name: 'Message' });
      assert(await message.evaluate(el => el === document.activeElement && el.getAttribute('aria-required') === 'true'));
      await page.keyboard.press('Tab');
      assert(await page.getByRole('button', { name: 'Send enquiry' }).evaluate(el => el === document.activeElement));
    }
    assert.deepEqual(requests, [embed]);
    await layout(mode);
  }
  assert.deepEqual(unexpected, []);
  await page.close();
  console.log(width, mode, 'passed');
}

(async () => {
  const browser = await chromium.launch({ channel: process.env.KBC_BROWSER_CHANNEL });
  try {
    for (const width of [320, 1440]) {
      for (const mode of ['ready', 'blocked', 'slow', 'disabled']) await check(browser, width, mode);
    }
  } finally { await browser.close(); }
})().catch(error => { console.error(error); process.exitCode = 1; });
