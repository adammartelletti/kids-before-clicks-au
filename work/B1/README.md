# B1 · Photo choices at school and childcare

Offer [Photo choices at school and childcare (tagged PDF, one A4 page)](photo-choices.pdf) beside the first message in the [family guide](https://kidsbeforeclicks.au/school-photo-consent/). Keep the messages available as reflowable text. The [standalone HTML](photo-choices.html) is the editable copy and can also be opened offline.

## Source and scope

Checked 19 December 2026. The wording matches the [A2 sheet](../A2/photo-choices.pdf) for WA families. See [A2’s source notes and limitations](../A2/README.md) for the distinction between WA public schools and early learning services. This conversion adds no policy claims. Families can adapt the requests and ask their school or service how to record them. The single printed address and PDF link point to the same family guide above. A direct GET returned HTTP 200 with the expected school and daycare photo consent title.

## Rebuild and check

From this directory use uv, Google Chrome, Arial and Poppler. Tested with Chrome 159 on macOS. Use A4 portrait at actual size for the PDF. If printing from HTML, disable browser headers and footers. Font substitutions or browser changes can affect wrapping.

```sh
uv run build.py
pdfinfo photo-choices.pdf
pdfinfo -struct-text photo-choices.pdf
pdfinfo -url photo-choices.pdf
pdffonts photo-choices.pdf
pdftoppm -gray -png -singlefile -scale-to 930 photo-choices.pdf /tmp/photo-choices-proof
```

- The [build script](build.py) checked the HTML at 320 CSS pixels for horizontal overflow and keyboard focus on the guide link. The ink and teal text colours on white have contrast ratios of 14.45 to 1 and 7.09 to 1.
- The saved PDF passed checks for a single A4 page, Australian English, marked content, one H1 followed by five H2s, structure-based tab order and a tagged link referencing the correct annotation. Extracted words matched A2. The tag tree text matched in sequence ignoring whitespace. Poppler can join words at soft wraps in its structure dump.
- Inspected the greyscale proof, including the urgent removal message and underlined address. The 13 pt body and footer fit without clipping. Checked document title, author, URL and embedded font subsets with Unicode mappings.

No physical print, screen reader session or formal PDF/UA audit was performed. Check spoken pauses at line breaks and link navigation with assistive technology before claiming conformance. The coordinator still needs to approve placement and download wording. No site files changed.
