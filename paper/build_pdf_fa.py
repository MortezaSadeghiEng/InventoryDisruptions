"""Build the Persian PDF of Paper 1.

Steps: assemble part1-4.md -> manuscript_fa.md; pandoc -> HTML (MathML);
convert digits to Persian outside Latin contexts; print to PDF with Chromium.
Usage: python3 build_fa.py
"""
import re
import subprocess
from bs4 import BeautifulSoup, NavigableString

HERE = "/home/claude/paper1_fa"
EN_MS = "/home/claude/paper1_drafts/manuscript_v1.md"

# ------------------------------------------------------------------ assemble
md = "".join(open(f"{HERE}/part{i}.md", encoding="utf-8").read() for i in (1, 2, 3, 4))
md = md.replace(r" \approx 728 \text{ units},$$", r" \approx 728,$$")

# reading order in RTL prose: mean first, then the half-width
def fix_pm(m):
    a, b = float(m.group(1)), float(m.group(2))
    return f"{m.group(2)} ± {m.group(1)}" if a < b else m.group(0)
paras = md.split("\n")
paras = [p if p.startswith("|") else re.sub(r"(\d+\.\d+) ± (\d+\.\d+)", fix_pm, p) for p in paras]
md = "\n".join(paras)

# English reference list, unchanged
refs = open(EN_MS, encoding="utf-8").read().split("## References", 1)[1].strip()
md += "\n\n## منابع\n\n::: {.refs}\n" + refs + "\n:::\n"
open(f"{HERE}/manuscript_fa.md", "w", encoding="utf-8").write(md)

# ------------------------------------------------------------------ figures
FA = str.maketrans("0123456789", "۰۱۲۳۴۵۶۷۸۹")
cap = dict(re.findall(r"\*\*Fig\. (\d)\.\*\* (.+)", md))
md = re.sub(r"## شرح شکل‌ها\n.*?(?=## پیوست الف)", "", md, flags=re.S)
anchors = {
    "1": ("را به فرایندهای قطعی و جهش نسبت می‌دهیم.", "fig1_validation.png", 80),
    "2": ("و 85 درصد در S3c.", "fig2_policies.png", 100),
    "3": ("بنابراین این نتیجه ویژگی فرایند اختلال است و نه سیاست.", "fig3_safety_stock.png", 100),
    "4": ("در بخش ۶.۳ بحث می‌شوند.", "fig4_levers.png", 100),
    "5": ("مگر آن‌که پشتیبان تقریباً به ارزانی تأمین‌کنندهٔ اصلی باشد.", "fig5_tornado.png", 75),
}
for n, (anchor, img, w) in anchors.items():
    assert md.count(anchor) == 1, anchor
    block = (f'\n\n<figure><img src="{img}" style="width:{w}%">'
             f'<figcaption><b>شکل {n.translate(FA)}.</b> {cap[n]}</figcaption></figure>\n\n')
    md = md.replace(anchor, anchor + block)

# title block
lines = md.split("\n")
title, author = lines[0].lstrip("# ").strip(), lines[2].strip()
body_md = "\n".join(lines[4:])
open(f"{HERE}/body_fa.md", "w", encoding="utf-8").write(body_md)
html_body = subprocess.run(["pandoc", f"{HERE}/body_fa.md", "-f", "markdown", "-t", "html5", "--mathml"],
                           capture_output=True, text=True, check=True).stdout

# ------------------------------------------------------------------ Persian digits
LAT = re.compile(r"[A-Za-z]")
NUM = re.compile(r"\d[\d,.]*\d|\d")
ARAB = re.compile(r"[\u0600-\u06FF]")

def latin_context(s, i, j):
    # digits glued to Latin letters (S1, S3c, E0, M2, COVID?)
    k = i - 1
    while k >= 0 and (s[k].isspace() or s[k] == "="):
        k -= 1
    if k >= 0 and LAT.match(s[k]) and (i - k) <= 3:
        return True
    if j < len(s) and LAT.match(s[j]):
        return True
    # inside a parenthesis group that holds Latin text, or that follows a Latin word
    ps = s.rfind("(", 0, i)
    pe = s.find(")", j)
    if ps != -1 and pe != -1 and s.rfind(")", 0, i) < ps:
        if LAT.search(s[ps:pe]) and not ARAB.search(s[ps:pe]):
            return True
        q = ps - 1
        while q >= 0 and s[q].isspace():
            q -= 1
        if q >= 0 and (LAT.match(s[q]) or s[q] == "."):
            return True
    return False

def to_fa(tok):
    out = []
    for c in tok:
        out.append({".": "٫", ",": "٬"}.get(c, c.translate(FA)))
    return "".join(out)

def convert(s):
    res, last = [], 0
    for m in NUM.finditer(s):
        i, j = m.span()
        res.append(s[last:i])
        res.append(m.group(0) if latin_context(s, i, j) else to_fa(m.group(0)))
        last = j
    res.append(s[last:])
    out = "".join(res)
    return re.sub(r"([۰-۹])%", r"\1٪", out)

soup = BeautifulSoup(html_body, "html.parser")
for refs_div in soup.select("div.refs"):
    refs_div["dir"] = "ltr"
for node in list(soup.find_all(string=True)):
    if node.find_parent(["math", "code"]) or node.find_parent("div", class_="refs"):
        continue
    new = convert(str(node))
    # isolate Latin parenthetical groups so bidi keeps them intact
    parts = re.split(r"(\((?=[^()]*[A-Za-z])[^()\u0600-\u06FF]*\))", new)
    if len(parts) > 1:
        frag = BeautifulSoup("", "html.parser")
        for k, part in enumerate(parts):
            if k % 2 == 1:
                sp = soup.new_tag("span", attrs={"dir": "ltr", "class": "ltr nw" if len(part) <= 14 else "ltr"})
                sp.string = part
                frag.append(sp)
            elif part:
                frag.append(NavigableString(part))
        node.replace_with(frag)
    else:
        node.replace_with(NavigableString(new))
for m in soup.find_all("math"):
    m["dir"] = "ltr"

css = """
@page { size: A4; margin: 24mm 22mm 22mm 22mm; }
html { direction: rtl; }
body { font-family: 'Vazirmatn', sans-serif; font-size: 10.5pt; line-height: 1.95;
       text-align: justify; color: #111; }
h1.title { font-size: 17pt; line-height: 1.6; text-align: center; margin: 0 0 10pt; }
.authors { text-align: center; font-size: 10.5pt; margin-bottom: 4pt; }
.date { text-align: center; font-size: 9.5pt; color: #555; margin-bottom: 18pt; }
h2 { font-size: 13pt; margin: 18pt 0 6pt; break-after: avoid; }
h3 { break-after: avoid; }
h3 { font-size: 11pt; margin: 14pt 0 4pt; }
p { margin: 0 0 7pt; }
table { border-collapse: collapse; margin: 6pt auto 12pt; font-size: 8.8pt; line-height: 1.6;
        page-break-inside: avoid; }
th, td { padding: 3pt 6pt; text-align: center; }
thead th { border-top: 1.2px solid #111; border-bottom: 0.8px solid #111; }
tbody tr:last-child td { border-bottom: 1.2px solid #111; }
figure { margin: 10pt 0 12pt; text-align: center; page-break-inside: avoid; }
figure img { max-width: 100%; }
figcaption { font-size: 9pt; line-height: 1.7; text-align: justify; margin-top: 4pt; }
.ltr { unicode-bidi: isolate; }
.nw { white-space: nowrap; }
math { font-size: 1.05em; direction: ltr; unicode-bidi: isolate; }
math[display="block"] { margin: 8pt 0; direction: ltr; }
div.refs { direction: ltr; text-align: left; font-family: 'Liberation Serif', serif;
           font-size: 9.5pt; line-height: 1.5; }
div.refs p { padding-left: 1.6em; text-indent: -1.6em; margin-bottom: 5pt; }
strong + table, p:has(+ table) { page-break-after: avoid; }
"""
doc = f"""<!doctype html><html lang="fa" dir="rtl"><head><meta charset="utf-8">
<title>{title}</title><style>{css}</style></head><body>
<h1 class="title">{title}</h1>
<div class="authors">{author}</div>
<div class="date">پیش‌نویس، آبان ۱۴۰۵ (اکتبر ۲۰۲۶)</div>
{str(soup)}
</body></html>"""
open(f"{HERE}/paper_fa.html", "w", encoding="utf-8").write(doc)

js = f"""
const {{chromium}} = require('playwright');
(async () => {{
  const b = await chromium.launch();
  const p = await b.newPage();
  await p.goto('file://{HERE}/paper_fa.html', {{waitUntil: 'networkidle'}});
  await p.pdf({{path: '{HERE}/Paper1_Inventory_Disruptions_draft1_FA.pdf', format: 'A4',
    printBackground: true, displayHeaderFooter: true,
    headerTemplate: '<div></div>',
    footerTemplate: '<div style="width:100%;text-align:center;font-size:8pt;font-family:Vazirmatn FD"><span class="pageNumber"></span></div>',
    margin: {{top: '24mm', bottom: '22mm', left: '22mm', right: '22mm'}} }});
  await b.close();
}})();
"""
open(f"{HERE}/print.js", "w").write(js)
subprocess.run(["node", f"{HERE}/print.js"], check=True)
print("PDF written")
