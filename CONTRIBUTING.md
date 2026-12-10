# Contributing

The Switch is a job-switch guide for software engineers in India. It is useful only while it is right, so the most
valuable thing you can send is a correction. You do not need permission, and you do not need to be senior.

## Three sizes of help

**1. Report.** Something is wrong, out of date or missing: open an issue with the form
([a mistake or an out-of-date fact](../../issues/new?template=mistake.yml),
[a topic that is missing](../../issues/new?template=topic.yml)). Two minutes, no Git.

**2. Fix a line.** Every open lesson on [the site](https://loop-ready.pages.dev/learn) ends with "Edit this lesson on
GitHub". The link opens the lesson's file in GitHub's editor; GitHub forks the repo and opens the pull request for you.

**3. Write or extend.** For a new section, a worked example or a figure:

```
git clone https://github.com/<you>/the-switch && cd the-switch     # your fork
# edit lessons/<file>.html (the format is in STYLE.md)
python3 tools/check.py                         # the same check CI runs; no dependencies
python3 tools/preview.py lessons/<file>.html   # see it in your browser
```

Then open a pull request. For anything longer than about 200 words, open an issue first and say what you plan, so
nobody writes a section that cannot be merged.

## The rules of the source

A change is merged when it keeps these. They are what makes the text worth trusting.

1. **Every fact has a source and the date it was read.** Add the source to the lesson's Sources list in the format
   STYLE.md shows. Prefer the primary source: the Act, the regulator's page, the company's own page, the paper.
   A source you did not open yourself is not a source.
2. **Opinion says it is opinion.** Pay, levels by employer and "how often" claims that nobody has measured are
   written as "author's estimate (not measured)".
3. **Every example is invented and says so.** No real person, no employer that can be identified, no question copied
   from a real interview, nothing an NDA covers. Write a question of your own that tests the same skill.
4. **Forums are not sources.** Anonymous posts cannot be checked, so the text does not cite them or repeat them
   ("candidates report..."). `tools/check.py` holds the list of names and phrases it refuses.
5. **No promises.** Nobody can promise an offer, a level or a number. The check refuses "guarantee" and "crack".
6. **Code is Java 21 and has been run.** Say in the pull request how you ran it.
7. **Money, tax and law are India's, with the year they apply to,** and the lesson's "Not advice" box stays.
8. **AI tools are fine for drafting; you are the author.** Open every source yourself, run the code yourself, and say
   in the pull request what an AI tool wrote. The maintainer works the same way.

## What happens to your pull request

1. CI runs `tools/check.py` (markup, the word list, the lesson's level strip and Sources).
2. The maintainer reads it against the rules above and against STYLE.md, and asks for changes in review comments.
   Review is done by a person in spare hours: no time is promised.
3. Merged changes go onto the site at the next sync and into the next PDF edition.

## Credit, and the licence you give

- You are credited by your GitHub username in the PDF edition your change first appears in, and GitHub lists you
  as a contributor.
- The text and figures are licensed [CC BY-NC-SA 4.0](LICENSE.md). By opening a pull request you confirm the change is
  your own work (not your employer's confidential material, not copied from a book, a course or another site) and
  you license it under the same terms.
- You also give Loop Ready, the maintainer, a non-exclusive, permanent permission to publish your contribution in
  any edition of The Switch, including the paid PDF and print editions, with credit. The PDF is what pays for the
  project. If you would rather not, open an issue instead and the maintainer will write the fix.

## What is not here

Three lessons stay with the PDF (Staff and Principal, the worked solutions, the prompt kit), and the site's code and
the PDF build are not open yet. A mistake in any of those: open an issue all the same.

Be kind in reviews and issues: [CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md).
