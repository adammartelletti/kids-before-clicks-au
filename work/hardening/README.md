# R2 · Framing and browser checks · 22 December 2026

Use direct links for schools and partners, including links to PDFs. The wildcard
[headers](../../public/_headers) restrict framing to the same origin. External
embeds may stop working. Existing third-party use is unknown. Check agreed
origins and paths before making exceptions. The rule governs inbound frames.
The Ella player and opt-in enquiry form load from the campaign page.

## Reproduce

Run the root README checks. With Google Chrome installed, run these from the
repository root using a temporary dependency directory.

```sh
deps=$(mktemp -d)
cp campaign/browser/package*.json "$deps/"
(cd "$deps" && npm ci --ignore-scripts --no-audit --no-fund)
export KBC_BROWSER_MODULES="$deps/node_modules" KBC_BROWSER_CHANNEL=chrome
node campaign/test-contact.cjs
node campaign/test-site.cjs
```

The tests intercept requests at 320 and 1440 CSS pixels. They simulate the
response headers and check same-origin frames, cross-origin frames with and
without protection, navigation, film controls, caption loading, consent and
opt-out. Google and VBOUT responses are synthetic. These checks do not verify
collection, form delivery, full playback or PDF viewer behaviour.

## Release and rollback

Require a passing hosted build. Check HTTPS headers on Netlify including the
home page, Contact, guides and PDFs. Keep the previous production deployment
ID in the release record. To roll back, restore that deployment, check live
content and headers, then revert the combined hardening commit before another
release. For a policy change, update the header tests and frame cases together.

References · [W3C framing rules](https://www.w3.org/TR/CSP3/#frame-ancestors-and-frame-options)
and [Netlify headers](https://docs.netlify.com/manage/routing/headers/).
