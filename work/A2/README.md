# A2 · Photo choices at school and childcare

Offer the [one-page family sheet](photo-choices.pdf) beside the first message in [School photo consent](https://kidsbeforeclicks.au/school-photo-consent/). Keep the messages available as selectable web text. The [editable source](sheet.py) contains the full proposed copy. These are requests families can adapt. Use the school or service’s own process to record decisions.

## Ten minutes with staff · The bridge stays up

Suggested replacement for the meeting exercise in [Before you post the class photo](https://kidsbeforeclicks.au/teachers-photo-check/). Use this fictional example without discussing real families.

**0–2 minutes · Read aloud.** Three children have finally built a bridge that holds a toy truck. A visiting photographer asks for a group shot for the open day flyer. One family accepts private learning updates only, one wants no photos and one permits public posts. A relief educator suggests taking the picture now and cropping it later. What do you say before anyone lifts a camera?

**2–5 minutes · Practise the handover.** “Please leave the camera down. Let’s keep everyone building. We can write about how they fixed the middle.” The lead teacher or room leader checks the current record for each child, purpose and audience. Brief relief staff and the visitor privately on what they may do, without explaining family circumstances. Check visitor arrangements and device rules with the principal or service director. If anything is unclear, pause. Cropping later would still mean taking the photo.

**5–8 minutes · Choose an update.** Try “The first bridge sagged. The children tried a support in the middle and the truck made it across.” Send individual notes through the approved channel. If permitted, photograph the bridge alone after play. Check for names, reflections and people behind it. For any permitted child photo, ask the child too and respect hesitation or refusal. Check the actual recipients before sending. If the app only offers a whole-room post, use a private note instead. Check permission for the work itself and seek fresh approval for flyer use.

**8–10 minutes · What if it went out?** A family reports a group photo in the online flyer. Who can restrict access now? Take the link and date privately, alert the principal or director promptly and follow local safety, incident and records procedures. Ask the publisher to withdraw the image and check other channels and printed copies. Confirm actions, outstanding copies and the next update with the family. Avoid promising complete deletion. Finish by naming the role that updates the record and briefs the next shift.

## Two WA checks

Public sources checked 19 December 2026, including the two campaign guides linked above. The guides supply the messages and fictional exercise. The official sources below cover different settings.

* **WA public schools.** WA Department of Education, [Students Online in Public Schools Procedures, §3.3.2](https://www.education.wa.edu.au/web/policies/-/students-online-in-public-schools-procedures), online edition checked on the date above. This departmental procedure requires site managers to confirm permission to publish student images or work and approve internet or intranet material with privacy and copyright clearance. Appendix F is a sample. Check the actual school form and visitor rules separately. This provision addresses publication and does not settle every capture or print decision.
* **WA early learning services under the National Quality Framework.** The WA Education and Care Regulatory Unit’s [implementation update](https://www.wa.gov.au/organisation/department-of-communities/education-and-care-regulatory-unit-latest-updates-and-changes-legislation) (11 November 2026) places electronic device changes at 1 November in WA. See [National Law (WA), Part 6A, s 175F](https://www.legislation.wa.gov.au/legislation/prod/filestore.nsf/FileURL/mrdoc_49956.pdf/%24FILE/Education%20and%20Care%20Services%20National%20Law%20%28WA%29%20-%20%5B00-c0-00%5D.pdf?OpenElement=#page=162) (1 November 2026). For example, the provision for a centre-based approved provider ties capture, storage and transmission to service-supplied devices and education and care purposes. Family day care has separate device provisions. Check the person’s role and any applicable exceptions before arranging a visit.
* **Early learning policy check.** [WA regulations, r 168(2)(ha), pp 196–197](https://www.legislation.wa.gov.au/legislation/prod/filestore.nsf/FileURL/mrcmp_50064.pdf/%24FILE/Education%20and%20Care%20Services%20National%20Law%20Regulations%20%28WA%29%20Compare%20%5B00-c0-02%5D%20-%20%5B00-d0-00%5D.pdf?OpenElement=#page=198) (official comparison to 9 December 2026) cover policies and procedures for parent authorisation to take, use and store images and videos, and handling through destruction. Ask to see that service’s policy. Family agreement alone cannot establish that a visitor’s device or promotional purpose is permitted.

Before local use, confirm the private contact, available audience settings, retention requirements and how changes reach visitors. No individual policy, vendor configuration or deletion outcome was tested. The coordinator still needs to approve placement and download wording.

## Rebuild and print check

Run here with uv and Poppler. Use A4 portrait at actual size.

```sh
uv run --no-project --with reportlab==4.4.3 python sheet.py
pdfinfo photo-choices.pdf
pdfinfo -url photo-choices.pdf
pdftotext photo-choices.pdf -
pdftoppm -gray -png -singlefile -scale-to 930 photo-choices.pdf proof
```

Inspected the greyscale render and extracted text. One A4 page, 13 pt body, clear margins, readable headings and footer, no clipping. Checked metadata and the single embedded public link. Both campaign guide URLs returned HTTP 200. The fixed PDF timestamp supports repeat builds. The PDF is untagged. No physical print or assistive technology test. No site files changed.
