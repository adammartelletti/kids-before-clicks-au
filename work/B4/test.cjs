const { chromium } = require('playwright');
const assert = require('node:assert/strict');
const { pathToFileURL } = require('node:url');
const url = pathToFileURL(process.env.PHOTO_TOOL || __dirname + '/index.html').href;

(async () => {
  const browser = await chromium.launch();
  try {
    const requests = [];
    const errors = [];
    const page = await browser.newPage({ viewport: { width: 320, height: 700 } });
    page.on('request', request => requests.push(request.url()));
    page.on('pageerror', error => errors.push(error.message));
    await page.goto(url);
    const message = page.locator('#message');
    const noPhotos = await message.inputValue();
    assert.match(noPhotos, /don’t take, upload or share/);
    await page.keyboard.press('Tab');
    assert(await page.locator('#none:focus').count());
    await page.keyboard.press('ArrowDown');
    await page.keyboard.press('Tab');
    assert(await page.locator('#group:focus').count());
    await page.evaluate(() => Object.defineProperty(navigator, 'clipboard', {
      value: { writeText: async value => { window.copied = value; } }
    }));
    const ids = ['group', 'app', 'web', 'social'];
    const phrases = ['group shots', 'school app', 'public website', 'public social media'];
    for (let mask = 0; mask < 16; mask++) {
      for (const [i, id] of ids.entries()) {
        await page.locator('#' + id).setChecked(Boolean(mask & (1 << i)));
      }
      const text = await message.inputValue();
      assert.match(text, /private learning updates/);
      for (const [i, phrase] of phrases.entries()) {
        const line = text.split('\n').find(row => row.includes(phrase));
        assert(line.startsWith(mask & (1 << i) ? 'It’s OK to' : 'Please don’t'));
      }
      await page.click('#copy');
      assert.equal(await page.evaluate(() => window.copied), text);
      assert(await page.evaluate(() => document.documentElement.scrollWidth <= innerWidth));
    }
    if (process.env.PROOF) await page.screenshot({ path: process.env.PROOF, fullPage: true });
    await page.check('#none');
    assert.equal(await message.inputValue(), noPhotos);
    assert(await page.isHidden('#extra'));
    await page.check('#private');
    assert.equal(await page.locator('input[type=checkbox]:checked').count(), 0);
    await page.check('#social');
    await page.click('#reset');
    assert.equal(await message.inputValue(), noPhotos);
    assert(await page.locator('#none:focus').count());
    assert.equal(await page.locator('#social').isChecked(), false);
    await page.setViewportSize({ width: 1280, height: 800 });
    await page.evaluate(() => { navigator.clipboard.writeText = async () => { throw Error(); }; });
    await page.press('#copy', 'Enter');
    await page.waitForSelector('#message:focus');
    assert.deepEqual(await message.evaluate(el => [el.selectionStart, el.selectionEnd]), [0, noPhotos.length]);
    assert.match(await page.innerText('#status'), /Copy blocked/);
    // Reproduce C1 with a long request and no real clipboard access.
    const phone = await browser.newPage({
      viewport: { width: 320, height: 568 }, isMobile: true, hasTouch: true
    });
    phone.on('request', request => requests.push(request.url()));
    phone.on('pageerror', error => errors.push(error.message));
    await phone.goto(url);
    await phone.evaluate(() => Object.defineProperty(navigator, 'clipboard', {
      value: { writeText: async () => { throw new DOMException('Denied', 'NotAllowedError'); } }
    }));
    await phone.tap('#private');
    await phone.tap('#group');
    const field = phone.getByRole('textbox', { name: 'Your message' });
    const longText = await field.inputValue();
    assert(longText.length > 800);
    await phone.tap('#copy');
    await phone.waitForSelector('#message:focus');
    const status = phone.getByRole('status');
    assert.match(await status.innerText(), /Copy blocked/);
    const bounds = await field.boundingBox();
    const instructions = await status.boundingBox();
    console.log('Mobile selection and instructions', bounds, instructions);
    assert(bounds.y >= 0 && bounds.y + bounds.height <= 568);
    assert(instructions.y >= 0 && instructions.y + instructions.height <= 568);
    assert.deepEqual(await field.evaluate(el => [el.selectionStart, el.selectionEnd, el.scrollTop]),
      [0, longText.length, 0]);
    await phone.tap('#reset');
    assert.equal(await field.inputValue(), noPhotos);
    assert(await phone.locator('#none:focus').count());
    assert.deepEqual(requests, [url, url]);
    assert.deepEqual(errors, []);
    const plain = await browser.newPage({ javaScriptEnabled: false });
    await plain.goto(url);
    assert(await plain.isVisible('#manual'));
    assert(await plain.isHidden('#tool'));
    console.log('Passed in Chromium', browser.version());
  } finally {
    await browser.close();
  }
})();
