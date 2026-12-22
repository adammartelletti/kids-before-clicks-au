// Resolve the selected installation directly, even if a nearer package exists.
const assert = require('node:assert/strict');
const { isAbsolute, join } = require('node:path');
const expected = require('./browser/package.json').dependencies.playwright;
const modules = process.env.KBC_BROWSER_MODULES || join(__dirname, 'browser', 'node_modules');
assert(isAbsolute(modules), 'KBC_BROWSER_MODULES must be an absolute node_modules path');
const root = join(modules, 'playwright');
const { version } = require(join(root, 'package.json'));
const entry = require.resolve(root);
console.log('Playwright', version, entry);
assert.equal(version, expected, 'Unexpected Playwright version');
module.exports = require(entry);
