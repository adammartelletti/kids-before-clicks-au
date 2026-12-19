# B2 · “Can I play Roblox?”

[Watch the 51-second replacement](parent.mp4) · [Review all ten cards](review.png) · [Timed captions](parent.srt) · [Editable source](render.py)

For Australian parents and carers of primary school children. Proposed placement alongside [Sit With Them](https://kidsbeforeclicks.au/sit-with-them/) with the transcript below. This draft replaces the proposed second short in [A6](../A6/README.md). Keep the old recording on hold, including its narration.

**Suggested description**
When your child asks to play Roblox, pull up a chair for one round. Check whose account is open and what communication options you can see. Ask who else is playing and whether there’s a separate call. [Try the five-minute family guide](https://kidsbeforeclicks.au/sit-with-them/).

## Screen script

| Seconds | Copy |
| --- | --- |
| 00–04 | “Can I play Roblox?” “Show me which game.” |
| 04–09 | Whose account is signed in? Check the age on it together. |
| 09–14 | Under nine? Don't assume chat is off. Check together. |
| 14–20 | On your linked parent account, open Settings. Choose Parental controls, then your child. |
| 20–25 | Under Settings you manage, look for Communication. |
| 25–31 | Options vary. If shown, check Experience chat and Direct chat separately. |
| 31–36 | Look for Gameplay coordination too. It covers preset phrases. |
| 36–41 | Sit through a round. “Who can join? Are you on a call as well?” |
| 41–47 | “If something feels odd, come and get me. You won't be in trouble for telling me.” |
| 47–51 | More help for families. KidsBeforeClicks.au |

## Why check instead of assuming?

Roblox Support, accessed 19 December 2026. Public English-language provider documentation for the consumer service and linked parent accounts. These are global descriptions with regional qualifications. No Australian device, account or specific app build was tested.

- [Parental Controls Overview](https://en.help.roblox.com/hc/en-us/articles/30428310121620-Parental-Controls-Overview) gives the parent path and distinguishes Experience chat from Direct chat. It describes parent consent for under-nines and under-13s respectively. Creator-added chat features fall outside these two controls.
- [Experience Chat](https://en.help.roblox.com/hc/en-us/articles/203313520-Experience-Chat) explains that Quick Words are preset phrases managed through Gameplay coordination. Under-nines may see Roblox-provided phrases. Seeing one does not establish that free typing is enabled.
- [How to chat on Roblox](https://en.help.roblox.com/hc/en-us/articles/43611824582292-How-to-chat-on-Roblox) and the Experience Chat article describe an age check and use ages 5–9 for Experience chat consent and under 16 for Direct chat consent. These thresholds differ from the overview. Neither an age check nor a consent requirement establishes which switches a family will see or their current state.

The short makes no promise about Australian defaults, eligibility or protection from contact. The settings walkthrough assumes an already linked parent account. Before publication, recheck local labels and availability using only authorised demonstration data. Review the existing Roblox guide separately before linking it.

## Build and verification

Run inside this directory with Python 3.10+ in an isolated environment. The renderer draws every letter and icon from coordinates. Pillow and FFmpeg are build tools. No external fonts, footage, characters, logos, music or voices are used.

```sh
python3 -m pip install Pillow==12.2.0 imageio-ffmpeg==0.6.0
python3 render.py
```

Edit the cards list to change text and timing. Slashes break lines. Extend the stroke table for new symbols. The renderer regenerates the MP4, SRT and review sheet. FFmpeg builds may produce different bytes.

- Decoded all 1,224 frames at 24 fps. H.264, 1080 × 1920, yuv420p, 51.00 seconds, silent. Checked stream metadata for identifying details.
- Compared first and last decoded frames of each card against source at 216 × 384. Inspected the sheet after increasing the gap between icons and copy. Text stays fixed during the half-second icon movement.
- Reviewed 20 consecutive cues from 0 to 51 seconds. Each lasts at least two seconds and stays within 18 characters per second. All copy is visible in the picture. The optional SRT splits each card into two reading beats. Avoid double captions. Provide the transcript for screen readers.
- [Campaign homepage](https://kidsbeforeclicks.au/) and family guide returned HTTP 200. No site files changed. Platform overlays, mobile reading comfort and channel publication history remain unchecked.

Credit Kids Before Clicks Australia · Sit With Them. Fictional dialogue. AI assisted with copy, lettering, graphics and rendering code. Founder review, About disclosure and a decision on an accessible narrated version remain open. No upload or release.
