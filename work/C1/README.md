# C1 · Live release check after A3

19 December 2026 · Australian public site · T3 incognito browser preview, keyboard and rendered DOM at 320 × 568 and 1280 × 800 CSS pixels. Release supplied for review was `6b2680a1d897e1de717d6cd9`. The live domain showed the expected changes. The browser did not independently establish the Netlify deployment ID.

The two priority [A3](../A3/README.md) failures did not recur. Measurements below give rounded vertical bounds from the top of each viewport. All linked pages were accessed on the review date.

| Check | 320 × 568 | 1280 × 800 |
| --- | --- | --- |
| [Urgent guide](https://kidsbeforeclicks.au/online-coercion/) at scroll zero, first Triple Zero (000) link targeting `tel:000` | 325–350 px | 304–329 px |
| [Home](https://kidsbeforeclicks.au/) after eight Tabs and Enter on Watch film, full Ella frame | 90–290 px | 67–739 px |
| Close player received focus above the frame | 10–48 px | 10–57 px |
| Enter removed the frame and restored focus to Watch film | 513–564 px | 499–555 px |

On a second opening at each width, Tab from Close reached Read about the film. Enter opened the [local article](https://kidsbeforeclicks.au/a-message-from-ella/). This is a reading alternative. Ella playback and transcript equivalence remain unchecked.

## Other checks at both widths

- [School photo consent](https://kidsbeforeclicks.au/school-photo-consent/) — In the test tab only, stub clipboard writeText to reject with NotAllowedError before focusing Copy a quick reply and pressing Enter. Focus moved to the visible read-only field labelled “Copy a quick reply manually”. Selection covered all 161 characters. The polite live button displayed “Copy blocked. Use your device’s Copy command.”
- [Photo request](https://kidsbeforeclicks.au/photo-request/) — Choose private updates and group shots. The message allowed both while declining class app sharing, website, public social posts and video. With the same simulated denial, Enter on Copy message selected all 860 characters in the read-only Your message field and a status message gave manual instructions. Reset restored the original no-photos wording. At 320 px the selected field extended from −760 to 245 px. Check on a touch device whether users can easily review the start and reach the selection menu.
- [Roblox guide](https://kidsbeforeclicks.au/roblox-parental-controls/) — The local video had native controls and an accessible label. Muted playback advanced to about 0.9 seconds of 51 before pausing. Enabling the English track loaded 20 cues. Player width was 288 px on mobile and 300 px on desktop. Full playback, sound, caption timing and accuracy of advice remain unchecked.

Keep this record with release QA. No site changes, calls, reports, submissions, account changes or real clipboard writes. Viewport simulation and DOM inspection leave real permission prompts, screen reader announcements and physical device behaviour open for testing.
