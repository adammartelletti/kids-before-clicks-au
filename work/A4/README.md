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

## Supplier notes for the app security guide

Public evidence accessed 19 December 2026. Dates below are source dates where established. Treat other pages as undated. The questions in quotes are proposed parent copy. Use the notes alongside them for editorial review. No account access, technical testing or verification of individual service settings.

### Independent records and limits

Checked the public [ST4S badge register](https://st4s.edu.au/verify-a-badge/) by product and supplier name for Seesaw, ClassDojo, OWNA and Xplor. Only Seesaw matched these names. A different trading name or a non-public assessment could be missed. A school register cannot resolve childcare assurance.

| Product | Evidence and scope | Still needed |
|---|---|---|
| Seesaw Learning Inc. | ST4S lists Paid, AU and NZ, assessed 2025, framework 2025.1, AI assessed. | No expiry in that row. Confirm assessment date, actual modules, exclusions and subsequent changes with the school. Do not extend to free accounts. |
| ClassDojo | US [iKeepSafe listing](https://ikeepsafe.org/product/classdojo/) shows FERPA and COPPA marks. Its [FERPA profile, p. 1](https://ikeepsafe.org/content/uploads/2016/12/iKeepSafe-Product-Profile-ClassDojo.pdf) describes an alignment assessment. The copyright on p. 8 is 2016. | Issue and expiry dates, edition and coverage of newer AI tools unknown. This US evidence cannot establish Australian suitability. |
| OWNA | [Group announcement](https://owna.com.au/blog/owna-group-iso-27001-certified/) dated 6 December 2026 UTC in publication metadata names Sensiba as ISO/IEC 27001 issuer for OWNA, Kidsoft and Infocare. Provider statement only. | No independent certificate verified. Seek certificate number, legal entities, systems and sites in scope, issue and expiry dates and current status. A management system claim cannot settle who received a particular photo. |
| Xplor Home | No independent Home-specific assessment established in this review. | Issuer, report period, scope and expiry unresolved. Check whether any evidence covers Home, educator tools and the transfer between them. |

### OWNA · Australian childcare platform

> “Can we have written updates without our child appearing in another family’s photo or an AI draft? Who checks before a photo is selected?”

- **Access and removal.** OWNA Corp Pty Ltd’s [privacy policy](https://owna.com.au/privacy-policy/) (May 2023, purposes of collection and deletion provisions) says incidental images on another child's account may remain visible after attendance ends. It accepts written deletion requests with legal retention exceptions and gives no fixed deadline there. [OWNA security](https://owna.com.au/security/) describes staff permissions by role and audit trails. That does not resolve family access after departure.
- **AI.** [OWNA AI roadmap and FAQ](https://owna.com.au/ai-childcare-app/) mark drafting from photos and administrator feature controls as released. OWNA describes enterprise OpenAI and Anthropic Claude models plus private infrastructure and says customer data is excluded from model training. Confirm the centre's plan, which system receives images versus text, log retention and whether a single child can be excluded before processing. The older policy alone cannot answer these questions.

### Xplor Education · Home for Australian families

> “Can we keep bookings and get written observations only? When we leave, who removes each adult’s access and what happens to earlier observations?”

- **Access and removal.** [Home for families](https://www.ourxplor.com/home-families/) describes centre invitations, bookings and shared observations. [Xplor's March 2026 privacy notice](https://www.xplortechnologies.com/privacy-notice/) generally excludes processing on customers’ behalf. Start with the centre's notice and agreement. Confirm who can invite additional adults, revocation timing, deletion route and backup schedule. No Home-specific deletion period verified.
- **AI.** [Xplor Education’s AI FAQ](https://www.ourxplor.com/ai-for-education/) rules out training public AI models on customer data. It does not settle whether a particular observation passed through AI before reaching Home. Ask which educator product and plan created it, which providers receive text or photos, how long inputs are kept and whether use is optional.

### Seesaw · school journals

> “Could you show us the audience for this post and check whether it was also approved for the class blog?”

- **Access and removal.** [Teacher guidance](https://help.seesaw.me/hc/en-us/articles/19753609060109-Visibility-settings-for-posts) describes individual overrides, class defaults and separate blog publication. Check administrator access too. The [service policy](https://seesaw.com/privacy-policy/service-privacy-policy/) (8 July 2024, school use) directs parents to the school and describes written requests for school review and deletion of student information. Confirm whether removal includes the blog, archives and backups.
- **AI.** [Seesaw’s UK help article](https://help.seesaw.me/hc/en-gb/articles/24403072432269-Seesaw-s-Approach-to-AI) names Google Translate for text, Amazon Transcribe for reading tools and OpenAI ChatGPT for Question Assistant on Seesaw for Schools and Instruction and Insights. It describes a school or district switch for Question Assistant. Treat these as feature examples pending Australian plan confirmation. The [subprocessor page](https://trust.seesaw.me/subprocessors) yielded no readable list in this check. Verify current routing, retention and training terms separately for recordings and journal media.

### ClassDojo · school Stories

> “Did this go to our class or the whole school? If we ask you to remove it, can you confirm which posts were taken down?”

- **Access and removal.** [Story guidance](https://help.classdojo.com/hc/en-us/articles/211889103-What-is-Class-Story-and-School-Story) distinguishes class families, teachers and school leaders from school-wide sharing even though both appear in one feed. [Deletion guidance](https://help.classdojo.com/hc/en-us/articles/203730319-Data-Deletion-and-Retention) says Story content can survive parent account deletion. Ask the school to request content removal. Confirm timing and any retained copies.
- **AI.** The [service provider list](https://www.classdojo.com/third-party-service-providers/) (10 July 2026, Anthropic and OpenAI rows) identifies both for in-school Sidekick and teacher verification and lists US storage. It separately lists out-of-school uses. This is insufficient to infer routine Story photos go to either model. Check enabled tools, what teachers can submit and retention of inputs and outputs by each party.

## Integration decision

Keep product questions beside the relevant listings and longer evidence notes in [app security](https://kidsbeforeclicks.au/app-security/). Keep [photo choices](https://kidsbeforeclicks.au/school-photo-consent/) within reach. Before publishing a stronger assurance claim, review dated scope evidence privately and recheck provider pages. No restricted reports, outreach or production edits are part of A4. The offline check covers directory consistency only. No site rebuild or device rendering performed.
