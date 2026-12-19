"""Run from repo root. Compare all fields and section boundaries offline."""
import json
from html import escape
from pathlib import Path
import re

rows = json.loads(Path("campaign/apps.json").read_text())
page = Path("public/school-apps/index.html").read_text()
groups = re.findall(r'<h2>([^<]+)</h2><dl class="apps">(.*?)</dl>', page, re.S)
expected = [
    ("Early learning and childcare in Australia", 9),
    ("Other early learning platforms, including overseas services", 7),
    ("School journals, notices and photo management", 8),
]
assert len(rows) == len({row[0] for row in rows}) == len({row[3] for row in rows}) == 24
assert len(groups) == len(expected)
report = ["| Row | Listing and provider source | Role |", "|---:|---|---|"]
roles = (["Early learning"] * 7 + ["Childcare administration"] * 2
         + ["Other early learning"] * 7 + ["School journal or story"] * 2
         + ["School portal or notices"] * 5 + ["Photo management"])
start = 0
for (heading, body), (title, count) in zip(groups, expected):
    assert heading == title
    items = []
    for i in range(start, start + count):
        name, use, question, url = rows[i]
        assert url.startswith("https://")
        report.append(f"| {i+1} | [{name}]({url}) | {roles[i]} |")
        items.append((name.lower(), f'<dt><a href="{escape(url)}">{escape(name)}</a></dt>'
                      f'<dd>{escape(use)}<br><strong>Ask</strong> “{escape(question)}”</dd>'))
    assert body == "".join(item for _, item in sorted(items)), title
    start += count
assert "\n".join(report) in Path("work/A4/README.md").read_text()
print("24 unique listings match the report and built directory (9/7/8).")
