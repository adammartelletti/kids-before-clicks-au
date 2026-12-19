# B4 · School photo request

Open [the standalone draft](index.html) locally. It contains all proposed wording. Start with no photos or videos, or choose private family photos and opt into extra uses individually. Group shots describe who is in the photo. The app, website and social choices describe who sees it. A parent can accept a group photo for a private update and decline class posts. Videos stay declined throughout.

The page has no submission, identity fields, storage API, analytics or external dependencies. Only Copy writes to the device clipboard. Reset clears choices on the page and leaves the clipboard alone. Browser history may restore a page. This is a conversation starter. The school needs to confirm available options, any required form, visitor procedures and what happens to existing copies. No school, app settings or removal outcome verified.

## Basis checked 19 December 2026

- [A2 family messages](../A2/sheet.py) and [staff scenario](../A2/README.md) for private updates, written alternatives, visitors, participation and removal. [A3](../A3/README.md) informed manual selection on copy failure.
- WA Department of Education, [Students Online in Public Schools Procedures, online edition §3.3.2](https://www.education.wa.edu.au/web/policies/-/students-online-in-public-schools-procedures). This departmental procedure covers WA public schools and requires site managers to confirm permission for publication. It does not establish which options a particular school offers. No childcare policy, vendor feature or general legal entitlement assumed.

## Integration for review

1. Confirm the default and whether families also need a separate video choice. Review the wording with parents and staff.
2. Link beside the first message in [School photo consent](https://kidsbeforeclicks.au/school-photo-consent/) and the proposed A2 sheet. Have the generator copy only the HTML to a dedicated route. Keep the standalone document, its restrictive content policy and manual text. Exclude analytics and third-party scripts. Check host headers allow the embedded script and styles.
3. Run the [site build and checks](../../README.md) after integration. Repeat the tests on the integrated page, including the network log, copy failure and keyboard focus. Verify screen reader announcements, touch selection, zoom and actual HTTPS clipboard behaviour before release.

## Local checks

Run with Playwright 1.60.0 and its Chromium installed outside the project. From this folder, set NODE_PATH to that installation’s node_modules and run `node test.cjs`. Optionally set PROOF to a temporary PNG path outside Git.

Chromium 148 passed all 16 extra-use combinations at 320 CSS pixels, simulated copy success, keyboard selection, reset, clearing prior choices, no horizontal overflow and no requests beyond the local document. Inspected the narrow render. Simulated clipboard denial at 1280 pixels focused and selected the complete message. Checked the manual fallback with JavaScript disabled. No real clipboard, assistive technology or other browser tests. Site checks deferred to integration because no site files changed.
