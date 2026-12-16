# The Switch

By developers, for developers. The open lessons of The Switch, a job-switch playbook for software engineers in India: level and tier, money (CTC
to in-hand, PF, notice), the résumé and the recruiter call, each interview round, the offer and the first 90 days.
32 of the 36 lesson pages on the site are here.

**Live site:** https://loop-ready.pages.dev, with 13 steps (each with a tool you fill in) and a practice room for ten
interview rounds you answer out loud.

**Who it is for:** software engineers in India planning a switch, intern to SDE-3, and anyone who can correct what is
wrong here.

## Contribute in three steps

1. Find the lesson in `lessons/`, or click "Edit this lesson on GitHub" at the end of any open lesson on the site.
2. Make your change. Every fact you add needs a source and the date you read it.
3. Run `python3 tools/check.py` and open a pull request. CI runs the same check.

See a lesson first with `python3 tools/preview.py lessons/<file>.html`. Both tools need only Python 3.

No time to fix it? Open an issue: "A mistake or an out-of-date fact" or "A topic that is missing". Questions and
ideas go in [Discussions](https://github.com/harshece16/the-switch/discussions).

## Licence

Text and figures: [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/). Read, share and adapt with
credit; do not sell; share your version under the same licence. Tools: MIT. Opening a pull request also lets the
maintainer print your change in the PDF edition, credited to your GitHub name. Details: [LICENSE.md](LICENSE.md) and
[CONTRIBUTING.md](CONTRIBUTING.md).

## What is where

```
lessons/   one HTML fragment per lesson: the file you edit
more/      site-only extra parts of some lessons ("going deeper"), and the first 90 days
scenes/    the step-by-step drawings the site shows
tools/     check.py (the checks CI runs) and preview.py (a lesson in your browser)
```

## The lessons

The text says "chapter 8" when it points at another lesson. The numbers follow the reading order below, not the
file names (edition 7 moved five files).

| No. | Lesson | File | More |
|---|---|---|---|
| 0 | [Read this first](https://loop-ready.pages.dev/learn/read-first) | `lessons/ch00-read-first.html` | |
| 1 | [Level and tier](https://loop-ready.pages.dev/learn/level-and-tier) | `lessons/ch01-level-and-tier.html` | |
| 2 | [Money, once](https://loop-ready.pages.dev/learn/money) | `lessons/ch02-money.html` | |
| 3 | [Resume and calls](https://loop-ready.pages.dev/learn/resume-and-calls) | `lessons/ch03-resume-and-calls.html` | `more/ch03-resume-and-calls-more.html` |
| 4 | [The recruiter call](https://loop-ready.pages.dev/learn/recruiter-call) | `lessons/ch04-recruiter-call.html` | `more/ch04-recruiter-call-more.html` |
| 5 | [Prep plan](https://loop-ready.pages.dev/learn/prep-plan) | `lessons/ch05-prep-plan.html` | |
| 6 | [CS fundamentals](https://loop-ready.pages.dev/learn/cs-fundamentals) | `lessons/ch15-cs-fundamentals.html` | |
| 7 | [The coding round](https://loop-ready.pages.dev/learn/coding-round) | `lessons/ch06-coding-round.html` | `more/ch06-coding-round-more.html` |
| 8 | [The DSA catalogue](https://loop-ready.pages.dev/learn/dsa-catalogue) | `lessons/ch16-dsa-catalogue.html` | `more/ch16-dsa-catalogue-more.html` |
| 9 | [Machine coding and low-level design](https://loop-ready.pages.dev/learn/machine-coding) | `lessons/ch07-machine-coding.html` | |
| 10 | [The LLD casebook](https://loop-ready.pages.dev/learn/lld-casebook) | `lessons/ch17-lld-casebook.html` | |
| 11 | [System design](https://loop-ready.pages.dev/learn/system-design) | `lessons/ch08-system-design.html` | `more/ch08-system-design-more.html` |
| 12 | [HLD foundations](https://loop-ready.pages.dev/learn/hld-foundations) | `lessons/ch18-hld-foundations.html` | |
| 13 | [The HLD casebook](https://loop-ready.pages.dev/learn/hld-casebook) | `lessons/ch19-hld-casebook.html` | `more/ch19-hld-casebook-more.html` |
| 14 | [The AI-allowed round](https://loop-ready.pages.dev/learn/ai-round) | `lessons/ch09-ai-round.html` | |
| 15 | [The behavioural round](https://loop-ready.pages.dev/learn/behavioural) | `lessons/ch10-behavioural.html` | `more/ch10-behavioural-more.html` |
| 16 | [The hiring manager round](https://loop-ready.pages.dev/learn/hiring-manager) | `lessons/ch11-hiring-manager.html` | |
| 17 | Staff and Principal loops | with the PDF, not in this repo | |
| 18 | [Offer to signature](https://loop-ready.pages.dev/learn/offer) | `lessons/ch13-offer.html` | `more/ch13-first-90-days.html` |
| 19 | [Early track: intern, SDE-1 and the first switch](https://loop-ready.pages.dev/learn/early-track) | `lessons/ch14-early-track.html` | |
| 20 | [YC startups: the rounds and the fundamentals](https://loop-ready.pages.dev/learn/yc-startups) | `lessons/ch20-yc-startups.html` | |
| | [Cheat sheets](https://loop-ready.pages.dev/learn/cheat-sheets) | `lessons/cheat-sheets.html` | `more/cheat-sheets-more.html` |
| | [Practice banks](https://loop-ready.pages.dev/learn/practice) | `lessons/app-practice.html` | |
| | [Templates pack](https://loop-ready.pages.dev/learn/templates-pack) | `lessons/templates-pack.html` | `more/templates-pack-more.html` |
| | [Glossary](https://loop-ready.pages.dev/learn/glossary) | `lessons/glossary.html` | |

## The rules

- A source and a read date for every fact. An opinion says "author's estimate (not measured)".
- Examples are invented and say so. No question copied from a real interview, nothing under an NDA, and nothing that
  identifies a person or an employer.
- Forums are not sources: anonymous posts cannot be checked.
- Nothing promises an offer or a job.
- Code is Java 21, and you have run it.

Full rules: [CONTRIBUTING.md](CONTRIBUTING.md) and [STYLE.md](STYLE.md).

## How a change reaches the site and the PDF

The maintainer reviews every pull request against CONTRIBUTING.md and STYLE.md. No review time is promised. A
merged change goes onto the site at the next sync and into the next edition of the PDF. The PDF is the maintainer's
compiled edition of The Switch, sold for ₹199, and it pays for this project (Pro Git works the same way: free to
read online, also sold as a book).

## State of the project

- Open since 10 December 2026, from edition 7 of the PDF (533 A4 pages).
- One maintainer, a software engineer in India who runs Loop Ready. No outside contributors yet.
- Written with AI tools for drafting and checking, under the rules above. If a line breaks a rule, open an issue.
- Not open yet: the site's code, and three lessons that stay with the PDF (Staff and Principal, the worked solutions,
  the prompt kit). The topic index is built from the other lessons, so it has no file here.
