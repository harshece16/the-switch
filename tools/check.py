#!/usr/bin/env python3
"""Check every lesson file before it is merged. No dependencies: python3 tools/check.py [files...]
With no arguments it checks lessons/, more/ and scenes/. The same file runs in CI and again on the maintainer's side
before a merged change reaches the site, so a pull request cannot switch it off.
The files are HTML fragments pasted into a web page and a PDF, so the check is strict about what markup may appear."""
import pathlib, re, sys
from html.parser import HTMLParser

ROOT = pathlib.Path(__file__).resolve().parent.parent
DIRS = ("lessons", "more", "scenes")
TAGS = set("""p b i code pre br sup span div blockquote h2 h3 h4 ol ul li table thead tbody tr th td figure figcaption
svg g defs marker rect line path polyline polygon circle ellipse text tspan""".split())
ATTRS = set("""class id style start colspan role aria-label data-s data-after viewbox x y x1 y1 x2 y2 cx cy r rx ry d
points width height fill stroke stroke-width stroke-dasharray font-size font-weight font-style text-anchor transform
marker-start marker-end refx refy markerwidth markerheight orient""".split())
CLASSES = set("""lede callout warn example ask verdict tag num box sources src levels for fig sm big scene
ln ac fl fa fill dash solid thick c-beh c-code c-go c-miss c-mute c-sd c-ink""".split())  # the ones the site and the PDF style
VOID = {"br"}
OPTIONAL_END = {"p", "li", "td", "th", "tr", "thead", "tbody"}  # HTML lets these close themselves
STYLE_BAD = re.compile(r"url\s*\(|expression\s*\(|@import|javascript:|behavior\s*:|position\s*:\s*(?:fixed|absolute|sticky)|\\", re.I)
VALUE_BAD = re.compile(r"javascript:|data:|&#|<|>|url\s*\((?!#[\w-]+\))", re.I)  # url(#marker) only: nothing is fetched
HEAD = re.compile(r"<!-- title: [^|<>]+ \| blurb: [^<>]+ -->\n")  # plain text: both are printed on the site
# Editorial rules (CONTRIBUTING.md): forums are not sources, no hearsay, no promise of an offer.
WORDS = re.compile(r"geeksforgeeks|\bblind\b(?! spots?)|teamblind|glassdoor|leetcode discuss|hello ?interview|prachub|bytebytego"
                   r"|candidates report|reported to|\bpass every round|\b(?:get|land)s? (?:a )?rs\.? ?1 ?cr|\bcrack(?:ed|ing|s)?\b"
                   r"|(?<!no )guarantee", re.I)
PRE_MAX = 78  # a code line longer than this runs off the printed page


class Walk(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=False)  # so a bare "<" in text can be told from &lt;
        self.bad, self.open, self.pre = [], [], None

    def err(self, msg):
        self.bad.append(f"line {self.getpos()[0]}: {msg}")

    def attrs(self, tag, attrs):
        for k, v in attrs:
            v = v or ""
            if k.startswith("on") or k not in ATTRS:
                self.err(f"<{tag}> attribute '{k}' is not allowed")
            elif k == "style" and STYLE_BAD.search(v):
                self.err(f"<{tag}> style may not use url(), @import, an escape or fixed/absolute position")
            elif VALUE_BAD.search(v):
                self.err(f"<{tag}> {k} has a value that is not allowed")
            elif k == "id" and (tag != "marker" or not re.fullmatch(r"[A-Za-z][\w-]*", v)):
                self.err("id is for an SVG <marker> only (the page's own script uses ids)")
            elif k == "class" and set(v.split()) - CLASSES:
                self.err(f"<{tag}> class '{' '.join(sorted(set(v.split()) - CLASSES))}' is not one STYLE.md lists")

    def handle_starttag(self, tag, attrs):
        if tag not in TAGS:
            return self.err(f"<{tag}> is not allowed (STYLE.md lists the tags)")
        self.attrs(tag, attrs)
        if tag not in VOID:
            self.open.append((tag, self.getpos()[0]))
        if tag == "pre":
            self.pre = ""

    def handle_startendtag(self, tag, attrs):
        if tag not in TAGS:
            return self.err(f"<{tag}/> is not allowed (STYLE.md lists the tags)")
        self.attrs(tag, attrs)

    def handle_endtag(self, tag):
        if tag in VOID:
            return
        while self.open and self.open[-1][0] != tag and self.open[-1][0] in OPTIONAL_END:
            self.open.pop()
        if not self.open or self.open[-1][0] != tag:
            return self.err(f"</{tag}> closes nothing" if not self.open else f"</{tag}> where </{self.open[-1][0]}> (opened on line {self.open[-1][1]}) was expected")
        self.open.pop()
        if tag == "pre":
            for ln in (self.pre or "").split("\n"):
                if len(ln) > PRE_MAX:
                    self.err(f"code line is {len(ln)} characters, the limit is {PRE_MAX}: {ln[:40]}...")
            self.pre = None

    def handle_data(self, data):
        if "<" in data:  # pasted into a page, a stray "<" could swallow the markup after it
            self.err('a "<" in text must be written &lt;')
        if self.pre is not None:
            self.pre += data

    def handle_entityref(self, name):
        if self.pre is not None:
            self.pre += "x"  # &lt; prints as one character

    handle_charref = handle_entityref

    def handle_decl(self, decl):
        self.err("a doctype is not allowed: the file is a fragment")

    def handle_pi(self, data):
        self.err("<? ... ?> is not allowed")

    def unknown_decl(self, data):
        self.err("<![ ... ]> is not allowed")


def check(path: pathlib.Path) -> list:
    """Problems in one file, as strings; an empty list means it passes."""
    kind = path.parent.name
    try:
        t = path.read_text(encoding="utf-8")
    except UnicodeDecodeError:
        return ["not UTF-8 text"]
    bad = ["a control character (not tab or newline)"] if re.search(r"[\x00-\x08\x0b\x0c\x0e-\x1f\x7f]", t) else []
    if not re.fullmatch(r"[a-z0-9][a-z0-9-]*\.html", path.name):
        bad.append("file name: lower-case letters, digits and hyphens, ending .html")
    body = t
    if kind == "scenes":
        if not re.match(r'<figure class="scene" data-after="[a-z0-9-]+">', t):
            bad.append('a scene starts with <figure class="scene" data-after="the-heading-it-follows">')
    else:
        m = HEAD.match(t)
        if not m:
            bad.append("line 1 must be: <!-- title: The title | blurb: One or two sentences. -->")
        body = "\n" * (m.group(0).count("\n") if m else 0) + t[m.end() if m else 0:]
    if "<!--" in body:
        bad.append("comments are not allowed after line 1")
        body = re.sub(r"<!--.*?(?:-->|\Z)", lambda c: "\n" * c.group(0).count("\n"), body, flags=re.S)
    w = Walk()
    w.feed(body)
    w.close()
    bad += w.bad
    bad += [f"<{tag}> opened on line {ln} is never closed" for tag, ln in w.open if tag not in OPTIONAL_END]
    prose = re.sub(r"<svg.*?</svg>|<[^>]+>", " ", t, flags=re.S)
    bad += [f"'{m.group(0)}' is on the list of words the source does not use (CONTRIBUTING.md)" for m in WORDS.finditer(prose)]
    if kind == "lessons" and re.match(r"ch\d\d-", path.name):
        if "Read this if you are" not in t:
            bad.append('a lesson opens with its "Read this if you are" strip (STYLE.md)')
        if '<h2 class="src">Sources</h2>' not in t:
            bad.append('a lesson ends with <h2 class="src">Sources</h2> and its numbered sources (STYLE.md)')
    return bad


def check_readme_table() -> list:
    """Check that README.md table matches actual files in lessons/ and more/."""
    bad = []
    readme_path = ROOT / "README.md"
    if not readme_path.exists():
        bad.append("README.md not found")
        return bad

    readme_content = readme_path.read_text()
    files_in_table = set()

    # Extract all backticked file paths from table rows (lessons/ and more/ columns)
    for line in readme_content.split('\n'):
        if not line.startswith('|'):
            continue
        for match in re.finditer(r'`(lessons/[^`]+|more/[^`]+)\.html`', line):
            files_in_table.add(f"{match.group(1)}.html")

    # Get all actual files
    actual_lessons = set(f'lessons/{f.name}' for f in (ROOT / 'lessons').glob('*.html'))
    actual_more = set(f'more/{f.name}' for f in (ROOT / 'more').glob('*.html'))
    actual_files = actual_lessons | actual_more

    # Check files in table that don't exist
    for f in sorted(files_in_table - actual_files):
        bad.append(f"README.md lists {f} but it does not exist")

    # Check files that exist but are not in table
    for f in sorted(actual_files - files_in_table):
        bad.append(f"{f} exists but is not in README.md table")

    return bad


def main(argv):
    files = [pathlib.Path(a).resolve() for a in argv] or sorted(f for d in DIRS for f in (ROOT / d).glob("*") if f.is_file())
    if not files:
        sys.exit("no files to check")
    n = 0
    for f in files:
        if f.parent.name not in DIRS:
            print(f"{f}: not in lessons/, more/ or scenes/")
            n += 1
            continue
        for b in check(f):
            print(f"{f.parent.name}/{f.name}: {b}")
            n += 1
    if not argv:  # the whole tree: the README's lesson table too
        for b in check_readme_table():
            print(b)
            n += 1
    print(f"{len(files)} file(s) checked, {n} problem(s)")
    return 1 if n else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
