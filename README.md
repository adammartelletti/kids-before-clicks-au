# Kids Before Clicks Australia

An independent, parent-led education project for Australian families, early learning services and schools.

[Visit the website](https://kidsbeforeclicks.au/) · [Read the campaign brief](BRIEF.md) · [Pick up a task](TODO.md) · [Contributor instructions](AGENTS.md)

**Need help with a threat?** Use the [Australian reporting guide](https://kidsbeforeclicks.au/online-coercion/). Keep children’s names, photos, account details and incident reports out of this public repository and its issues.

## Building the site

Use Python 3.10+ and Node.js 20+ from the repository root. No package installation, account or production key is needed.

```sh
python3 campaign/build-guides.py
python3 campaign/check-site.py
node campaign/test-film.cjs
node campaign/test-copy.cjs
node campaign/test-measurement.cjs
```

The [generator](campaign/build-guides.py) writes pages and the sitemap to [public](public). Edit [home.html](campaign/home.html), [footer.html](campaign/footer.html), [apps.json](campaign/apps.json) and the generator for content. CSS, JavaScript, images and downloads in public are direct inputs. Commit regenerated pages with their sources. GitHub checks builds on pushes and pull requests. Netlify serves only public. Publishing to GitHub and deploying the website are separate operations.

## Materials

- [Sit With Them school session](campaign/parent-campaign.md) and [family handout](campaign/sit-with-them.pdf)
- [Social drafts](campaign/social.md), [video one](campaign/01-next-video.md) and [video two](campaign/02-roblox.md)
- [Australian search priorities](campaign/search/README.md) and [school invitation templates](campaign/school-outreach-template.md)
- [Original proposal](campaign/founding-brief.md) and [formation meeting draft](campaign/formation.md). These record ideas, not evidence of registration.

The film and its poster belong to their respective rights holders. The site links to Deutsche Telekom’s original upload. Font licences are included for [Manrope](public/manrope-license.txt) and [Source Serif](public/source-serif-license.txt). Public access does not grant blanket reuse rights over third-party material.


## Campaign branding and profiles

The campaign name is Kids Before Clicks. The existing site remains at https://kidsbeforeclicks.au/ on Netlify; the domain is unchanged. The GoDaddy dashboard uses the campaign logo.

Facebook: [Kids Before Clicks](https://www.facebook.com/KidsBeforeClicks/)

YouTube: [Kids Before Clicks (@KidsBeforeClicks)](https://www.youtube.com/@KidsBeforeClicks)

LinkedIn: [Kids Before Clicks](https://www.linkedin.com/company/kids-before-clicks/)

The Facebook Page name appeared publicly as Kids Before Clicks after submission for review; final review status has not been independently verified. Recheck the website footer links against the current profiles. Social banner artwork still displays AUSTRALIA and needs a branding review.
