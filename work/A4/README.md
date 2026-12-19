# A4 · Which updates go to which families?

Proposed introduction for the Australian [directory](https://kidsbeforeclicks.au/school-apps/)

> A group photo arrives on your phone. Who else got it? Ask the teacher or director, “Could you show me the audience setting on a sample post? We'd like a private written update while we decide about photos.”

## Directory reconciliation · 19 December 2026

Rows follow [apps.json](../../campaign/apps.json) at a181e71. The [built page](../../public/school-apps/index.html) alphabetises within three sections. All names, uses, questions and destinations match. Run `python3 work/A4/check.py` from the root to repeat the comparison. The table links are inventory, not evidence that every feature or link was tested.

Compare rows 1–7 for learning updates. Check whether 8–9 handle administration separately. Rows 10–16 are the directory’s other early learning examples, including overseas services. Australian availability, data location and local suitability are unresolved for each. Rows 17–24 cover school sharing, communication or gallery functions. These groups describe the listed use only. Keep the headings visible when comparing services.

| Row | Listing and provider source | Role |
|---:|---|---|
| 1 | [Storypark](https://help.storypark.com/en/articles/56240-what-can-different-people-see-on-storypark) | Early learning |
| 2 | [Xplor Home](https://www.ourxplor.com/home-families/) | Early learning |
| 3 | [OWNA](https://owna.com.au/childcare-app/) | Early learning |
| 4 | [Kindyhub](https://kindyhub.com.au/) | Early learning |
| 5 | [Kinderloop](https://kinderloop.com/features) | Early learning |
| 6 | [Educa](https://help.geteduca.com/en/articles/5970112-family-stories) | Early learning |
| 7 | [Xap](https://help.xap.rocks/en/article/overview-of-the-activities-module-1cdy4dg/) | Early learning |
| 8 | [Kidsoft One](https://kidsoft.com.au/kidsoft-one/) | Childcare administration |
| 9 | [SmartCentral](https://wiki.smartcentral.net/Parent-App.md) | Childcare administration |
| 10 | [brightwheel](https://mybrightwheel.com/solutions/family/) | Other early learning |
| 11 | [Famly](https://www.famly.co/for/parent) | Other early learning |
| 12 | [Lillio](https://support.lillio.com/en/articles/16627384-parent-app-overview) | Other early learning |
| 13 | [LittleLives / Little Family Room](https://www.littlelives.com/product/little-family-room) | Other early learning |
| 14 | [illumine](https://help.illumine.app/en/articles/10085797-parents-guide-to-the-illumine-app) | Other early learning |
| 15 | [ChildDiary](https://childdiary.net/) | Other early learning |
| 16 | [Learning Genie](https://helpdesk.learning-genie.com/help/articles/284) | Other early learning |
| 17 | [Seesaw](https://help.seesaw.me/hc/en-us/articles/19753609060109-Visibility-settings-for-posts) | School journal or story |
| 18 | [ClassDojo](https://help.classdojo.com/hc/en-us/articles/211889103-What-is-Class-Story-and-School-Story) | School journal or story |
| 19 | [Compass](https://www.compass.education/guide/) | School portal or notices |
| 20 | [SEQTA Engage](https://static.seqta.com.au/app/app-faq.html) | School portal or notices |
| 21 | [Audiri](https://audiri.com.au/for-parents/) | School portal or notices |
| 22 | [Sentral for Parents](https://www.sentral.com.au/parents) | School portal or notices |
| 23 | [Schoolzine / SZapp](https://schoolzine.com/products/products-school-app/) | School portal or notices |
| 24 | [pixevety](https://pixevety.com/for-parents/) | Photo management |

### Link decision

Keep rows 17 and 18. On 19 December 2026 a plain curl GET following redirects returned HTTP 403 at both exact URLs. A separate public web reader retrieved the intended English help articles with audience instructions for both. This establishes content via that route only. Cause of refusal and direct access on a family device remain unverified. Check both on an ordinary signed-out device before replacing either.
