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

- `assets/portrait.jpg` — square headshot, around 800×800. Then open
  `build.py`, find the `portrait-note` div in `HOME`, delete it, and uncomment
  the `<img>` line above it.
- `assets/cv.pdf` — your CV, linked from the homepage and the CV page.

For the Oxford, Japan and Germany photos you mentioned: they'd sit badly on the
pages as they stand, because every section is currently doing one job. If you
want them, the natural home is a short "Elsewhere" or "Field notes" section at
the bottom of the homepage — three or four images with one line of caption
each, not a gallery. Say the word and I'll add it.

## Keeping it alive

Two things decide whether a site reads as current, and both are cheap.

`LAST_UPDATED` at the top of `build.py` prints in the footer of every page.
Set it by hand when you actually change something — the build doesn't stamp it
automatically, because a date that refreshes on every rebuild is a lie.

The **Now** section on the homepage says what you're working on this month. One
honest paragraph there beats a news feed you stop updating. If it goes stale,
delete it rather than leaving it — a Now section dated eight months ago is
worse than none.

## Design notes

- Fonts are Newsreader (headings) and Inter (body), loaded from Google Fonts,
  with Georgia and the system sans as fallbacks. If you'd rather have no
  external requests at all, delete the `@import` at the top of
  `assets/style.css` — the fallbacks are good and the site still looks fine.
- Dark mode follows the reader's system setting. There's no toggle, on purpose.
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
