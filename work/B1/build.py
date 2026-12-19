"""Run with uv run build.py. Requires Chrome, Arial and Poppler."""
# /// script
# dependencies = ["playwright==1.66.1", "pypdf==7.4.2"]
# ///
from io import BytesIO
from pathlib import Path
from subprocess import check_output

from playwright.sync_api import sync_playwright
from pypdf import PdfReader, PdfWriter
from pypdf.generic import NameObject, BooleanObject, DictionaryObject

folder = Path(__file__).resolve().parent
target = folder / "photo-choices.pdf"
url = "https://kidsbeforeclicks.au/school-photo-consent/"
with sync_playwright() as automation:
    chrome = automation.chromium.launch(channel="chrome")
    print(chrome.version)
    page = chrome.new_page(viewport={"width": 320, "height": 720})
    page.goto(target.with_suffix(".html").as_uri())
    assert page.evaluate("document.documentElement.scrollWidth") <= 320
    page.keyboard.press("Tab")
    assert page.evaluate("document.activeElement.href") == url
    page.evaluate("document.activeElement.blur()")
    data = page.pdf(tagged=True, outline=True, prefer_css_page_size=True)
    chrome.close()

writer = PdfWriter(clone_from=BytesIO(data))
writer.pdf_header = "%PDF-1.7"
writer.pages[0][NameObject("/Tabs")] = NameObject("/S")
writer.root_object[NameObject("/ViewerPreferences")] = DictionaryObject({
    NameObject("/DisplayDocTitle"): BooleanObject(True)
})
writer.metadata = None
writer.add_metadata({"/Title": "Photo choices at school and childcare",
                     "/Author": "Kids Before Clicks Australia"})
writer.write(target)

# Check the saved file, including the structure order independently of the layout.
pdf = PdfReader(target)
root = pdf.root_object
assert root["/MarkInfo"]["/Marked"] and root["/Lang"] == "en-AU"
sheet, = pdf.pages
assert abs(sheet.mediabox.width - 595) < 1 and abs(sheet.mediabox.height - 842) < 1
annotation, = sheet["/Annots"]
assert annotation.get_object()["/A"]["/URI"] == url
assert sheet["/Tabs"] == "/S" and "/StructParent" in annotation.get_object()


def extract(path):
    return check_output(["pdftotext", path, "-"], text=True).split()


original = extract(folder.parent / "A2" / target.name)
assert extract(target) == original
tree = check_output(["pdfinfo", "-struct-text", target], text=True).splitlines()
roles = [line.strip().split()[0] for line in tree if line.strip().startswith(("H", "Link"))]
assert roles == ["H1"] + ["H2"] * 5 + ["Link"]
assert any(line.strip() == f"Object {annotation.idnum} 0" for line in tree)
# Poppler can join words at soft line wraps when reading marked content.
tagged = "".join(line.strip()[1:-1] for line in tree if line.strip().startswith('"'))
assert "".join(tagged.split()) == "".join(original)
print("A4, language, copy, tag order and link checks passed")
