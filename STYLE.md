# How a lesson is written

A lesson is one HTML fragment: no `<html>`, `<head>` or `<body>`. The same file is pasted into a page of the site and
set as a chapter of the PDF, so it uses a small, fixed set of tags. `python3 tools/check.py` enforces everything
marked **(checked)**; `python3 tools/preview.py lessons/<file>.html` shows the result.

| Folder | What is in it |
|---|---|
| `lessons/` | One file per lesson, as it prints in the PDF. |
| `more/` | Longer versions and extra worked problems that are on the site only (`<lesson>-more.html`). |
| `scenes/` | The site's step-by-step drawings, one file per lesson. |

## The file

Line 1 **(checked)**: `<!-- title: The recruiter call | blurb: One or two plain sentences on what the lesson covers. -->`
No other comments.

Then, in this order:

1. `<p class="lede">`: the subject in two or three sentences. What it is, not how to study it.
2. The level strip **(checked)**, so a reader knows whether to read, skim or skip:
   ```html
   <div class="callout levels"><span class="tag">Read this if you are</span>
   <p><b>Intern:</b> skim · <b>SDE-1:</b> read · <b>SDE-2:</b> read · <b>SDE-3:</b> read · <b>Staff:</b> read · <b>Principal:</b> skip</p>
   <p>Skim means: the lede and the table of questions.</p></div>
   ```
3. Where the lesson touches money, tax or law: `<div class="callout warn"><span class="tag">Not advice</span><p>...</p></div>`
4. The knowledge, under `<h2>` headings (each `<h2>` is a "stop" on the site), then how it is examined, then drills.
5. Two or three "Ask your AI" cards.
6. Sources **(checked)**, last.

## Tags (checked)

Text: `h2 h3 h4 p b i code sup br span blockquote ul ol li`. Tables: `table thead tbody tr th td` (always a `<thead>`;
`<td class="num">` for numbers; a rubric's last column is `<td class="box"></td>`, which prints an empty box).
Code and worked layouts: `<pre>`, lines of 78 characters or fewer **(checked)**. Figures: `figure figcaption svg` and
the SVG shapes below. Boxes: `div`.

Not allowed **(checked)**: links, images, scripts, styles, forms, buttons, iframes, `id` (except on an SVG marker),
`on...` attributes, classes other than the ones on this page. Write `<` in text as `&lt;`.

## Boxes

Each box starts with `<span class="tag">LABEL</span>`.

| Class | Use |
|---|---|
| `callout` | A key point, or "In this lesson". |
| `callout warn` | "Not advice". |
| `callout levels` | The level strip. |
| `example` | An invented example. The label says so: `<span class="tag">INVENTED example · budget below the ask</span>` |
| `ask` | An "Ask your AI" card: the prompt in a `<pre>`, then `<p><b>A good answer contains:</b> ...</p>` |
| `verdict` | The one-line takeaway of a section. |

## Figures

```html
<figure class="fig"><svg viewBox="0 0 560 222" role="img" aria-label="What the figure shows, in a full sentence">
<rect class="fl" x="150" y="8" width="260" height="40" rx="4"/><text x="280" y="33" text-anchor="middle">A label</text>
<line class="ln" x1="280" y1="48" x2="280" y2="64"/>
</svg><figcaption>Figure 4.1. What it shows.</figcaption></figure>
```

- Hand-set inline SVG, `viewBox` 560 wide, `role="img"` and an `aria-label` a screen reader can stand in for the picture with.
- Classes: `.ln` ink line, `.ac` accent line, `.fl` soft filled box, `.fa` accent fill. One accent colour. No other colours.
- Text is set at 11px by the stylesheet: allow about 5.5px of width per character, and keep every label inside its box.
- Put a figure after the paragraph that introduces it. Never two figures back to back. Number them per lesson (Figure 4.1, 4.2).
- SVG tags: `svg g defs marker rect line path polyline polygon circle ellipse text tspan`.

A scene (`scenes/`) is a 360-wide drawing whose parts appear one at a time: `<g data-s="1">`, `<g data-s="2">`, with
one caption per part in the `<ol>` after the SVG. Its first line names the heading it follows:
`<figure class="scene" data-after="the-heading-it-follows">`. Copy an existing scene to start one.

## Sources

```html
<h2 class="src">Sources</h2>
<div class="sources"><ol>
<li>Publisher, Author if named, "Title", date published, https://full.link/, read 10 Dec 2026.</li>
</ol></div>
```

Every fact in the lesson traces to a line here. When you re-check a source, update its "read" date. If the page has
changed or gone, fix the text or remove the claim: a dead link is not a source. Add a note in brackets when a source is
weak ("one practitioner article", "a company's own claim").

## Words

- Plain words, short sentences, Indian English. Write for a busy engineer reading on a phone.
- Money in rupees: "Rs 24 lakh", "LPA" for pay a year. Say whether a number is fixed pay, CTC or in hand.
- Levels: Intern, SDE-1, SDE-2, SDE-3 (Senior), Staff, Principal. Say what changes by level.
- A pay figure or a "how often" nobody has measured: "author's estimate (not measured)".
- The lessons speak as a book: "chapter 8", "this book". The site turns those into "lesson" and a link by itself, so
  keep the book's wording. Chapter numbers follow the reading order in the README's table, not the file names.
- No "guarantee", no "crack", no forum names, no "candidates report" **(checked)**.

## Code

Java 21. Every block is a complete single-file program, or a piece cut from one that you ran:
`java --source 21 File.java`, with checks that throw (`if (!ok) throw new AssertionError(...)`). Two-space indent, no
tabs, no wildcard imports, no Lombok or frameworks, 78 characters a line. A block prints nothing unless the text
shows the output. Python appears only as a one-line idiom in a sentence, marked "Python:".

Chapter 20 is the exception: its fundamentals teach the stacks YC startups post, so it also carries TypeScript,
Python and SQL blocks. A TypeScript or Python block is a complete single-file program, or a piece cut from one you
ran, using only the language's standard library; it checks with throws (`throw new Error(...)`, `assert`, `raise`) or
prints output that the text shows beside it. Type-check TypeScript with `tsc --noEmit --strict --erasableSyntaxOnly`,
then run `node File.ts` (Node 26 strips the types); run Python with `python3 file.py`. TypeScript keeps the two-space
indent; Python uses four spaces, as PEP 8 asks. SQL says where it ran: SQLite when it ran there, and "not run" for
SQL written for PostgreSQL and checked only against its documentation. Chapter 20 may also print TSX and Rust. TSX keeps two
spaces, uses only react, react-dom, typescript and @types from npm, is type-checked with `tsc --noEmit --strict
--jsx react-jsx` and runs under Node with `react-dom/server` checks that throw. Rust keeps four spaces and the standard
library, runs with `rustc --edition 2021` in the official `rust:1-slim` image and checks with `assert!`. A compiler
error is printed only as real `rustc` output, and the text says where lines were trimmed. Code these tools cannot run
(an effect, a race against time) is labelled type-checked or explained only.

Chapter 6's testing section is the other exception: a JUnit 5 or Mockito block is a complete test class, run
with `junit-platform-console-standalone` and `mockito-core` (plus `byte-buddy`, `byte-buddy-agent` and `objenesis`)
from Maven Central at the versions the text names, on JDK 21 with `-javaagent:` for Mockito; the text shows the run's
result.
