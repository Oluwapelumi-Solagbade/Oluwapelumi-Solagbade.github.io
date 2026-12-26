# Personal site

Static site for `oluwapelumi-solagbade.github.io`. No framework, no
dependencies, no build required to serve it.

## Deploying

Replace the contents of your `oluwapelumi-solagbade.github.io` repository with
this folder, then:

```bash
git add -A
git commit -m "Rebuild site"
git push
```

GitHub Pages serves it within a minute or two. The `.html` files are what gets
served, so the site works whether or not you ever run the build script.

## Editing

All page content lives in `build.py`, as one Python string per page. The
header, navigation and footer live in `SHELL` at the top, so changing the nav
means editing one place rather than nine files.

```bash
python build.py        # regenerates all nine .html files
```

Commit both `build.py` and the generated `.html`.

If you'd rather not use the script, edit the `.html` files directly — nothing
depends on the build. Just don't do both, or the script will overwrite you.

## What needs filling in

Search the HTML for `EDIT:` — there are markers on the atlas page, the
harmonisation page, the replication post, the resources page and the CV. Each
says what's missing and why it matters.

**These are HTML comments.** Invisible on the page, but anyone who views the
source can read them. Delete each one as you fill it in.

## Photos

- `assets/portrait.jpg` — done, 900×900, 120 KB.
- `assets/photos/` — five images, 1400×933, all under 270 KB. To add another,
  crop to 3:2 and keep it under about 300 KB, then copy one of the `.shot`
  blocks in `build.py`.
- `assets/cv.pdf` — still needed. Linked from the homepage and the CV page.

Captions say what was happening, not where the photo was taken. Keep that rule
if you add more — "Flash talk on EEG brain-age modelling" earns its place;
"Oxford, 2026" doesn't.

## Keeping it alive

Two things decide whether a site reads as current, and both are cheap.

`LAST_UPDATED` at the top of `build.py` prints in the footer of every page.
Set it by hand when you actually change something — the build doesn't stamp it
automatically, because a date that refreshes on every rebuild is a lie.

The **Now** section on the homepage says what you're working on this month. One
honest paragraph there beats a news feed you stop updating. If it goes stale,
delete it rather than leaving it — a Now section dated eight months ago is
worse than none.

## Icons and links

The row under your name is inline SVG (email, GitHub, Google Scholar, ORCID,
LinkedIn). No icon font, no external request. To change one, edit `LINKS` near
the top of `build.py`; to add one, add its path to `ICON`.

## Design notes

- Fonts are Newsreader (headings) and Inter (body), loaded from Google Fonts,
  with Georgia and the system sans as fallbacks. If you'd rather have no
  external requests at all, delete the `@import` at the top of
  `assets/style.css` — the fallbacks are good and the site still looks fine.
- Four themes: System, Light, Sepia, Dark. The palette button sits at the
  right of the nav; the choice is stored in `localStorage` and a small script
  in `<head>` applies it before first paint, so a chosen theme never flashes
  the default. Every colour is a variable at the top of `assets/style.css`, so
  a fifth theme means one new `[data-theme="..."]` block.
- Colours, spacing and the text measure are all variables at the top of
  `assets/style.css`. The accent is `--accent: #1e5f6b`.
- The text column is capped at `38rem` (about 68 characters). Resist widening
  it; long lines are the most common reason academic sites are hard to read.

## Structure

```
index.html              home — through-line, Now, four pieces of work
publications.html       papers, year-grouped, with artifacts per entry
ambit.html              AMBIT benchmark
atlas.html              hippocampal atlas
harmonisation.html      multi-site brain-age work
writing.html            writing index
writing-abstain.html    post: models can refuse but can't decline
writing-replication.html post: a replication that didn't reproduce
resources.html          learning resources + NeuroAspire
cv.html                 full record
assets/style.css        one stylesheet for everything
build.py                page content and shared chrome
```
