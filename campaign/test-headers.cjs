// Simulate the single Netlify wildcard rule on local Playwright responses.
const assert = require('node:assert/strict');
const { readFileSync } = require('node:fs');
const [rule, ...lines] = readFileSync('public/_headers', 'utf8').trim().split(/\r?\n/);
assert.equal(rule, '/*');
const headers = {};
for (const line of lines) {
  const [, name, value] = line.match(/^\s+([\w-]+):\s+(.+)$/);
  assert(!Object.hasOwn(headers, name.toLowerCase()));
  headers[name.toLowerCase()] = value;
}
assert.equal(headers['content-security-policy'], "frame-ancestors 'self'");
assert.equal(headers['x-frame-options'], 'SAMEORIGIN');
assert.equal(headers['referrer-policy'], 'no-referrer');
assert.equal(headers['x-content-type-options'], 'nosniff');
module.exports = headers;
