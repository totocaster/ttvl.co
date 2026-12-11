# Repository Agent Guide

This guide gives coding agents the project context, conventions, and workflows needed to work safely and consistently in this repository. Follow it when inspecting, editing, verifying, and publishing changes.

## Project overview

ttvl.co is Toto Tvalavadze's Hugo-based public notebook and project archive. Its main subjects are analog photography, bookbinding, notebook systems, humane interfaces, Obsidian tools, creative writing, a research journal, and a monthly work log.

The repository has no Node/npm toolchain, package manifest, or theme. Hugo Extended renders Markdown, compiles SCSS, and processes the site's vanilla JavaScript. Third-party browser code consists of a vendored `model-viewer` module plus hosted Campaign Monitor and Memberful scripts on the pages that need them.

## Essential commands

```bash
# Development
hugo server -D              # Include content marked as draft, hatched as drafts
hugo server                 # Published content only

# Production-equivalent build
sh ./tools/build-production.sh

# Direct build without cleaning public/
HUGO_SITE_UPDATE=$(git rev-list --count HEAD) hugo --destination ./public

# Social cards: render the ones that are missing (macOS; reads IBM Plex from ~/Library/Fonts)
make cards
make cards-check                        # list missing and stale cards without rendering

# Research journal: start a dated entry in a stream
make entry STREAM=ambient-computing SLUG=four-corners
```

`make` lists every target: `serve`, `serve-drafts`, `build`, `entry`, `walk-photos` (the walks' photo picker, docs/walks.md), `walk-day` (each walk's day for its sheet: elevation, neighborhoods, shutter), `stories` (the Instagram Stories trace's data, sheets, and uploads, docs/stories.md), `spaces` and `spaces-check` (large files on the Space), the `cards` family, and `hooks`, which installs a pre-commit hook that refuses commits with missing or stale cards. Python tools under `tools/` declare their dependencies inline and run through `uv run`; nothing is installed into the system Python.

`tools/build-production.sh` is the deployment entry point. It unshallows Git when necessary, derives `HUGO_SITE_UPDATE` from the commit count, removes `public/`, and invokes Hugo. There are no custom archetypes, so `hugo new` only supplies Hugo's generic frontmatter; copy a nearby content file when its schema matters.

## Architecture

### Content and canonical URLs

- Monthly logs: `content/log/YYYY-MM.md` → `/log/YYYY/MM/` from the page date.
- Flaneur dispatches: `content/flaneur/NNN.md` → `/flaneur/NNN/` and `/flaneur/NNN/email.html`.
- Newsletter landing/archive: `content/newsletter/_index.md` → `/newsletter/`.
- Photography: `content/darkroom/*.md` → `/darkroom/…/`.
- Bookbinding: `content/bookbinding/*.md` → `/bookbinding/…/`.
- Notes: `content/notes/*.md` → `/notes/…/`; `/writings/` and `/essays/` are legacy aliases.
- Obsidian: `content/obsidian/*.md` → `/obsidian/…/`.
- Project Humane: `content/project-humane/*.md` → `/project-humane/…/`.
- Unbound Notebook System: the section index is canonical at `/project-humane/notebook-system/`; child guides currently remain under `/notebook-system/…/`.
- Projects archive: `content/projects/_index.md` discovers pages and sections with `project` frontmatter, plus concepts.
- Concepts: `content/concepts/*.md` → `/concepts/…/`, ideas not built yet, each with a `concept` block in place of `project`. They also list on `/projects/`. `docs/concepts.md` covers blueprints and moving a built concept to Projects (`make graduate SLUG=…`).
- Loose Leaves: `content/leaves/_index.md` renders date-prefixed JPEG files from `static/leaves/`; there are no per-leaf Markdown pages.
- Traces: `content/traces/*.md` → `/traces/…/` for scans, photographs, documents, and spatial records. Walks (`/traces/walks/`) and Instagram Stories (`/traces/stories/`) have their own layouts and docs (docs/walks.md, docs/stories.md).
- Research journal: `content/research/_index.md` → `/research/`; each stream is a subsection, `content/research/<stream>/_index.md` → `/research/<stream>/`; entries are `content/research/<stream>/YYYY-MM-DD-slug.md` → `/research/<stream>/<slug>/` from their `slug` frontmatter.

Prefer canonical internal paths with trailing slashes. Do not add aliases unless an intentional short URL or a real historical URL must remain valid. Preserve existing aliases when moving content.

The A–Z index ignores the initial English articles `A`, `An`, and `The` when sorting and grouping titles, while displaying each title unchanged. Set `sort_title` in a page's frontmatter to supply an explicit filing title when the automatic behavior is not appropriate. Research entries stay out of the index, like Log months. Start Here lists only the pages named in `hub_sections` in `content/a-z.md`, in that order: hubs the masthead does not reach, and the Ambient Computing stream.

### Hugo configuration and output

- `hugo.toml` owns the base URL, language, log permalink, output formats, Memberful checkout URLs, and site version.
- Memberful plan IDs are `121779` for monthly membership and `121780` for yearly membership.
- Home emits HTML, RSS, the JSON search index, and `social.json`, the social-card manifest rendered by `layouts/index.social.json`. `hugo --renderSegments social` builds only that manifest, which is how `tools/social-cards.py` reads the site. Hugo also generates `sitemap.xml` and `robots.txt`; there is no tracked `static/robots.txt`.
- The `email` output format is declared globally, while every Flaneur dispatch currently opts into `HTML` and `email` in its frontmatter.
- Goldmark unsafe rendering is enabled because content includes trusted inline HTML.
- The custom RSS template includes Log, Darkroom, Bookbinding, Notes, Flaneur, Project Humane, and Obsidian content. Research stays out of it and publishes its own feeds through `layouts/research/rss.xml`: `/research/index.xml` for every stream and `/research/<stream>/index.xml` for one. The hub and each stream opt in with `outputs: ["HTML", "RSS"]`.
- `data/square-crops.json` supplies the point of interest and aspect ratios shared by the square-crops diagram and its static image renderer.

### Templates and assets

- `layouts/_default/baseof.html` is the standard shell; section layouts override list or single rendering through Hugo's lookup order. `layouts/flaneur/baseof.html` has a deliberately bare head: dispatch HTML pages are the source the mailing system ingests, not pages to share.
- `partials/head.html` writes the `<title>` as `Page · Toto Tvalavadze` and resolves the Open Graph image. An explicit `image` frontmatter value wins; otherwise the page's own card at `static/social/<permalink>.png` or `.jpg`, then `social/projects` for pages with `project` frontmatter, then the card of the page's own section (a research entry uses its stream's), then the top-level section hub card, then `social/site`. The URL carries a content hash so scrapers refetch a regenerated card. Hugo warns at build time when a note, project page, article, hub, research stream, or the home page lacks its own card, but still ships the fallback.
- `layouts/partials/` contains shared head, navigation, footer, the project/trace card (`card.html`, which takes `variant: trace` for trace pages and shows a concept's blueprint, framed in `--blueprint`), the Campaign Monitor form (`subscribe-form.html`, which takes a per-page `id`), search, lightbox, and home-page components. Partial filenames are kebab-case.
- `assets/scss/style.scss` is an import-only manifest. `_tokens.scss` defines the themed color custom properties, `_variables.scss` holds the Sass type/spacing/width/stacking values, `_base.scss` and `_layout.scss` hold the document shell, `components/` holds patterns shared by two or more sections, and `sections/` holds page-specific composition. `assets/scss/membership.scss` is a separate stylesheet for the Membership page, and `assets/scss/drafts.scss` a dev-only one for draft marks (see Browser features).
- Hugo Pipes compiles/minifies SCSS and minifies/fingerprints most JavaScript. There is no separate npm build step.
- Card tiles, `photo-gallery` thumbnails, and Loose Leaves tiles go through `partials/sized-image.html` (`static/` is mounted at `assets/static`): WebP at quality 80, scaled to cover the box, never upscaled; SVG, GIF, and external URLs pass through. `resources/_gen/` is gitignored, so each deploy rebuilds them (a cold build takes about 3 s instead of 0.5 s). `assets/js/lightbox.js` accepts a thumbnail linked to its original image.
- Dark mode follows `prefers-color-scheme`; there is no manual theme toggle.
- The narrow navigation is one line that scrolls sideways with a fade at the right edge; a one-line script in `partials/header.html` scrolls the current section into view. There is no mobile menu.
- Pages can set `content_css` frontmatter to add a class to their `article` element; `about` is the only value in use. `head_title` replaces the page title in the head (About opens with its sentence) and `head_dek` replaces or, when empty, removes the dek.
- Markdown tables render via `_markup/render-table.html`: a 1 px ink rule under the header row and `--rule` hairlines between rows, no frame, cells at 16/23, wrapped for horizontal scroll on narrow screens. Tables sit at prose width; append `{.wide}` after a table (Goldmark block attributes are enabled) to span the container, and `{.bars}` to draw a bar in every right-aligned numeric column. Right-aligned columns get tabular numerals. Use the `Command | What it does` shape for CLI references.
- Code fences tagged `sh`/`bash`/`shell`/`zsh` render as dark terminal blocks via `_markup/render-codeblock-*.html` and `partials/shell-block.html`: each command's `$` prompt is a quiet copy button (`assets/js/shell-copy.js`, loaded only on pages with shell blocks), continuation lines after a trailing backslash carry no prompt, and `#` comment lines render faint. Every other fence renders as a sheet via `_markup/render-codeblock.html` and `components/_sheet.scss`: the terminal's geometry in page materials (`--surface` fill, `--edge` hairline), following the theme. Chroma runs with `noClasses = false` and no stylesheet, so tagged fences look like untagged ones except that comments render faint; on untagged fences a trailing annotation set off by two spaces and `#` gets the same treatment. A fence attribute such as ```` ```toml {title="manifest.toml"} ```` prints a filename band above the block. Long lines scroll inside the frame with a right-edge fade while there is more to scroll.

### Design standard

`docs/styleguide.md` is the visual standard, called Panel (v8.0, 2026-10): principles, the two IBM Plex families and their voices, tokens with their contrast ratios, the spacing scale and rhythm, the rail-and-column layout, and every shared pattern (masthead, page head, block, rows, cards, doors, buttons and forms, legends, end matter, media chrome), plus a page-by-page map. Read it before adding a page type, a list, or a component. The rules below are its short form.

`docs/figures.md` extends it to the figures the site draws itself: diagrams, plans, charts, timelines, and instruments (interactive figures). Read it before drawing anything; the Figures page (`content/figures.md`, `/figures/`, linked from the Colophon) shows every pattern working.

- Content over chrome: body text is full ink at 18/28; metadata is 14/20 and faint, the page title is 28/36 Regular, every heading below it is body size (prose sections in SemiBold, numbered in the rail from 02; subheadings in italic), and control labels are 16/24. Every text tier passes 4.5:1 in both themes, and nothing is smaller than 14 px (except the Contact Sheet's decorative film edge print, 12 px). No uppercase labels, no letter-spacing.
- The rail carries the metadata, flush right against the gap on wide screens and left when it stacks: a page head and every block are a 192 px rail (label, date, count, kind) beside an 880 px column within the 1200 px outer container. The rail stacks at 1024 px; metadata stays in the rail, while deks and resource links may sit under a title. A link to the rest of a block's list (`All notes →`) is `partials/rail-door.html`: its words end flush with the heading and the arrow hangs in the gap. A page carries one count at most, in its head rail (`page-meta.html`); block rails, home blocks, and end matter carry none (the Projects switches, being controls, carry each hub's count). Viewers and `{.wide}` tables span the full page when the rail beside the body is empty; galleries stay in the column. Templates build blocks from `partials/page-head.html` (rail lines from `page-meta.html`), `partials/block-body.html` for an article body, and the `section`, `page-list`, and `project-grid` shortcodes for authored pages and hubs.
- Words in Plex Sans, numbers in Plex Mono: dates are `<time>`, other numbers in the chrome are `<span class="n">` (`partials/count.html` and `numerals.html` help). Labels are sentence case.
- One way to do each thing: every list is `partials/row.html` (meta column, title with one tail inline after it; no hairlines, 4 px apart, the key right-aligned in the rail on wide screens); on wide screens a list's meta column is the rail itself and nothing groups rows inside a block, so a year, a stream, or a kind of record is a block of its own (a ledger block, `components/_block.scss`); cards are `partials/card.html` (quiet at rest, the tile a key under the hand; on phones a card lies down, the tile at left and the words beside it); articles end with `partials/mentioned-in.html`; the subscribe form is `subscribe-form.html` with `subscribe-legend.html`; a `p.legend` explains the thing directly above it.
- A hairline sits only under the masthead and over the footer; lists are held by space. Frames stay on tiles, tables, sheets, and the quotation. Buttons are blocks on hard offset shadows (`components/_control.scss`); the door strip under a title is one joined row on one shadow.
- Themed colors come exclusively from the custom properties in `assets/scss/_tokens.scss` (`--ground`, `--ink`, `--ink-muted`, `--ink-faint`, `--rule`, `--edge`, `--surface`, `--surface-input`, `--highlight`, `--signal`, `--film`, the `--tone-2` to `--tone-4` steps for drawings and charts, the `--term*` terminal set, `--blueprint` for a concept's tile frame and shadow, and `--tile-dim`, the brightness at which picture tiles, research plates, and leaves rest in dark mode). Dark mode and high contrast override tokens only, never component rules. Deliberate exceptions are commented in place: controls over photographs, the viewers' media wells, the terminal, and print.
- Type, spacing (`$space-1` to `$space-9`, 4 to 96 px), widths, and motion values come from `assets/scss/_variables.scss`. Full-viewport layers use `$z-overlay`/`$z-search` instead of literal z-indexes.
- Put a style in `assets/scss/components/` when two or more sections use it, and in `assets/scss/sections/` when one does. The media chrome (viewers, clip, pronunciation) lives in `components/_model-viewer.scss`.
- Fonts are self-hosted subsets under `static/fonts/plex/` (eight WOFF2 files, about 195 KB; the two Plex Sans Condensed files serve only the contact sheet's edge print), declared in `assets/scss/_fonts.scss` and preloaded from `partials/head.html`. Regenerate them with `pyftsubset` (through `uvx --from fonttools --with brotli pyftsubset`) from the OTFs in `~/Library/Fonts` when a glyph is missing.

### Browser features

- Search is available on layouts using the shared head. `?` opens the overlay when focus is not in an input, textarea, select, or editable element, as does the masthead's loupe button. The overlay has a visible label, a Close key, and a live status line; Escape and Close return focus to the opener. Arrow keys select results, Enter follows one, Escape closes, and Tab remains trapped in the dialog.
- `layouts/index.json` indexes regular pages whose Hugo type is neither `page` nor `json`. This includes section content but excludes standalone root pages such as About and Colophon. The overlay renders results as rows (section, title, summary, date).
- `layouts/404.html` is the not-found page; DigitalOcean serves it for unknown paths.
- Under `hugo server -D`, drafts look like construction tape so they can't pass for published pages: a hatched signal band down the left edge of a draft page, `Draft` atop its head rail and in its tab title, and a hatched swatch with `Draft` after every row or card title that leads to a draft, whose tile also gets a hatched top edge; prose links to drafts take a dashed signal underline. `partials/drafts-dev.html`, called from `head.html` only when `hugo.IsServer`, sets `html[data-draft]` and tags every link to a draft with `data-draft`; `assets/scss/drafts.scss` draws the marks. None of it reaches a production build, and the search index leaves drafts out.
- Notes filter by category through `assets/js/category-filter.js` and a `.category-filter` chip rail, with the state in `?category=` (the Research hub has no filter; its streams are doors). The Projects hub lists projects and concepts together and filters with three facets in the rail of its one block (`partials/project-facets.html`, `assets/js/project-facets.js`, `sections/_projects.scss`): Show (projects or concepts, rendered only while a concept is listed), Hub, and You can take (files or code, read from each page's links by `partials/project-offers.html`). Each choice's count assumes the other two facets as they are, a second press releases a choice, and the state lives in `?show=`, `?hub=`, and `?take=` (an old `?category=` opens as `?hub=`). The rail is sticky on wide screens; when it stacks, a Filter key under the dek opens the same facets in a bottom sheet (a native `dialog`), and chips beside the key remove choices. Items carry `data-category` inside `data-filter-group` sections; a group the filter empties is hidden by one rule in `components/_filter-nav.scss`. The Hub facet comes from hub `_index.md` frontmatter: `filter_label` (the choice's name), `filter_dek` (the hub's dek on the Index and the social cards), and `filter_weight` (order; unweighted hubs sort alphabetically). Switches (`.switches`, `components/_switch.scss`) remain for the walks' places and as door tiles on the Index's Start Here and the Research hub's streams. The head rail's count (`.count` with `data-singular`/`data-plural`, from `count.html` with `live`) follows the filter. Every article computes "Mentioned In" rows from internal links at build time (`partials/mentioned-in.html`), including content paths named in `page-list` and `project-grid`.
- The lightbox is loaded for Loose Leaves and pages with `lightbox: true`; it supports Escape, arrow keys, backdrop close, focus trapping, and focus restoration.
- Research entry pages and Log months map the Left and Right arrow keys to their end-matter pager (In This Stream, In the Log). The keys are ignored in fields and media players, with modifiers, and while text is selected.
- Text Fragments are feature-detected through `document.fragmentDirective`. Selecting 6–499 characters updates the URL; `Cmd/Ctrl+Shift+L` updates it from the current selection, and Escape clears a live selection. There is no polyfill.
- On pages with a contents rail, `assets/js/toc-spy.js` marks the entry whose section is in view with `aria-current` (the lamp), updated on scroll.
- The pronunciation control is loaded only when `pronunciation_audio` is set.
- The vendored `model-viewer` `4.3.1` module is loaded only when `model_viewer: true` is set.
- Gaussian splats use vendored Spark `2.1.0` and Three.js `0.180.0`, loaded only when `gaussian_splat: true` is set.

## Content workflows

### Flaneur dispatches

1. Copy the latest issue to the next zero-padded number, such as `content/flaneur/015.md`.
2. Set `title`, `description`, `date`, and `outputs: ["HTML", "email"]`.
3. Store dispatch images under `static/flaneur/`.
4. Write single photographs as Markdown images; each takes its width from its file's proportions (640 portrait or square, 880 landscape, 1120 for wider than 2:1). Put pairs in `flaneur-gallery`, two pictures to a row on the 1120 px spread. Images on outside hosts can't be measured and count as landscapes; keep dispatch images on ttvl.co.
5. Email clients don't play video, so for each `clip` run `uv run tools/clip-gif.py <clip>.mp4` to write a lower-fidelity GIF beside it. The email output shows that GIF in place of the clip, or the linked poster frame when there is none; the web page keeps the MP4. Keep each GIF to a few megabytes with `--fps`, `--colors`, `--width`, or `--speed`.
6. Verify both `/flaneur/015/` and `/flaneur/015/email.html`, including absolute image resolution and Campaign Monitor compatibility.

The archive itself is `/newsletter/`; do not treat `/flaneur/` as the canonical archive URL.

### Monthly logs

- Use the filename `content/log/YYYY-MM.md` and the title `YYYY-MM`. Templates write ISO dates everywhere; the dot notation (`2024.12.22.R6`) is a personal ID system for prose only.
- Set `date` to a date inside the represented month. For new entries, use the month's final calendar day so the permalink and ordering are unambiguous.
- Put the public bullet summary immediately after frontmatter. The log layouts render full page content; they do not depend on a `summary` frontmatter field.
- Use `-` bullets with one hierarchy level, canonical internal links, `_italics_`, and `**names**` where appropriate.
- Preserve or leave room for manually written prose after the bullets.
- The Log hub opens with the Archive grid and prints only the six latest months in full; every other month opens from the grid. A month page has no dek unless it sets its own `description`.

When journal text is supplied for summarization, use this instruction:

> Act as somebody who summarizes journal entries into publicly shareable bullet points of things created, made, or done. Generate bullet points of major events and projects from first person perspective. Everything that could be of interest to others about what was produced or made should be mentioned. Omit overly personal details. Reference previous months if relevant but keep self-contained. Output in Markdown with single-level lists only (no sublists).

### Projects

Pages participate in `/projects/` through nested frontmatter:

```yaml
date: 2026-07-13
description: "Page-level summary"
featured: true # optional home-page placement
project:
  year: 2026 # or: ongoing
  category: /obsidian
  description: "Short card description"
  image: /visuals/project-thumbs/example.png
```

Write `description` and `project.description` as sentences, with a capital first letter and a final period: they appear as deks under row and card titles, in meta descriptions, and on social cards.

Use `project.category: /obsidian` for Obsidian work, `/project-humane` for Project Humane, `/darkroom` for photography tooling, and `/bookbinding` for bindery tools. Store card images in `static/visuals/`, usually `static/visuals/project-thumbs/`. The same image becomes the page's social card; run `make cards` after adding or replacing it.

A concept (`content/concepts/`) carries the same fields under `concept` and may add `blueprint`, a line drawing of its model on drafting paper that its card shows instead of `image`: `uv run tools/blueprint.py spec.toml static/visuals/concepts/<date>-<slug>-blueprint.png` draws it and a `-dark` sibling through Blender (`tools/blueprint-lines.py`). See `docs/concepts.md`.

Project Humane pages normally live in `content/project-humane/`. Obsidian pages are the deliberate exception: even when philosophically related to Project Humane, they live in `content/obsidian/` and use `/obsidian/…/` canonical URLs.

### Obsidian hub

- New Obsidian project pages belong in `content/obsidian/project-name.md`.
- Update `content/obsidian/_index.md` in the same change so its explicitly ordered `project-grid` groups remain current.
- Use canonical hub paths such as `/obsidian/triage/`, not legacy short aliases.
- Add an alias only when a deliberate short URL is worth preserving; do not remove existing compatibility aliases.

### Notes

- Put notes in `content/notes/` and use one supported category: `collected`, `thinking`, or `longform`.
- A missing category is treated as `thinking` by the list template.
- Link to another note by its canonical `/notes/slug/` path so the build-time backlink detector can find it.
- After adding a note, run `make cards` and commit its card under `static/social/notes/`.

### Social cards

Every note, project page, article, hub with a `filter_dek`, research stream, and the home page has a 1200 × 630 Open Graph card under `static/social/`, committed to the repository. An article is any other regular page inside a section except Log months, Traces, research entries, and Flâneur dispatches, such as a Darkroom essay or a notebook guide. Cards are rendered locally, never on the build server.

- Run `make cards` (`uv run tools/social-cards.py`) after adding a note, project page, article, or research stream, or after changing a title, date, category, description, or poster. It builds the manifest through Hugo, renders only the cards that are missing, and updates `static/social/manifest.json`. Commit the new files with the content change; `make hooks` installs a pre-commit hook that refuses a commit while cards are missing or stale.
- `make cards-check` lists missing, stale, and orphaned cards without rendering; `make cards-stale` also re-renders cards whose inputs changed; `make cards-all` re-renders everything after a design change (bump `DESIGN_VERSION` in the script when the design changes); `uv run tools/social-cards.py --only /notes/walking/` limits a run, and `--drafts` includes draft pages.
- Card voices: every text card (notes, articles, hubs, research streams, the site) is the Panel ledger: a rail at left with the date in Plex Mono and the section and kind in Plex Sans, a signal square with `ttvl.co`, then the title and the dek in the column, the signature at the bottom, and one rule across. Projects put the rail and title at left and the poster from `project.image` on a framed surface well at right (JPEG). Hub deks come from `filter_dek`; the site dek from `params.description` in `hugo.toml`. Give every article a `description`, since a card without one is a bare title.
- Flaneur dispatches get no card: their HTML pages are email sources with no metadata. The plate and engraving renderers remain in the script, dormant, and the manifest template says how to re-enable them.
- Rendering needs the IBM Plex OTFs (Sans Regular, Medium, SemiBold; Mono Regular) in `~/Library/Fonts` (override the folder with `SOCIAL_CARDS_FONT_DIR`). uv provisions Python and Pillow from the script's inline metadata.
- Log months fall back to the Log hub card, and research entries to their stream's card. About, Colophon, AI, and other root pages fall back to the site card. Traces set `image` in frontmatter and keep it.

### Research journal

- `/research/` is a working journal of short, dated entries: what was tried, found, or asked. Arguments and opinions belong in Notes.
- Streams are subsections. A stream's `_index.md` sets `title`, `description` (the hub dek and the card dek), `status` (`active`, `paused`, `concluded`, or `archived`), `weight` (order on the hub), and `outputs: ["HTML", "RSS"]`, plus an optional `bench` list of `[label, text]` pairs describing the current apparatus. Its body is the stream's brief. An `archived` stream also sets `archived` (the date it was set aside) and opens its brief with why: it leaves the hub's doors, Latest, and the home page's Research block for a row in the hub's Archive block, its rail reads `Archived` and the date in place of `Updated`, and every URL and feed stays. Current streams: `ambient-computing`; `hank` is archived. Tools for Thought's studio catalog entry moved to Ambient Computing; its old page URLs are aliases, and its old RSS URL serves a migration notice from `static/research/tools-for-thought/index.xml`.
- Start an entry with `make entry STREAM=<stream> SLUG=<slug>` (`tools/new-entry.sh`). It writes `YYYY-MM-DD-<slug>.md` with `date` (local time and offset), `slug`, and `category`. Keep `slug`: it sets the URL, and the filename's date prefix only orders the folder.
- `category` is one of `finding`, `progress`, `question`, or `reading`. Hugo reserves `kind`, so do not use it.
- `answers:` names a question in the same stream by slug or filename (one value or a list) and closes it. Unanswered questions collect under Open Questions on the stream page; an entry page lists Answers, Answered in, and Referenced by rows, the last from any page whose text links to it.
- Entry numbers (001, 002, …) come from date order within the stream. Never write them; a backdated entry renumbers the ones after it.
- Store media in `static/visuals/research/<stream>/`. Use Hugo's built-in `figure` shortcode for images and `clip` for short silent loops (an MP4 with a JPEG poster frame).
- The stream page shows every entry in full, newest first, so a stream reads as one page. The hub puts one door per stream under its dek: the whole tile opens the stream and carries its count, status, description, and activity pulse (one mark per day for 13 weeks, `partials/research-pulse.html`). Under the doors, Latest shows the six newest entries from every stream as cards (`card.html` with `variant: research`): the entry's `image`, else its first figure or clip poster, contained on a white plate, or its number and kind when it has no picture. On an entry page, the Left and Right arrow keys follow the previous and next links within the stream (`assets/js/pager.js`, loaded only on entry pages and Log months).
- Entries have no social card of their own and use their stream's. Run `make cards` after adding or retitling a stream.

### Photography, downloads, and visual assets

- Put Darkroom articles in `content/darkroom/` with descriptive page and `project` metadata when they should appear in the Projects archive.
- Store content images under `static/visuals/<section>/`; Flaneur and Loose Leaves are the established `static/flaneur/` and `static/leaves/` exceptions.
- Store PDFs, printable files, and STL downloads in `static/downloads/`. Downloadable Trace assets such as GLB files live in `static/traces/`.
- Files over 1 MB that pages link to (downloads, clips) go to the shared Space `ttvl-websites` (fra1), like the walks' photographs and the stories' videos, not into the repository. Put the file in `static/` where it belongs and run `make spaces FILES="static/downloads/guide.pdf"` (`tools/spaces.py`) before committing: it uploads the file under `ttvl.co/` and its path, named with a hash of its contents and cached as immutable, records its old path, address, size, and SHA-256 in `data/spaces.json`, puts the address in place of the path in `content/`, and moves the file to the ignored `.local/spaces/`. `resources` plates read a moved file's size from the record, and prose links to it keep the inline download key. `make spaces-check` lists files still to move and recorded files missing from the Space. Pictures the build resizes (card tiles, gallery thumbnails) stay in `static/`.
- Keep technical photography images at the quality their subject needs. For general page images, aim for no more than 2000 pixels wide unless the page needs more detail.
- Serve large PNG photographs as JPEG at twice their shown width. About's film still is `2024.12_irrational_thoughts.jpg` (1520 px, quality 85).

### Drawings and charts

- Follow `docs/figures.md`. Draw diagrams, plans, and charts as SVG in its eleven-value drawing palette (literal colors such as `#000000`, `#7A7A7A`, `#FFEB3B` as `fill`/`stroke` attributes, never classes or a `<style>` block), words as Plex text at 14 px or more at the design width (760 px by default), and save them under `static/visuals/<section>/` with the page's date prefix. The `drawing` shortcode inlines the file so `components/_drawing.scss` maps each literal to its token and the drawing follows dark mode.
- Prefer HTML when it can do the job: `bars` for a bar list, `units` for a unit chart, a Markdown table for exact values.
- A drawing on a page that goes to the RSS feed or a Flâneur dispatch gets a PNG beside it: `uv run tools/drawing-png.py static/visuals/…/name.svg`. The feed uses the PNG when it exists, the SVG otherwise.
- `uv run tools/figure-specimens.py` redraws the specimens in `static/visuals/figures/` and is the worked example for a script-drawn figure; it shares the palette and helpers in `tools/figurelib.py`, which measure every label with the Plex fonts.
- `uv run tools/chart.py columns|line data.csv` draws a chart from a CSV beside it; `uv run tools/map.py map.toml` draws a map from a TOML list of places, stations, and routes with OpenStreetMap data (credit it in the caption). A drawing in a Flâneur dispatch needs its PNG at the email's width: `uv run tools/drawing-png.py --width 600 …svg`; the email template warns when one is missing.
- Pictures: `annotate` numbers the parts of a screenshot or photograph; `compare` puts two pictures of one view in one frame with a divider (the Solaris highway article uses it for each still and Street View pair).

### Loose Leaves and Traces

- Loose Leaves images must use `YYYY-MM-DD-description.jpeg`; the list template extracts the date and sorts filenames newest first, and tags leaves that share a day `/1`, `/2`, … in the order shown.
- A page using `photo-gallery` must also set `lightbox: true` until script loading is coupled directly to the shortcode.
- A page using `model-viewer` must set `model_viewer: true` and supply shortcode `src`, `poster`, and accessible `alt` values.
- The Instagram Stories trace (`content/traces/stories.md`, layout `stories`, `stories: true`) is built from the untouched export by `uv run tools/build-stories.py`, which writes `data/stories.json` with city-level places from the journal's `location` (never addresses), and its videos and picture sheets go to the Space with `uv run tools/stories-media.py`; docs/stories.md.

## Shortcodes

- `resources`: manifest of files and external sources from a Markdown-style link list, rendered as plates (`.files`, `components/_resources.scss`): file plates read type and size from `static/` at build time and end in `Download ↓`, external plates name their destination and host (↗). Trailing text after a link renders as a muted note. A file link inside a paragraph renders as an inline key with its type and ↓. Pages can also declare a `resources:` frontmatter list (title + url) to render a chip strip of canonical links under the title.
- `annotate`: an annotated picture, numbered ink markers over a raster image from inner lines `x% | y% | words`, with the numbered key under it. `docs/figures.md`, Pictures.
- `bars`: a bar list in HTML from inner lines `name | value` (optionally `| tone-2` to `tone-4`); `emphasis` keeps one bar in ink and steps the rest back; `series="2025, 2026"` with `name | value | value` pairs two bars per row, the first in tone 3 and the second in ink, with a key; holds to the measure unless `width` is `bleed` or `wide`. `docs/figures.md`, Charts.
- `drawing`: inlines an SVG from `static/` (`src`, `alt` required; `caption`, `width` of `measure` or `wide`, `min`, and a phone version as `narrow`) so its drawing-palette colors follow the theme. `states`, `toggle`, and `scrub` make it an instrument: a segmented control over `[data-state]` layers, a toggle for a `[data-optional]` layer, or a scrubber over `[data-mark]` elements with a readout from their `data-readout` (`assets/js/scrub.js`, loaded only where a scrub is). Feeds get an image of the file. `docs/figures.md`, Drawings and Instruments.
- `flaneur-gallery`: a dispatch's pairs, two Markdown images to a row on the 1120 px spread, each row one height and exactly the spread's width; stacked on phones. Its `.email.html` version writes the same pairs as a table on the email's 552 px column. Dispatch images otherwise go through `layouts/flaneur/_markup/render-image.html` (web) and `render-image.email.html` (email); docs/styleguide.md, Dispatch.
- `page-list`: a block of rows for a hub from a comma-separated `pages` parameter (content paths), each showing the page's date, title, and `description` as a dek. `title` names the block in the rail, `lead` adds a sentence beside the heading in the column, `meta` a meta line (no count by default), and `id` the anchor (it defaults to the anchorized title). Titles come from the pages, so they can't drift; hubs no longer write `##` headings around it. Records its pages so the hub's rail can count them.
- `site-chart`: pages published each year, drawn by Hugo from the site's own pages at every build, in the drawing palette. `docs/figures.md`, Making Figures.
- `section`: a paired shortcode for Markdown-authored pages (About) that wraps its inner Markdown in a block with `title`, `meta`, `lead`, and `id`; `---` inside it renders as space. It only works in content rendered through `partials/block-body.html`.
- `compare`: two pictures of one view in one frame (`first`, `second`, `first-label`, `second-label`, `ratio`, `alt`), a divider the reader drags or moves with the arrow keys (`assets/js/compare.js`, loaded only where used); feeds show the two pictures. `docs/figures.md`, Pictures.
- `clip`: short silent looping video with `src`, `poster`, `alt`, and an optional Markdown `caption`; plays muted on repeat, and readers who prefer reduced motion get the poster and controls (`assets/js/clip.js`, loaded only on pages with a clip).
- `membership-link`: link to `params.membershipURL`.
- `model-viewer`: interactive GLB viewer with poster, legend, and no-JavaScript fallback. It has no bar, since it has no controls; the legend offers the download only when the page's `resources:` front matter does not already put the same file in the head's strip (the same rule holds for `gaussian-splat` and `model-viewer-comparison`, whose bars hold only the kind and their controls).
- `gaussian-splat`: interactive SPZ viewer with poster, Reset view, legend, and no-JavaScript fallback; requires `gaussian_splat: true`. Optional `camera-position` and `camera-target` values are space-separated x/y/z coordinates in the scan's coordinate system; use them when automatic framing puts the camera outside the scanned space.
- `photo-gallery`: linked-image gallery prepared for the lightbox.
- `spark`: a sparkline inside a sentence (`values`, space-separated; `label` for screen readers); dropped from feeds. `docs/figures.md`, Charts.
- `reply-following`: the Hank stream's instrument on streaming replies (`alt` and `caption`): a Play key and a Time scrubber over four phones that play one simulated reply by four following rules, with the readout under the well. The phones are pictures of Hank's interface in its own colors and system font (`sections/_reply-following.scss`); the labels, controls, readout, and caption are Panel. The conversation is `data/reply-following.json`; `assets/js/reply-following.js` (loaded only where used) renders, simulates, and plays it. It stays hidden until its script runs; until then, and in feeds, the PNG still beside it shows the end of the reply: after changing the conversation or the phones, run `uv run tools/reply-following-image.py` (it builds the site with drafts and photographs the phones with headless Chromium).
- `square-crops`: interactive aspect-ratio diagram (the ratios as one segmented control, the frame as a figure tile) with a PNG fallback for RSS, print, and readers without the site's styles. After changing `data/square-crops.json`, run `uv run tools/square-crops-image.py` and include the updated image under `static/visuals/notes/`. `partials/rss-content.html` removes the interactive figure from feeds and retains the image, alt text, and caption.
- `day-wall`: an illustrative day planner with writing-duration and print-pickup controls (optional Markdown `caption`). `data/day-wall.json` supplies appointments, travel, work in priority order, and the fallback agenda. `assets/js/day-wall.js` packs whole tasks into free intervals, keeps unplaced work visible, and never extends the day. Two calendar lanes merge on phones. No script, print, and feeds get the proposed agenda; keep it in step with changes to the model.
- `project-grid`: a block of explicitly ordered project cards from a comma-separated `pages` parameter, with the same `title`, `meta`, `lead`, and `id` parameters as `page-list`; the inner Markdown is the lead. Also counted by the hub's rail.
- `pronunciation-name`: accessible audio pronunciation control.
- `units`: a unit chart in HTML, one 12 px square per counted thing, from inner lines `name | count | mark` (`ink`, `tone-2` to `tone-4`, `open`, `dashed`), with the key and its counts under the squares. `docs/figures.md`, Charts.
- `toc`: marks the page as wanting a table of contents (an optional `title` names the rail heading, default `Contents`; an optional `intro` lists the body block itself first under that name and gives it the anchor); `partials/block-body.html` renders it in the body block's rail (sticky on wide screens, two columns on phones) from the page's `section` shortcodes when it has them (About) or from its Markdown headings, and the prose drops its heading numerals. Where the shortcode sits in the Markdown does not matter.
- `youtube`: a video behind a key, `{{< youtube "ID" >}}` or `{{< youtube id="ID" title="…" caption="…" >}}` (`caption` replaces the channel). The poster, title, and channel are fetched at build time with `resources.GetRemote` inside `try`; the Play key links to the video, and `assets/js/video.js` (loaded only where used) swaps in the youtube-nocookie player. No third-party request leaves with the page; feeds get the poster linked to the video. Styled in `components/_video.scss`.

## Site versioning and deployment

- The footer format is `vMAJOR.MINOR.UPDATE`.
- The configured site era is currently `v8.1` under `[params.version]` in `hugo.toml` (v8 is Panel; v7 was the Helvetica era).
- `MAJOR` identifies the site era. Change `MINOR` only for a visible site-structure or publishing-system revision, not for routine content.
- `UPDATE` is the repository commit count supplied through `HUGO_SITE_UPDATE` by `tools/build-production.sh`.
- `params.version.update` is only a fallback for direct local Hugo invocations and can lag behind Git history.
- DigitalOcean App Platform watches `main`, uses Hugo Extended `0.164.0`, and runs `sh ./tools/build-production.sh`.
- There is no `.github/` workflow or automated test suite in this repository.

## Editorial style

### Authorities

- Use [The Chicago Manual of Style, 18th Edition](https://www.chicagomanualofstyle.org/) as the default authority for grammar, punctuation, capitalization, numbers, titles, and other general editorial questions.
- For technical content, supplement Chicago with the [Google developer documentation style guide](https://developers.google.com/style). Use Google’s guidance for technical voice, document structure, procedures, code examples, and developer terminology.
- Use the [Merriam-Webster.com Dictionary](https://www.merriam-webster.com/) as the default authority for spelling and word forms.
- Follow explicit repository house rules when they differ from any external authority. For technical content not covered by a house rule, Google’s guidance takes precedence over Chicago. Record each exception in this section so future editing remains consistent.

### Titles and headings

- Use sentence case for Note page titles and research entry titles because they are primarily statements or questions rather than conventional titles. Use Chicago-style Title Case for every other page title and heading, including headings within Notes.

### In-house dictionary

Use the forms below even when Merriam-Webster or a source uses another form. Entries are alphabetical, with one headword per entry. Preserve the original wording in direct quotations and the official styling of names and titles.

- **3D** *(noun or adjective)*: use this exact capitalization.
- **agent-friendly** *(adjective)*: hyphenate.
- **AI** *(noun or adjective)*: use this exact capitalization.
- **bookbinding** *(noun)*: write as one word.
- **bookmaking** *(noun)*: write as one word; use for the craft of making books.
- **CLI** *(noun or adjective)*: use this exact capitalization.
- **command line** *(noun)*: write as two words.
- **command-line** *(adjective)*: hyphenate.
- **email** *(noun or verb)*: write without a hyphen.
- **file-first** *(adjective)*: hyphenate.
- **file-native** *(adjective)*: hyphenate.
- **fine art** *(noun)*: write as two words.
- **fine-art** *(adjective)*: hyphenate.
- **Flâneur** *(proper name)*: preserve the capitalization and diacritic.
- **GitHub** *(proper name)*: preserve this capitalization.
- **handbound** *(adjective)*: write as one word without a hyphen.
- **human-computer interaction** *(noun)*: hyphenate **human-computer**.
- **iOS** *(proper name)*: preserve this capitalization.
- **keyboard-friendly** *(adjective)*: hyphenate.
- **local-first** *(adjective)*: hyphenate.
- **macOS** *(proper name)*: preserve this capitalization.
- **Obsidian** *(proper name)*: preserve this capitalization.
- **photobook** *(noun)*: write as one word.
- **plain text** *(noun)*: write as two words.
- **plain-text** *(adjective)*: hyphenate.
- **Plaintext Commons** *(proper name)*: preserve this spelling and capitalization.
- **plugin** *(noun)*: write as one word without a hyphen.
- **realtime** *(noun or adjective)*: write as one word without a hyphen.
- **set up** *(verb)*: write as two words.
- **setup** *(noun)*: write as one word.
- **website** *(noun)*: write as one word.
- **work in progress** *(noun)*: write as three words.
- **work-in-progress** *(adjective)*: hyphenate.

#### Preferred usage

- **everyone**: prefer over **everybody**.
- **someone**: prefer over **somebody**.
- **toward**: prefer over **towards**.

### Measurements, dimensions, and ranges

- Follow the [NIST Guide to the SI](https://www.nist.gov/pml/special-publication-811/nist-guide-si-chapter-7-rules-and-style-conventions-expressing-values) for unit spacing: put a space between the number and unit symbol, as in `0.5 mm`, `600 mL`, `8 km`, and `39.6 °C`.
- Plane angles are the spacing exception: write `45°` with no space. Use the degree sign (`°`), not the masculine ordinal indicator (`º`). For Celsius, `°C` is the complete unit symbol and still takes a preceding space: `39.6 °C`.
- Use the multiplication sign for dimensions: `10 × 22 m`, not `10 x 22 m`.
- Express every range with an en dash: `8–10 days`, `2025–26`, and `0.5–3.0 mm`. When both endpoints share a measurement unit, place it only after the second value.
- Keep established photographic format names closed: `35mm film`, `120 film`, `4×5`, and `6×17`.
- Preserve native syntax in code, CSS, filenames, URLs, postal addresses, and official product names.

## Conventions

1. Keep the site content-first and avoid adding a Node/npm pipeline without a concrete need.
2. Use descriptive titles and descriptions for search/social metadata.
3. Preserve semantic HTML, visible focus behavior, keyboard access, system dark mode, and high-contrast support.
4. Prefer browser-native features with graceful feature detection over polyfills.
5. Minimize third-party requests and optimize images before committing them.
6. Preserve unrelated working-tree changes and generated directories.

## Verification

There are no automated tests. Match verification to the change:

1. Run `hugo server -D` and inspect affected pages at multiple widths. The dev server renders to `public/`, so a production build run beside it overwrites what it serves with production-base pages until it rebuilds; restart it after `tools/build-production.sh`.
2. Run `sh ./tools/build-production.sh` and investigate new build warnings.
3. Exercise `?` search, keyboard navigation, and focus restoration when shared layout or JavaScript changes.
4. Emulate light and dark `prefers-color-scheme`; there is no theme toggle.
5. Check Notes filtering/backlinks, the Research hub's doors and Latest cards, stream Open Questions, an entry's Mentioned In and In This Stream blocks, lightbox controls, Text Fragment URLs, or pronunciation when touching those features.
6. Verify both browser and email outputs for Flaneur changes.
7. Inspect `/index.json`, `/index.xml`, aliases, redirects, `robots.txt`, and `sitemap.xml` when changing outputs or routing.
8. Run `make cards-check` before committing content. A production build warns about missing cards but still ships the fallback.
