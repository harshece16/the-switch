#!/usr/bin/env python3
"""Show one lesson, "more" part or scene in your browser: python3 tools/preview.py lessons/ch04-recruiter-call.html
It writes preview.html at the top of the repo (git ignores it). The look is close to the site's, not the same."""
import pathlib, sys, webbrowser

ROOT = pathlib.Path(__file__).resolve().parent.parent
if len(sys.argv) != 2:
    sys.exit(__doc__)
src = pathlib.Path(sys.argv[1])
css = (ROOT / "tools" / "preview.css").read_text()
out = ROOT / "preview.html"
out.write_text(f'<!doctype html><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">'
               f"<title>{src.name}</title><style>{css}</style><main>{src.read_text(encoding='utf-8')}</main>", encoding="utf-8")
print(out)
webbrowser.open(out.as_uri())
