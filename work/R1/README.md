# Release audit · 22 December 2026

## R2 production release · 22 December 2026

[Production](https://kidsbeforeclicks.au/) now serves [32f8fa1](https://github.com/adammartelletti/kids-before-clicks-au/commit/32f8fa1fe32dca1f0524772d38cd3decbf99a337).
Netlify deployment `6b29f138587f8e004528d6c4` was ready. Previous deployment
`6b269466f4d822f634dd0a0b` is the rollback target. Restoring it removes the
two guides and the framing restrictions.

The release commit passed hosted checks before promotion. DNS resolved normally.
All 48 HTTPS bodies and the four expected headers matched on draft and production.
The sitemap lists 30 pages. A video range request returned 206. Chrome at 320
and 1440 CSS pixels followed both new guide links, opened and closed the mocked
Ella player, exercised consent with a stub tag, started video with 20 caption
cues and confirmed same-origin Contact framing and external frame blocking.
Use direct links for external school resources. PDF viewer behaviour and real
third-party delivery remain unverified.

## Pre-release audit · historical snapshot

## What families can reach

[Production](https://kidsbeforeclicks.au/) matched the [28-page build](https://github.com/adammartelletti/kids-before-clicks-au/commit/bc6db8371ffefb7a6439689c248489d64bf2dfcc). All 46 served files matched byte for byte over HTTPS, including the sitemap, video, captions and downloads. This identifies matching content only. The Netlify deployment ID is unknown.

- Keep the photo request tool, handout, supplier and school portal updates, urgent guide and corrected Roblox video. Retire the earlier Roblox recording from publication plans.
- Six pages added since the 22-page release are live. They are [parental controls](https://kidsbeforeclicks.au/parental-controls/), [principals](https://kidsbeforeclicks.au/principals/), [P&Cs](https://kidsbeforeclicks.au/parents-and-citizens/), [Contact](https://kidsbeforeclicks.au/contact/), [who is playing](https://kidsbeforeclicks.au/who-is-playing/) and [the first minute](https://kidsbeforeclicks.au/first-minute/). The revised navigation and Storypark guidance are also live. Contact loads VBOUT on request. Delivery was not tested.

## Publish together

[Main at 2b13686](https://github.com/adammartelletti/kids-before-clicks-au/compare/bc6db83...2b13686) has 30 pages. Both new paths returned HTTP 404 and were absent from the live sitemap. Six existing files differ, covering home, purchases, Shorts, Apple and Roblox guidance and the sitemap.

- [Video prizes](../../public/video-prizes/index.html) helps a family distinguish a guaranteed item, a random draw and better odds. Use the fictional example. Drop the named creator version from the release queue. A clip cannot establish actual spending or intent.
- [Make together](../../public/make-together/index.html) gives a parent something to do when the video ends. Lead with the paper robot. No purchase or account required.
- Keep the Apple defaults caveat and the separate Roblox party, Studio and preset message checks. Include the related links and sitemap in the same deployment.

Spot checks on 22 December 2026 used [Apple Australia](https://support.apple.com/en-au/105121) for Family settings, [Roblox Help](https://en.help.roblox.com/hc/en-us/articles/30428310121620-Parental-Controls-Overview) for communication controls, [Australian Classification FAQ p. 1](https://www.classification.gov.au/sites/default/files/documents/game-guidelines-for-gambling-like-content-faq.pdf) for paid currency and [US NIOSH](https://www.cdc.gov/niosh/bulletin/2024/safe-3d-printing.html) for printer hazards. These are provider and agency documents. Account-specific controls, workshop conditions and individual purchases remain unverified.

## Close duplicates and separate unfinished work

At review, 14 remote A/B/C task tips were ancestors of main. The remaining Storypark branch had identical C3 files on main. Across 58 local worktrees, the local main checkout was seven commits behind origin/main and contained untracked D1 and D2 drafts. Preserve those files. Use the reviewed public versions.

- Close the earlier navigation, copy-only Contact, school, parent post, controls and creative guide drafts as superseded. Do not merge the old branches wholesale.
- Keep the combined hardening candidate separate. Its Chrome tests passed locally at 320 and 1440 pixels, including framing and captions. Confirm whether schools need cross-origin page or PDF embeds before adopting the headers. Run hosted CI and check actual headers and embeds on an authorised preview. Reconcile rollback instructions with the final commit IDs.
- Park the synthetic outreach worker. Keep outreach, vendor messages, social posts, registration and fundraising paused. Settle ownership before registration.

## Verification and next checks

Rebuild and all four remaining [README checks](../../README.md) passed on main with no generated changes, including 24 directory entries. GitHub reported a successful push workflow for 2b13686. The separate mocked Contact suite passed at both widths. To repeat the comparison, fetch every tracked public file except _headers at its HTTPS path, mapping index.html to the directory URL. Compare response bodies to each revision and compare sitemap locations separately.

1. For an approved release, confirm the Netlify target and save the previous deployment ID. Verify DNS, TLS, all 48 bodies, headers, new links and interactions after deployment.
2. Check long photo selection on a physical phone, screen reader feedback, Ella playback and the full captioned Roblox video. Use a controlled Contact test before claiming delivery.
3. Check Search Console coverage and consented GA4 collection with authorised access. Compare equal four-week periods once a baseline exists. Review social banner branding separately. This audit establishes neither indexing nor social publication.
