"""Build the PDF of the manuscript (pandoc 3.1 + XeLaTeX).
Steps: python build_pdf.py; pandoc paper.md -s -o paper.tex --lua-filter=refs.lua -H header.tex -V geometry:a4paper,margin=2.5cm -V fontsize=11pt -V linestretch=1.15;
then insert "\\newif\\ifPDFTeX\\newif\\ifLuaTeX" before \\documentclass, delete \\usepackage{lmodern} (old TeX Live), and run xelatex twice.
header.tex and refs.lua are given at the end of this file as comments."""
import re
s = open('/home/claude/paper1_drafts/manuscript_v1.md').read()

# drop draft note line and the separate captions section (captions go under the figures)
s = s.replace("*Manuscript draft 1, 2026-10-25.*\n\n", "")
cap = {}
m = re.search(r"## Figure captions\n\n(.*?)\n## Appendix A", s, re.S)
for c in re.findall(r"\*\*Fig\. (\d)\.\*\* (.+)", m.group(1)):
    cap[c[0]] = c[1].strip()
s = s[:m.start()] + "## Appendix A" + s[m.end():]

def fig(n, name, width="100%"):
    return f"\n\n![**Fig. {n}.** {cap[n]}]({name}){{width={width}}}\n\n"

def after(anchor, text):
    global s
    i = s.index(anchor) + len(anchor)
    s = s[:i] + text + s[i:]

after("attribute departures from the analytical values in scenarios S1 to S3c to the outage and surge processes.", fig("1", "fig1_validation.png", "85%"))
after("about 90% in S3, and 85% in S3c.", fig("2", "fig2_policies.png"))
after("so the result is a property of the disruption process and not of the policy.", fig("3", "fig3_safety_stock.png"))
after("which Section 6.3 discusses.", fig("4", "fig4_levers.png"))
after("unless the backup is almost as cheap as the main supplier.", fig("5", "fig5_tornado.png", "75%"))

# title/author block handled by pandoc metadata
lines = s.split("\n")
title = lines[0].lstrip("# ").strip()
author = lines[2].strip()
body = "\n".join(lines[4:])
# APA hanging indent for references
body = body.replace("## References\n", "## References\n\n::: {.refs}\n", 1) + "\n:::\n"
meta = f"""---
title: "{title}"
author: "{author}"
date: "Draft, October 2026"
---

"""
open("paper.md", "w").write(meta + body)
print("ok", len(body.split()))

# ---- PDF-only typography: proper math for symbols and the two formulas
t = open("paper.md").read()
head, rest = t.split("\n---\n", 1)
rest = rest.replace(
 "Q* = (2·365·μ_D·K / H)^½ ≈ 2,417 units",
 r"$Q^* = \sqrt{2\cdot 365\,\mu_D K / H} \approx 2{,}417$ units")
rest = rest.replace(
 "s = μ_D·L + k·σ_LTD, with σ_LTD = (L·σ_D² + μ_D²·σ_L²)^½ ≈ 728 units,",
 r"$$s = \mu_D L + k\,\sigma_{LTD}, \qquad \sigma_{LTD} = \sqrt{L\,\sigma_D^2 + \mu_D^2\,\sigma_L^2} \approx 728 \text{ units},$$")
rest = rest.replace("S = μ_D·(L + R) + k·σ_(L+R)", r"$S = \mu_D (L + R) + k\,\sigma_{L+R}$")
rest = rest.replace("σ_(L+R)", r"$\sigma_{L+R}$")
rest = rest.replace("λ·(μ_D·D − SS)", r"$\lambda(\mu_D D - SS)$")
rest = rest.replace("Δ = f·μ_D·D", r"$\Delta = f\,\mu_D D$")
rest = rest.replace("μ_D·D", r"$\mu_D D$")
rest = rest.replace("λ·D", r"$\lambda D$")
for a, b in [("σ_LTD", r"$\sigma_{LTD}$"), ("μ_D", r"$\mu_D$"), ("σ_L", r"$\sigma_L$"),
             ("σ_D", r"$\sigma_D$"), ("λ_s", r"$\lambda_s$"), ("T_s", r"$T_s$"), ("L_b", r"$L_b$"),
             ("Q*", r"$Q^*$")]:
    rest = rest.replace(a, b)
rest = rest.replace("∈", r"$\in$")
# keep each table caption with its table
rest = re.sub(r"\n\*\*Table (\d)\.\*\*", r"\n\\needspace{12\\baselineskip}\n**Table \1.**", rest)
open("paper.md", "w").write(head + "\n---\n" + rest)
print("math ok")

# ---- header.tex
# \usepackage{fontspec}
# \setmainfont{Liberation Serif}
# \setsansfont{DejaVu Sans}
# \usepackage{microtype}
# \usepackage{hanging}
# \usepackage{etoolbox}
# \AtBeginEnvironment{longtable}{\footnotesize}
# \usepackage{caption}
# \captionsetup{font=small,labelformat=empty,justification=justified,singlelinecheck=false}
# \usepackage{titlesec}
# \titleformat{\section}{\large\bfseries}{}{0em}{}
# \titleformat{\subsection}{\normalsize\bfseries}{}{0em}{}
# \usepackage{fancyhdr}
# \pagestyle{fancy}\fancyhf{}\renewcommand{\headrulewidth}{0pt}
# \fancyfoot[C]{\footnotesize\thepage}
# \setlength{\parskip}{4pt}
# \usepackage{float}
# \floatplacement{figure}{H}
# \usepackage{needspace}
# \setmathfont{Latin Modern Math}
# ---- refs.lua
# function Div(el)
#   if el.classes:includes("refs") then
#     table.insert(el.content, 1, pandoc.RawBlock("latex", "\\begin{hangparas}{1.5em}{1}\\small"))
#     table.insert(el.content, pandoc.RawBlock("latex", "\\end{hangparas}"))
#     return el.content
#   end
# end
