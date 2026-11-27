#!/usr/bin/env python3
"""Generate share-preview images (Open Graph / Twitter cards) for the site.

    python3 scripts/make_og_images.py

Writes one 1200x630 PNG per page to assets/og/<slug>.png, where <slug> is the page URL
with slashes turned into dashes ("/papers/trust/" -> "papers-trust", "/" -> "home").
_includes/seo.html picks the matching image automatically.

Re-run it after adding or renaming a paper, post or page, then commit assets/og/.
Needs only Python 3 and Ghostscript (`gs`); no Python packages.
"""
import glob
import os
import re
import subprocess
import sys
import tempfile

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "assets", "og")
W, H = 1200, 630

NAME = "Miquel Miró Nicolau"
AFFILIATION = "Assistant Lecturer · UIB"

# Fixed pages: (url, kicker, title, subtitle)
PAGES = [
    ("/", AFFILIATION, NAME, "Explainable AI · fidelity · trust · medical imaging"),
    ("/papers/", "Papers", "Papers", "Research on explainable artificial intelligence"),
    ("/teaching/", "Teaching", "Teaching", "Courses at the Universitat de les Illes Balears"),
    ("/teaching/21722/", "Course · 21722", "Artificial Intelligence", "Universitat de les Illes Balears"),
    ("/paper-club/", "Paper Reading Club", "Paper Reading Club", "Our research group reads and discusses a recent paper"),
    ("/posts/", "News", "News", "Updates and appearances in press, radio and TV"),
    # Catalan version
    ("/ca/", "Professor ajudant doctor · UIB", NAME, "IA explicable · fidelitat · confiança · imatge mèdica"),
    ("/ca/papers/", "Articles", "Articles", "Recerca en intel·ligència artificial explicable"),
    ("/ca/teaching/", "Docència", "Docència", "Assignatures a la Universitat de les Illes Balears"),
    ("/ca/teaching/21722/", "Assignatura · 21722", "Intel·ligència Artificial", "Universitat de les Illes Balears"),
    ("/ca/paper-club/", "Club de lectura", "Club de lectura d’articles", "El grup de recerca llegeix i comenta un article recent"),
    ("/ca/posts/", "Notícies", "Notícies", "Novetats i aparicions a la premsa, la ràdio i la televisió"),
]

TYPE_LABEL = {"journal": "Journal article", "conference": "Conference paper", "preprint": "Preprint"}


def front_matter(path):
    text = open(path, encoding="utf-8").read()
    m = re.match(r"---\n(.*?)\n---", text, re.S)
    fm = m.group(1) if m else ""

    def field(name):
        f = re.search(rf"^{name}:\s*(.+?)\s*(?:#.*)?$", fm, re.M)
        if not f:
            return ""
        v = f.group(1).strip()
        if len(v) >= 2 and v[0] == v[-1] and v[0] in "\"'":
            v = v[1:-1]
        return v

    return field


def collect():
    items = [dict(url=u, kicker=k, title=t, sub=s) for u, k, t, s in PAGES]
    for path in sorted(glob.glob(os.path.join(ROOT, "_papers", "*.md"))):
        f = front_matter(path)
        slug = os.path.splitext(os.path.basename(path))[0]
        year = f("date")[:4]
        kicker = TYPE_LABEL.get(f("pub_type"), "Paper") + (f" · {year}" if year else "")
        items.append(dict(url=f"/papers/{slug}/", kicker=kicker, title=f("title"), sub=f("venue")))
    for path in sorted(glob.glob(os.path.join(ROOT, "_posts", "*.md"))):
        f = front_matter(path)
        slug = os.path.splitext(os.path.basename(path))[0]
        y, mo, d = slug.split("-")[:3]
        months = "January February March April May June July August September October November December".split()
        items.append(dict(url=f"/posts/{slug}/", kicker=f"News · {int(d)} {months[int(mo) - 1]} {y}",
                          title=f("title"), sub="miquelmn.github.io"))
    return items


def slug_for(url):
    s = url.strip("/").replace("/", "-")
    return s or "home"


def shorten(s, n):
    """Cut at a word boundary and add an ellipsis if longer than n characters."""
    return s if len(s) <= n else s[:n].rsplit(" ", 1)[0].rstrip(",;:") + "…"


def ps_string(s):
    """Latin-1 PostScript string literal; characters outside Latin-1 are simplified."""
    for a, b in {"—": "-", "–": "-", "‘": "'", "’": "'", "“": '"', "”": '"', "…": "..."}.items():
        s = s.replace(a, b)
    out = []
    for ch in s.encode("latin-1", "replace"):
        c = chr(ch)
        if c in "\\()":
            out.append("\\" + c)
        elif ch < 32 or ch > 126:
            out.append("\\%03o" % ch)
        else:
            out.append(c)
    return "(" + "".join(out) + ")"


PS_PROLOGUE = r"""
/reencode { exch findfont dup length dict begin
  { 1 index /FID ne { def } { pop pop } ifelse } forall
  % ISOLatin1Encoding maps "-" to a minus sign; use a real hyphen
  /Encoding ISOLatin1Encoding 256 array copy dup 45 /hyphen put def
  currentdict end definefont pop } bind def
/Helvetica-Bold /HB reencode
/Helvetica /HR reencode
/concatstrings { exch dup length 2 index length add string dup dup 4 2 roll copy length
  4 -1 roll putinterval } bind def
/splitwords { [ exch { ( ) search { exch pop exch } { exit } ifelse } loop ] } bind def
/wraplines { /maxw exch def /ws exch def /cur () def
  [ ws { /w exch def
      cur length 0 eq { /try w def } { /try cur ( ) concatstrings w concatstrings def } ifelse
      try stringwidth pop maxw gt cur length 0 gt and { cur /cur w def } { /cur try def } ifelse
    } forall cur ] } bind def
% str maxw maxlines startsize minsize -> lines size
/fit { /minsz exch def /sz exch def /maxl exch def /mw exch def /s exch def
  { /HB sz selectfont s splitwords mw wraplines /ls exch def
    ls length maxl le sz minsz le or { exit } if /sz sz 4 sub def } loop
  ls sz } bind def
% tracked uppercase label: str size x y
/label { moveto dup 0.14 mul exch /HR exch selectfont 0 3 -1 roll ashow } bind def
"""


def page_ps(item):
    big = item["url"] == "/"
    return PS_PROLOGUE + f"""
% background
1 setgray 0 0 {W} {H} rectfill
0 setgray 1.5 setlinewidth

% top strip: name | kicker
/HB 22 selectfont
64 584 moveto {ps_string(NAME)} show
{ps_string(NAME)} stringwidth pop 64 add 30 add /rx exch def
rx 558 moveto rx {H} lineto stroke
0.0 setgray {ps_string(item['kicker'].upper())} 17 rx 30 add 586 label
0 558 moveto {W} 558 lineto stroke

% title: as large as fits in {3 if big else 4} lines
{ps_string(item['title'])} {1000 if big else 1020} {3 if big else 4} {124 if big else 84} 44 fit
/sz exch def /ls exch def
/y 500 sz 0.8 mul sub def
0 setgray /HB sz selectfont
ls {{ 64 y moveto show /y y sz 1.0 mul sub def }} forall

% bottom rule + subtitle
0 setgray 0 96 moveto {W} 96 lineto stroke
0.42 setgray /HR 24 selectfont
64 44 moveto {ps_string(shorten(item['sub'], 70))} show

% red circle on the bottom rule (the site's single accent)
0.882 0.145 0.106 setrgbcolor
newpath 1112 96 64 0 360 arc closepath fill
showpage
"""


def render(item, tmp):
    ps = os.path.join(tmp, "card.ps")
    big_png = os.path.join(tmp, "card.png")
    out = os.path.join(OUT, slug_for(item["url"]) + ".png")
    open(ps, "w", encoding="latin-1").write(page_ps(item))
    subprocess.run(["gs", "-q", "-dSAFER", "-dBATCH", "-dNOPAUSE", "-sDEVICE=png16m", "-r144",
                    f"-dDEVICEWIDTHPOINTS={W}", f"-dDEVICEHEIGHTPOINTS={H}", "-dFIXEDMEDIA",
                    "-dTextAlphaBits=4", "-dGraphicsAlphaBits=4", f"-sOutputFile={big_png}", ps],
                   check=True)
    # render at 2x for crisp edges, then scale to 1200x630
    subprocess.run(["sips", "-z", str(H), str(W), big_png, "--out", out],
                   check=True, stdout=subprocess.DEVNULL)
    return out


def main():
    os.makedirs(OUT, exist_ok=True)
    items = collect()
    with tempfile.TemporaryDirectory() as tmp:
        for item in items:
            print(os.path.relpath(render(item, tmp), ROOT))
    print(f"{len(items)} images written to assets/og/")


if __name__ == "__main__":
    if subprocess.run(["which", "gs"], capture_output=True).returncode != 0:
        sys.exit("Ghostscript (gs) is required: brew install ghostscript")
    main()
