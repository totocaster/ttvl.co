# ttvl.co Style Guide

This guide is the visual standard for ttvl.co. It records what a page looks like, why, and where each rule lives in the code, so new pages and components land in the same system instead of inventing their own. Editorial rules (spelling, capitalization, measurements) live in `AGENTS.md` under Editorial style; this guide covers everything a reader sees. Figures the site draws itself (diagrams, charts, timelines, and the interactive figures called instruments) have their own standard in `docs/figures.md`, which extends this one.

The standard is called **Panel**. It replaced Air on 2026-10-07 and ships as site version v8.0. The design canvas with the study, the menu and button variants, and every page mocked up is at <https://claude.ai/artifact/CYz5wjj2V8LQ1Y4uzVkeAk>. The voice is a technical instrument panel: the content sits alone in a column, and everything that describes it (dates, counts, sections, kinds) stands in a rail to its left, small and faint. Words in the chrome are set in IBM Plex Sans; numbers are set in IBM Plex Mono.

## Principles

1. **Content over chrome.** Body text is full ink at 18/28. Metadata is 14 px and faint; controls use 16 px labels. Nothing is smaller than 14 px, and every text tier passes 4.5:1 in both themes. The one exception is the edge print on the Contact Sheet's film: decorative, hidden from assistive tech, 12 px in one faint ink.
2. **The rail carries the metadata.** A page head and every block are two columns: a 192 px rail at left for the label, date, count, or kind, and the column for the content. On wide screens the rail is the page's one column of labels: a list's dates sit in it too, so titles and text start at one edge. Metadata stays in the rail; deks and resource links may sit under a title. A page carries one count at most, in its head rail (`75 notes`, with `Updated 2026-09-30` on the line under it): how many pages a hub lists. Block rails and end matter carry none; a reader who wants the number has it at the top. The one exception is the Projects facets, which are controls rather than labels and carry a count after each choice. On wide screens everything in the rail sits flush right against the gap, next to what it labels; when the rail stacks it returns to the left edge.
3. **Words in Sans, numbers in Mono.** Dates, counts, issue and entry numbers, sizes, and the version are set in Plex Mono with tabular figures. Every other label is Plex Sans in sentence case. No uppercase, no letter-spacing.
4. **One way to do each thing.** One page head, one block, one row, one card, one button, one legend, one form. Everything that is listed is a row: streams, doors, search results, the index's hubs, the pager.
5. **Hairlines you have to look for.** A line sits only under the masthead and over the footer; lists are held by space. Nothing frames a list. Frames stay on tiles, tables, sheets, and the quotation.
6. **Buttons are blocks.** A control is a flat block on a hard offset shadow. Pressing moves the block into its shadow. No gradients, no glow.
7. **The look is the stylesheet.** Markup stays semantic and shared; a section never restyles a shared pattern locally.

## Type

Two families, self-hosted as subset WOFF2 files under `static/fonts/plex/`, declared in `assets/scss/_fonts.scss`, with the Sans Regular and Mono Regular files preloaded from `partials/head.html`.

- Sans: `"IBM Plex Sans"`, then `system-ui`, Helvetica Neue, Arial. Weights 400, 400 italic, 500, 600.
- Mono: `"IBM Plex Mono"`, then `ui-monospace`, SF Mono, Menlo. Weights 400 and 500. For numbers in the chrome and for code.

Weights are 400, 500, and 600. `strong` is 600. Weight 700 is retired.

### Sizes

| Size | Line | Used for | Variable |
|---|---|---|---|
| 28 px | 36 px | The page title (`h1`) | `$font-size-title` |
| 28 px | 34 px | The page title on phones | `$font-size-title-narrow` |
| 26 px | 34 px | The search field | `$font-size-search` |
| 22 px | 30 px | Research entry titles | `$font-size-entry` |
| 18 px | 28 px | Body text, every heading below the title, rail headings, row and card titles | `$font-size-base` |
| 16 px | 24 px | Deks, table cells, navigation, and control labels | `$font-size-dek` |
| 14 px | 20 px | Labels, meta, captions, legends, chips, the footer, code blocks | `$font-size-small` |

### Voices

| Voice | Spec | Where |
|---|---|---|
| Title | Sans 28/36, 400, ink | `h1` |
| Section heading | Sans 18/28, 600, ink, a Mono numeral in the rail from 02 (01 is the opening under the title) | `h2` in prose, About's principles |
| Rail heading | Sans 18/28, 600, ink | Block labels |
| Subheading | Sans 18/28, 400 italic, ink | `h3`–`h5` in prose |
| Body | Sans 18/28, 400, ink | Prose, row titles, card titles (500) |
| Prose link | Body, 500, underlined | Links inside running text |
| Quiet link | 400, no underline until hover | Row and card titles, rail links, footer |
| Head dek | Sans 18/27, muted | The line under a page title |
| Dek | Sans 16/24, muted | Under row and card titles |
| Label | Sans 14/20, faint, sentence case | Rail lines, tails, legends, chips, captions (muted), footer |
| Number | Mono 14/20, tabular, inherits color | Dates, counts, issue and entry numbers, sizes, the version; `time` and `.n` |
| Nav | Sans 16/25, muted; current in ink, underlined | The masthead |
| Control | Sans 16/24, 500 | Buttons, resource links, filters, the search key |
| Code | Mono 16 inline; Mono 14/22 in sheets and terminals | |

Headings follow the house rule in `AGENTS.md`: sentence case for Note and research entry titles, Chicago Title Case for everything else.

## Color

Themed colors come only from the custom properties in `assets/scss/_tokens.scss`. Dark mode and high contrast override tokens, never component rules.

| Token | Role | Light | Dark | Contrast (light / dark) |
|---|---|---|---|---:|
| `--ground` | Page background | `#fff` | `#141414` | |
| `--ink` | Text, frames, buttons, the masthead rule's pair | `#000` | `#ededed` | 21:1 / 15.8:1 |
| `--ink-muted` | Deks, captions, the nav at rest | `#555` | `#b5b5b5` | 7.5:1 / 9:1 |
| `--ink-faint` | Labels, meta, legends, rail lines, the subscribe key's shadow | `#6e6e6e` | `#929292` | 5.1:1 / 6:1 |
| `--ink-quiet` | The qualifier after a row's title (`Thinking`, `024 · Question`) | `#a3a3a3` | `#626262` | 2.5:1 / 3:1, below the floor by choice; high contrast lifts it to muted |
| `--rule` | The hairline under the masthead, inside tables | `#f2f2f2` | `rgba(255,255,255,.06)` | barely there |
| `--edge` | Frames: tiles, sheets, figures, keycaps, the quotation | `#d9d9d9` | `rgba(255,255,255,.2)` | |
| `--surface` | Raised panels: sheets, hover tints, the selected search row | `#f7f7f7` | `rgba(255,255,255,.05)` | |
| `--surface-input` | Form fields | `#fff` | `#1e1e1e` | |
| `--highlight` | Text fragments and selection | yellow, 80% | amber, 30% | |
| `--signal` | What is live: the current month, a pulse's newest mark in its first week, the focus ring | `#ff4f00` | same | never under text |
| `--film` | The Contact Sheet's strip of film | `#e6e6e6` | `#262626` | its edge print is faint: 4:1 / 4.6:1 |
| `--tone-2`, `--tone-3`, `--tone-4` | The steps after ink in a drawing or chart, for ordered categories and context marks; never text (`docs/figures.md`) | `#4f4f4f`, `#7a7a7a`, `#a3a3a3` | `#b0b0b0`, `#7f7f7f`, `#5c5c5c` | 8.2 / 4.3 / 2.5:1 light, 8.5 / 4.6 / 2.8:1 dark |
| `--term`, `--term-ink`, `--term-faint` | The terminal block, dark in both themes | `#161616`, `#e6e6e6`, `#8f8f8f` | `#0a0a0a`, same, same | |
| `--blueprint` | A concept's tile: its frame and 2 px shadow, the color of its blueprint's lines | `#1a4ca8` | `#969ca3` | 7.9:1 / 6.7:1 |
| `--tile-dim` | A picture tile's brightness at rest: cards, research plates, leaves | `1` | `.86` | high contrast keeps `1` |

High contrast (`prefers-contrast: more`) folds faint into muted, turns edges and rules to ink, and flattens surfaces.

Deliberate exceptions keep literal colors and say so in a comment where they live: controls over photographs (the lightbox, the viewers' fullscreen key and status badge), the viewers' media wells, the terminal, and print.

## Space

Every margin, padding, and gap uses a step. Spacing never uses rem or em.

| Step | Value | Variable |
|---|---:|---|
| 1 | 4 px | `$space-1` |
| 2 | 8 px | `$space-2` |
| 3 | 12 px | `$space-3` |
| 4 | 16 px | `$space-4` |
| 5 | 24 px | `$space-5` |
| 6 | 32 px | `$space-6` |
| 7 | 48 px | `$space-7` |
| 8 | 64 px | `$space-8` |
| 9 | 96 px | `$space-9` |

### Rhythm

| Between | Space |
|---|---:|
| Masthead and the page head | 56 |
| Page head and the first block | 48 |
| Blocks | 64 (40 between tight blocks: year groups, end matter) |
| A rail heading and its meta line | 4 |
| Paragraphs, lists, quotations | 18 |
| Prose `h2`: above / below | 40 / 8 |
| Prose `h3`: above / below | 24 / 8 |
| Rows | 4 apart; 16 with deks |
| Figure: above / below / caption | 32 / 48 / 8 |
| A form and its legend | 12 |
| Last block and the footer | 96 |

A heading directly under a heading sits 8 px below it. Media directly under a heading takes the heading's 8 px.

## Layout

| Width | Value | For |
|---|---:|---|
| Outer page | 1200 px including 40 px side padding (20 on phones) | Masthead, main, footer |
| Rail | 192 px, then a 48 px gap | Labels, dates, counts, kinds, headings of blocks |
| Column | 880 px after padding, rail, and gap | Rows, cards, prose blocks |
| Measure | 640 px | Running text, deks, forms, legends |
| Bleed | 760 px | Figures, sheets, terminals, tables |
| Inner page | 1120 px | Viewers and wide tables, which reach back across the rail (galleries stay in the column) |

The rail stacks at 1024 px, with its lines joining at 12 px gaps. The phone breakpoint remains 768 px: the masthead nav becomes one line that scrolls with a fade, the index becomes one column, and row tails drop below their titles. Card grids adapt independently: each card needs 240 px, giving three columns at full desktop width and two at intermediate widths; on phones a card lies down, one to a row (Cards).

## The Grammar

Each pattern below is one partial or shortcode and one stylesheet. Use them; don't rebuild them.

### Masthead

```html
<header class="site wrap">
  <a class="logo" href="/"><img src="/ui/ttvl_signature.png" srcset="…" alt="Toto Tvalavadze"></a>
  <button type="button" class="search-key" aria-haspopup="dialog" aria-keyshortcuts="?" aria-label="Search" title="Search (?)"><svg class="icon icon-search">…</svg></button>
  <nav class="nav" aria-label="Primary"><a href="/projects/">Projects</a> … <a href="/about/">About</a></nav>
</header>
```

Two lines. On wide screens the signature (64 px; black strokes on transparency, `static/ui/ttvl_signature*.png`) and then the nav stand on the column's edge, exactly above the title, and the search key, a lone 18 px stroke loupe in faint ink, sits flush right in the rail on the nav's line; nothing else is in the rail. When the rail stacks the signature is at left with the loupe at right, and on phones the signature is 32 px and the nav is one line that scrolls with a fade. Padding 36 above, 16 below, then one `--rule` hairline. The logo is a `p` on every page; the page head owns the `h1`. The loupe is a button: a click opens the overlay exactly as the `?` key does, and the overlay itself teaches the keys.

Rendered by `partials/header.html` and `partials/nav.html`, styled in `_layout.scss`.

### Footer

96 px after the last block, one `--rule` hairline above it (the masthead's mirror), faint 14 px, numbers in Mono. On wide screens it stands on the page's grid like the masthead: the version (`v8.0.351`) flush right in the rail, `© 2008–2026 Toto Tvalavadze` at the column's edge, `Colophon · Index · RSS` at the right. Stacked, the copyright and version share a line and the links follow. On phones and coarse pointers each link is a 44 px target, its padding taken back in its margin so the line looks the same. On dispatch pages: `ttvl.co · Archive`.

### Page Head

```html
<header class="page-head">
  <div class="rail"><p><time>2026-10-06</time> · <span class="n">019</span></p><p><a href="…">Ambient Computing</a> · Progress</p></div>
  <div class="main">
    <h1>A wall screen that reports the studio</h1>
    <p class="page-dek">…</p>
    <p class="strip"><a class="chip chip--external" href="…">GitHub</a>…</p>
    <nav class="category-filter">…</nav>
  </div>
</header>
```

The rail holds at most two lines and never runs to a third at full width; the column holds the title, the dek where the page has one, the strip of doors from `resources:` front matter, and on Notes the filter; on Projects, once the rail stacks, the Filter key and its chips. The rail's first line starts 11 px down so it sits on the title's x-height. The head starts 56 px under the masthead and the first block 48 px under the head.

| Page | Rail line 1 | Rail line 2 |
|---|---|---|
| Note | `2026-02-21` | `Notes · Thinking` (both link) |
| Project page | `2026-05-07` | `Project Humane · Project` (hub links) |
| Concept | `2026-12-07` | `Concepts` (links to the collection) |
| Concepts hub | `2 concepts` | `Updated 2026-12-08` |
| Section article (Darkroom, Bookbinding, notebook guide) | `2024-12-24` | `Darkroom` |
| Trace | `2026-09-19` | `Traces · 3D scan` |
| Research entry | `2026-10-06 · 019` | `Ambient Computing · Progress`; `· answers 003` when it closes a question |
| Dispatch | `2026-09-02 · 016` | `The Flâneur · Dispatch` |
| Log month | `Month 93` | `Log` |
| Hub (Notes, Projects, Traces, Leaves, Log, Darkroom, Bookbinding, Project Humane, Obsidian) | `16 notes` | `Updated 2026-10-06` |
| Research hub | `28 entries · RSS` (every stream) | `Updated 2026-10-19` |
| Research stream | `24 entries · Active` | `Updated 2026-10-06` |
| Archived stream | `4 entries` | `Archived 2026-12-11` |
| Newsletter | `16 dispatches` | `Updated 2026-09-02` |
| Home | `Public notebook · since 2008` | |
| About | `Updated 2026-09-16` | |
| Colophon | `v8.0.351` | |
| Index | `78 entries` | |
| 404 | `404 · Not found` | the path that was asked for |

Counts read as words after the number: `13 pages`, `1 page`. Hubs use their own noun: notes, projects, months, dispatches, leaves, traces, entries. Every hub reads the same way: the count on the first line, with anything else the hub carries after it (a stream's status, the journal's feed), and `Updated` with the newest page's date on the second. A stream names no parent: the masthead already marks Research as current. When the rail stacks the two lines join on one, 12 px apart. `hide_title: true` suppresses the whole head. Front matter `head_title` replaces the title with another line (About opens with its sentence) and `head_dek` replaces or, when empty, removes the dek.

Rendered by `partials/page-head.html`; the rail lines come from `partials/page-meta.html`, which returns them as a list.

### Block

```html
<section class="block">
  <div class="rail"><h2>Projects</h2><p class="meta"><a class="door" href="/projects/">All projects<span class="door-arrow" aria-hidden="true">→</span></a></p></div>
  <p class="lead">…</p>
  <div class="main">…</div>
</section>
```

The unit of every page below the head. The rail holds a heading and, where there is something to say, one meta line: `All notes →` where the home page lists a few of many, `RSS` on the research ledgers, `Updated 2026-09` on About's record. Never a count: the head rail already says how many the page lists. A link to the rest of a block's list is a door (`partials/rail-door.html`): on wide screens its words end flush with the heading and the `→` hangs in the gap, 10 px past them, pointing at the column like the contents lamp; under the hand the words go ink and underline and the arrow lights in `--signal`. When the rail stacks, the arrow follows the words. In a shortcode's `meta`, a Markdown link whose text ends in ` →` becomes a door.

A lead, where a block has one, is a sentence that introduces its list, written in the dek voice (16/24, muted) and held to the measure. It is never in the rail: it stands between the rail and the column. On wide screens it takes the heading's line in the column, on the heading's baseline, and the column follows on the next row, 12 px under it: a ledger's list still reaches back into the rail, and anything else (a card grid) stays in the column under the lead. When the rail stacks it follows the heading, 4 px under it, and the column follows 12 px after. A block whose rail is empty (an article's body) still keeps the grid, so prose and figures align with every other column on the site.

- `.block.year`: a year or letter group directly under a hub's head; tight blocks sit 40 px apart.
- `.block.entry`: a research entry on a stream page; the rail holds `date · number`, then the kind.
- `.block.end`: end matter; sits 64 px after the body, 40 px after another end block.
- Markdown-authored pages (About) wrap each section in the paired `section` shortcode: `{{< section title="Record" meta="Updated 2026-09 · Not awards. Things that exist." id="record" >}}…{{< /section >}}`. The shortcode closes the body block the template opened and reopens it after itself, so it only works in content rendered through `partials/block-body.html`. Numbers in `meta` are set in Mono automatically and `[text](url)` links work there; `id` defaults to the anchorized title. Hubs that curate lists in Markdown use `page-list` and `project-grid` with `title`, `meta`, and `lead` parameters, which emit a block each; they no longer write `##` headings around them. All three shortcodes emit the lead as the block's `p.lead`.

### Prose

The article body is one block with an empty rail. Prose holds the measure.

- Paragraphs 18 px apart. Lists indent 24 px, markers faint.
- `h2` carries a Mono numeral in the rail from a CSS counter, starting at `02` since the opening under the title is `01`; `h3` carries none. On phones the numeral sits inline before the heading.
- Prose links are 500 and underlined.
- Lists in prose: on wide screens the text stands on the paragraph's edge and the bullets and numbers hang outside it, in the gap; when the rail stacks they indent 24 px as usual.
- Quotations: a 2 px `--edge` rule at left, 20 px padding, full ink; `.quote-attribution` in the label voice under it.
- A `---` renders as a 128 px `--edge` rule at the left. Inside a `section` shortcode it renders as space.
- The table of contents (the `toc` shortcode, wherever it sits in the Markdown) renders in the body block's rail under a `Contents` heading (a page may name it: About's reads `On this page`, and may list the body itself first, as About's `About`), listing the page's `section` shortcodes where it is built from them (About) and its Markdown headings otherwise, 16 px above the list: a numbered list in the label voice with Mono numerals, muted links, sticky 24 px from the top while the page scrolls. On wide screens the entries sit flush right, their numerals in a column against the gap and the lamp in the gap itself; stacked, they read left to right as before. The entry whose section is in view (the last heading above the top third of the window) is in ink with the lamp, a 6 px `--signal` dot, hanging in the gutter before its number so the entry never rewraps; set by `assets/js/toc-spy.js`. Above the first heading nothing is lit. The prose then carries no heading numerals. At 1024 px and below it stacks above the body in two columns.
- Tables: a 1 px ink rule under the header row, `--rule` hairlines between rows, no frame. Headers in the label voice, 500. Cells 16/23. `{.wide}` spans the column.
- Code: untagged and data fences are sheets, `sh`/`bash`/`shell`/`zsh` fences are terminals, dark in both themes. Radius 2. The sheet's filename kicker is Mono, faint. Comments are the only colored token.
- Inline code is Mono 16, no background.
- Keycaps (`kbd`): Mono 14, 1 px `--edge` with a 2 px bottom edge, radius 2, `--surface` fill. Unchanged by the button rule.

### Figures

- Bleed width (760 px), block image, 32 px above, 48 px below. Screenshots and renders carry a 1 px `--edge` frame with radius 2; photographs in letters (`class="plain"`) are unframed.
- A picture stands within the window: it is never taller than 760 px or 86% of the window's height, whichever is smaller (`$figure-max-height`), and keeps its proportions, so a tall photograph narrows instead of running past the screen. It stays at the column's edge with the caption under it. Images written as Markdown paragraphs follow the same rule, except in dispatches, which have their own (Page by Page, Dispatch); a `figure.pair` shares its width between its two pictures and keeps it.
- Captions: label voice, muted, 8 px under, held to the measure. No numbering.
- `class="portrait"` holds tall captures to 360 px.
- Transparent character renders use `class="plain"` to sit directly on the page ground. Preserve the original render's color, texture, and lighting; set any labels in the page's Plex captions.
- The `clip` shortcode: the same frame with nothing over the picture, the caption below. Readers who prefer reduced motion get the poster and controls. A dispatch's email shows the GIF beside the clip's MP4 instead (`tools/clip-gif.py`), or the linked poster.
- Drawings, charts, and instruments follow `docs/figures.md`: SVG in an eleven-value drawing palette that the stylesheet maps to the tokens, inlined by the `drawing` shortcode so it follows the theme, and unframed like a table; bar lists and unit charts in HTML (`bars`, `units`); instruments in a well with their controls above and a readout under it.

### Rows

```html
<li class="row"><span class="row-meta"><time>2026-06-28</time></span><span class="row-main"><a class="row-title" href="…">Hands Are Not Cursors</a> <span class="row-tail">Thinking</span><span class="row-dek">…</span></span></li>
```

The one grammar for anything listed, light and dense as it was in Air. Two columns: the meta column and the title, with the tail inline after the title in the label voice and an optional dek under it. No hairlines: rows sit 4 px apart, 16 px apart with deks; titles at 16/24, deks at 16/23 muted and held to the 640 px measure. On wide screens a list inside a block reaches left across the gap so its meta column is the rail itself (192 px, then the 48 px gap), and the key sits flush right against the gap, next to its title; when the rail stacks it is left-aligned, like the headings above it. Lists inside a body whose rail holds the table of contents and inside a stream entry keep a 128 px column. The search overlay draws its own rows (section, title and excerpt, the date at the right).

- The meta column holds the ordering key or the kind: a date, `#016 · 2026-09` for dispatches, `Hub` / `Note` / `Project` / `Log` / `Research` / `Dispatch` / `Page` in end matter, `The essay` on the newsletter's doors, `Model` / `Lights` on the bench, `← 018` / `020 →` in the pager. A list with nothing to order by (the Index's Start Here) leaves the column empty on wide screens, where it is the rail, and drops it when the rail stacks.
- The tail holds one qualifier, the same kind in every row of a list: the category on Notes (`Thinking`), `024 · Question` on research lists, the venue on About's record, the date in end matter, `#008 · 2024-01` on the newsletter's doors. Home lists carry none; a count never rides in a tail.
- Numbers in either column are wrapped: `<time>` for dates, `<span class="n">` for everything else.
- The search overlay's rows are the same markup; the selected row takes a `--surface` wash 12 px wider than itself.
- On phones the tail drops under the title and the meta column fits its content, 96 to 136 px, with a 16 px gap before the title, so `#016 · 2026-09` never crowds the words.

Rendered by `partials/row.html`, styled by `components/_row.scss`.

### Ledger Blocks

A block whose column starts with a list is a ledger: on wide screens its rail heading takes its own line, and the list below uses the rail as its meta column, so the page keeps one column of labels. Nothing groups rows inside a block: a year, a stream, or a kind of record is a block of its own, its name in the rail and a qualifier (the newsletter's `as Dreaming with One Eye Open`) under the name as its meta line. Ledger mode is set by the content (`:has()`) or by a `ledger` class on the block. The Index's A–Z letters are the one list that keeps headings inside its block: a three-column index, not a ledger. At 1024 px the rail stacks; rows keep a 128 px meta column, its keys reading left, until the phone breakpoint, where it fits its content between 96 and 136 px.

### Cards

```html
<div class="card" data-category="obsidian">
  <a class="tile" href="…"><img …></a>
  <p class="card-label"><time>2026-06</time> · Obsidian</p>
  <a class="card-title" href="…">Triage</a>
  <span class="card-dek">Resurfaces unprocessed notes in an Anki-style triage queue.</span>
</div>
```

A 16:9 tile on a 1 px `--edge` frame with radius 2 over `--surface`, grayscale at rest; one label line (`date · hub` for projects, `Concept · hub` for concepts, `date · kind` for traces, `Since 2023 · Gallery` for ongoing work, `date · stream` for research entries); the title at 500; the dek. Nothing changes at rest. Under the hand, anywhere on the card, the tile alone becomes a key: the frame turns ink, the 2 px ink shadow appears, the poster colors, the title underlines; pressing drops the tile into its shadow, like every other key. The tile keeps a 2 px margin at right and below for the shadow. Up to three columns in the 880 px column, each at least 240 px wide; two at intermediate widths. Gaps are 32 × 24 px.

On phones a card lies down: one row with the tile at left, 128 px wide, and the label, the title (16/24, 500), and the dek (14/20) beside it, the label's capitals at the tile's top; cards sit 20 px apart in one column. Same markup, and the tile keys under the hand as on wider screens. Research cards keep their plates at full size and stand as they do elsewhere, 24 × 12 px apart.

In dark mode a tile's picture rests one step down, at `--tile-dim` (86%), so a white poster is not the brightest thing on the page, and lights fully under the hand with its color; light mode and high contrast keep it at full. A research card's plate and picture take the same step together and read as one surface, white again under the hand. The Loose Leaves' paper scans take it too.

Pictures are served at the size they are shown. Card tiles cover 640 × 360, gallery thumbnails 600 × 450 (a single-picture gallery 1520 px wide), and Loose Leaves 300 × 540, each as WebP at quality 80 through `partials/sized-image.html`, with `width` and `height`. The links around gallery and leaf tiles keep the originals, which the lightbox opens. Prose figures, Markdown images, social cards, and Open Graph images are not resized.

A concept's card (`.is-concept`) shows its blueprint instead of a poster: the model's lines on drafting paper, blue lines and a pale blue grid on white, light gray lines on dark gray paper in dark mode (a `<picture>` picks the `-dark` file). At rest the tile keeps its color on a `--blueprint` frame with a 2 px `--blueprint` shadow, so concepts read at a glance among the gray posters; under the hand the frame and shadow turn ink like every card's, and pressing drops the tile. `Concept` stands in ink where a project's date would be. The files come from `tools/blueprint.py` (`docs/concepts.md`); a concept without `blueprint` shows its `image` like a project.

A research entry's card (`variant: research`, `.research-card`) has no dek; its tile is a white plate in both themes (resting at 86% in dark), the colors the entries' diagrams are drawn in, with the entry's `image` or first figure or clip poster contained whole inside it, 12 px clear of the frame; an entry with no picture shows its number in Mono 40 and its kind on `--surface` instead. Rendered by `partials/card.html`.

Research entries can set `image_presentation: cutout` for a transparent render: its card uses `--ground` and retains the image's original color at rest.

### Doors, Chips, and the Strip

The strip under a page title is one row of keys: chips share edges (`margin-left: -1px`), the first and last carry the 2 px outer radius, and the whole row sits on one 2 px ink shadow. Each chip uses the 16/24 control voice, a 1 px ink frame, 3 × 12 px padding, `--ground` face; `↗` after an external door and `↓` after a file, with the size in Mono after a file. Hover tints the face `--surface`; pressing fills it ink. When the rail stacks, the row falls apart into single keys, each on its own shadow, 12 px apart. Keys are at least 32 px high, or 44 px on phones and coarse pointers. Rendered by `partials/resource-strip.html`.

### Buttons and Forms

Every button is a block on a hard shadow. Pressing (`:active`) moves it into the shadow; `:focus-visible` draws a 2 px `--signal` ring 2 px out.

| Control | Face | Shadow | Height |
|---|---|---|---|
| Primary action: subscribe key, `.btn` | ink, ground text, 16/24 500 | 3 px `--ink-faint` | 40 |
| Secondary action: quiet `.btn`, viewer bar buttons | ground, ink text, 16/24 500 | 2 px ink | 32 |
| Resource links: chips | ground, ink text, 16/24 500 | one 2 px ink shadow under the joined row | 32 |
| Pills on `/links/` and `/found/` | ground, ink text, 16/24 500 | 2 px ink | 44 |
| Inline pronunciation action | ground | 1 px ink | 32 |
| Selection: segmented control | joined 16/24 keys; the selected key is ink | one 2 px ink shadow | 32 |

All action and selection controls have at least 44 px targets on phones or coarse pointers. Compact controls use 32 px on desktop; primary actions and fields use 40 px. Primary hover uses muted ink, secondary hover uses surface, and selected segments use ink. Pressing an action moves its key into the shadow; joined keys move as one group. Disabled buttons keep their geometry and do not press. Focus uses the signal ring.

Every block carries a right and bottom margin equal to its shadow, so nothing clips at a column edge.

The subscribe form: a 40 px input, 44 px for touch (1 px ink frame, `--surface-input`, radius 2, the same box as the key beside it in every browser), a 12 px gap, the key. The legend sits 12 px under it and reads `Seasonal, not monthly · one click to leave` wherever the form appears (home, newsletter, About, dispatch end, `/links/`). No boxes around forms.

### Legends

A `p.legend` in the label voice explains the thing directly above it, in the column, never in the rail: under the subscribe form, under the Walks switches (what pressing does), under the stream doors (what the pulse marks mean), under the contact sheet, under a viewer (how to orbit, the download), under the index's letters (what the mail icon means), under the pager (which keys move).

### End Matter

Every article ends with one block, `Mentioned In`, 64 px after the body: nothing but the heading in the rail, and rows keyed by what each page is, with the page's date as the tail where it has one. A root page such as About is keyed `Page` and carries no date. Hubs first, then pages newest first. A research entry adds a second block, `In This Stream`, with the stream's name as its meta line and two rows, `← 018` and `020 →`, then a legend with keycaps: `← → move between entries`. The relation words of the old `Related` block are retired; an entry that answers a question says so in its head rail.

A research question keeps its original body and shows each answering entry in full before the end matter, oldest first. Each uses the entry layout: `Answer` and the answer's date and number in the rail, its linked title, text, and media in the column. The head's `answered in 026` link jumps to this section; the answer title opens its standalone entry. Embedded answers are omitted from Mentioned In.

Rendered by `partials/mentioned-in.html`, `partials/research-answer.html`, and `research/single.html`.

### Filter Rail and Switches

Notes: `nav.category-filter` under the hub's dek, chips in the control voice, faint, 20 px apart, the active one in ink and underlined 5 px below the baseline. No arrow to a hub, no dek that changes with the filter.

Projects: three facets in the rail beside the cards (`partials/project-facets.html`, `sections/_projects.scss`): Show (All, Projects, Concepts; only while a concept is listed), Hub (Every hub, then one per hub, named by its `filter_label` and ordered by its `filter_weight`), and You can take (Anything, Files to print or make, Code on GitHub). Each facet is drawn like the contents rail: its name where `Contents` would be (body size, SemiBold, 16 px above the first choice), its choices as the entries (14/20, muted, flush right, 8 px apart, each a key 28 px tall), and each count in Mono in the numeral column against the gap. The chosen choice is in ink; a real choice also lights the signal lamp in the gap, while the everything choices (All, Every hub, Anything) stand in ink without it, so the rail at rest has no lamp. Facets stand 32 px apart. A count says how many cards the choice would show with the other two facets as they are; a choice that would show none is quiet and does not press. Pressing the chosen choice again releases it. Under the hub list, once a hub is chosen, `Open the hub` is its door, the words flush with the counts and the arrow in the gap; `Clear all` ends the rail while anything is chosen. On wide screens the rail stays in view as the cards scroll (sticky, 24 px from the top). What you can take comes from each page's links: a file under `/downloads/` or a Printables, MakerWorld, Thingiverse, or Thangs page is a file to print or make, a GitHub link is code (`partials/project-offers.html`). When nothing matches all three, the column says so with `Clear all` beside it.

When the rail stacks, the facets leave it: a `Filter` key (a quiet button with the filter mark, `· 2` after it while two facets are chosen) sits under the dek with one chip per choice beside it, each removing its choice. The key opens a sheet from the bottom (a native `dialog`, 600 px at most, an ink frame, the page dimmed behind it), the same three facets as rows 44 px tall with a 16 px ring before each choice, filled when chosen, and the count at right; its foot holds `Clear all` and the primary key, `Show 12 projects`, which closes it. Escape, Close, and a press on the dimmed page close it too, and focus returns to the key.

Research: door switches like the Index's, one per stream, at least 280 px wide so the pulse reads day by day (two or three across, one on phones). The tile holds the stream's name, `27 entries · Active` in the label voice, the pulse across its full width, and the stream's description muted; the whole tile opens the stream, and nothing filters. The pulse is 91 marks, one per day for 13 weeks, oldest at left, 1 px apart and bottom-aligned in an 18 px strip: an empty day is a 2 px `--edge` stub, a day with entries an ink mark from 6 px (one entry) to 18 px (six or more), and the newest mark takes `--signal` while it is less than a week old. The legend names the span. Rendered by `partials/research-pulse.html`, styled by `sections/_research.scss`.

Index: the same tiles as doors (`.switches.doors`, `a.switch.door`), three across (two on phones), one per hub with its title and `filter_dek`, the whole tile a link. Under the hand it stands up like a pressed switch (ink frame, shadow, ground) and pressing drops it; no lamp, no count, no door line, since the tile is the door.

Both hubs: while a category or hub is chosen, the qualifier that would only repeat it steps aside (a note's category tail, the hub in a card's label, both marked `.filter-key`). The head rail's count follows the filter (`12 projects`, `2 concepts`, `35 projects and concepts`): `count.html` with `live` wraps it as `.count[data-singular][data-plural]`. On Notes, `category-filter.js` reads every `.category-filter` chip, shows and hides the `[data-category]` items of every `[data-filter-group]`, and keeps the state in `?category=`. On Projects, `project-facets.js` reads each card's `data-category`, `data-show`, and `data-take`, keeps both sets of facets in step, and keeps the state in `?show=`, `?hub=`, and `?take=`; an old `?category=` link opens as `?hub=`. Groups carry no count of their own.

### Search Overlay

Full ground. Centered, 96 px down: a “Search site” label and a Close button, a 26/34 input with a visible prompt and focus ring, then desktop keyboard hints (`↑ ↓ select · ↩ open · esc close · ? opens search from any page`). Results use rows: section as meta, title with matches marked, a short excerpt around a match, and date as the tail. On phones the section and date share a line above the full-width title, and excerpts take at most three lines. Keyboard hints hide for touch. Close, Escape, and the backdrop restore focus to the opener. The selected row takes a `--surface` wash. The count under it: `4 results`. Built by `assets/js/search.js`, styled by `components/_search.scss`.

## Page by Page

- **Home.** Head: the intro sentence as the title, the second sentence as the dek, rail `Public notebook · since 2008`. Then six blocks: The Flâneur (`All dispatches →`; a sentence, the form and legend, the five latest dispatches as rows), Projects (`All projects →`; the featured cards), Notes (`All notes →`; five rows without tails), Research (`All entries →`; five rows without tails), the latest month (its title as the rail heading, `Log · all months →`; the month's content), Get in Touch (`toto@ttvl.co`).
- **Notes hub.** Head with the filter and the only count. One tight year block per year: `2026`, rows `date | title | category`.
- **Note.** Head, the body block, Mentioned In.
- **Projects hub.** Projects and concepts together, newest first. Head (`35 projects and concepts`, or `33 projects` when no concept is listed), the dek, and on phones the Filter key. Then one block: the facets in its rail (Filter Rail and Switches) and the cards in its column, grouped by year (`Ongoing`, `2026`, …) under headings in the column. Because the rail holds the facets, the years are headings rather than ledger blocks; this is the one hub where that is so. A concept groups under the year of its date. The hub doors under the facets link to the hubs, so the page has no end matter.
- **Concepts.** The grid at `/concepts/` lists unbuilt ideas by their most recent update. Each article ends with a dated Work Log. Set `lastmod` when you add an entry. Its rail links to All projects. The masthead marks Projects as current here and on each concept page. A concept lives in `content/concepts/<slug>.md`. Its `concept` block holds the card image, with an optional category and description. When the idea becomes a project, move the page to `content/projects/<slug>.md`, rename `concept` to `project`, and add the year. Keep the old address as a Hugo alias and [set up a permanent redirect](concepts.md).
- **Long articles** (the notebook system and its guides, Walking) call the `toc` shortcode and get the table of contents in the body block's rail.
- **Project page.** Head with the strip. The body block. Mentioned In. The `resources` manifest, where a page writes one, stays in the body and renders as plates (`.files`, three across, two on phones): the switch tile with the type at the top (a format such as `PDF` or `STL` in Mono, a destination such as `Printables` in Sans), the title at 500, a muted note, and `68 KB · Download ↓` or `printables.com ↗` under it; the whole plate is a door that stands up under the hand. A file link inside a paragraph is a small inline key on a 1 px shadow with `PDF ↓` after the words.
- **Section hubs (Darkroom, Bookbinding, Project Humane, Obsidian, the notebook system).** Head with the intro as the dek. One block per `page-list` or `project-grid`, titled from the shortcode, with the lead (where one is written) on the heading's line in the column.
- **Research hub.** Head with the intro as the dek and the all-streams `RSS` after the count in the rail; under the dek one door per stream with its pulse, and the legend (Filter Rail and Switches). Then Latest: the six newest entries from every stream but the archived ones as cards (Cards). Then the Archive, when a stream has been set aside: rows `date | stream`, keyed by the date it was archived, with the stream's description as the dek, and a legend. An archived stream has no door. The stream pages list every entry; the hub does not.
- **Research stream.** Head with the brief as the body block. Bench: rows `Model | text`. Open Questions: rows `date | title | 024`; a closed question is struck through in the meta column. Then an `Entries` block whose column is empty, followed by one `.block.entry` per entry, newest first: rail `date · number` then the kind, column the title at 22/30 and the entry in full. Entries sit 56 px apart; the first sits 16 px under the Entries heading.
- **Research entry.** Head (`date · number` / `Stream · Kind`, with links to questions answered or to inline answers). Body. Answer blocks for an answered question. Mentioned In. In This Stream, with the legend. The arrow keys keep working.
- **Log hub.** Head. The Archive block directly under it, with the year-by-month grid: Mono 14, 64 px year column, twelve cells, hairlines between years, voids as `··`, the current month in 500 with a 2 px `--signal` underline; on phones and coarse pointers each year is a 44 px row and each month fills its cell. Under the grid the legend: `The six latest months follow in full. Every month opens from the grid.` Then the six latest months, newest first: the month as the rail heading (linked), its content in the column. Nothing follows them.
- **Log month.** Head (`Month 93` / `Log`), with no dek unless the month writes its own description. Body. In the Log (`All months →` in the rail): two rows, `← 092 | 2026-08` and `094 → | 2026-10`, then the keycap legend `← → move between months`; the arrow keys follow them (`assets/js/pager.js`, shared with research entries). Then the Archive block.
- **Newsletter.** Head with the intro as the dek, the form and legend in the column. Start Here: rows `The essay | title + dek | #008 · 2024-01`. Contact Sheet: a strip of 35mm film in true proportions (`--film`, perforations punched through to the ground), one 3:2 frame per dispatch with a cover, newest first, ending in a cut leader. The edge print, all in `--ink-faint` and Plex Sans Condensed at 12 px: the title where a stock name runs and the `16A` mark above the frame, `▸16` and the publication date below. It scrolls sideways; an edge with more frames beyond it fades (`assets/js/film-strip.js`). Under the hand the frame's edge print turns ink; the photograph gets no frame. The legend sits under the strip. Then one block per year, the year in the rail (2021 adds `as Dreaming with One Eye Open` under it as its meta line), rows `#016 · 2026-09 | title`.
- **Dispatch.** No masthead: the engraving centered, 120 px tall. Head (`2026-09-02 · 016` / `The Flâneur · Dispatch`, the subtitle as the dek). The letter, its photographs unframed in three widths on one center line: the text's 640 px column is the page's center line, and every picture is centered on it in one of three frames, each 120 px wider on both sides than the last. A portrait or square takes the text's 640; a landscape (and a clip) 880; a `flaneur-gallery` pair, one picture to a page, and a picture wider than 2:1 take the 1120 px spread (the rail and the column). The render hook `layouts/flaneur/_markup/render-image.html` and the gallery shortcode pick the frame from each file's proportions (`partials/flaneur/picture.html`) and write its size, so the page doesn't jump while pictures load. A gallery's pair shares one height and fills its row exactly, whatever the two proportions. No picture or pair is taller than 86% of the window; one the window narrows stays centered, and where the column leaves less than a frame's overhang (windows under 1200 px) the frame narrows equally on both sides. Pictures get 48 px above and below and rest at `--tile-dim` in dark mode. When the rail stacks, the wider frames take the column; on phones every picture is the text's width and a pair stacks. No captions: the letter carries them. End block `The Flâneur` (`All dispatches →`): one sentence, the form, the legend. Footer `ttvl.co · Archive`. The email (`email.html`, imported by Campaign Monitor) is its own design: a 600 px message on tables, the engraving centered at 96 px, the meta line, title, and dek in the site's voices, the letter at 17/27 in IBM Plex (from ttvl.co, where the mail app loads web fonts) on a 552 px column, every picture exactly that wide with its size in attributes and inline styles, a pair sharing it (stacked on phones), a clip as its GIF or linked poster, links underlined at 500, and a footer ending in `Read it on my website · Archive · Unsubscribe`. Its pictures come from `render-image.email.html` and the `flaneur-gallery` and `clip` shortcodes' `.email.html` versions; it carries no JavaScript, and the template removes any script that would slip in and warns.
- **Traces hub.** Head. Archive block with trace cards (`date · kind`).
- **Trace.** Head with the download chip in the strip (`SPZ scan · 16.7 MB ↓`; sizes are read from the file and use binary megabytes). The chip is the one place the file is offered. The viewer spans the full page width, reaching back across the empty rail; a bar, where the viewer has controls, starts in the rail column, and the legend starts at the column's edge with the text. The body block holds the viewer and the prose; Photographs as a prose `h2` over the gallery. Mentioned In.
- **Loose Leaves.** Head. One year block per year, the year alone in its rail; a six-column grid of tiles at the notebook's page proportion (Bible size, 95 × 171 mm, which the scans share) on `--edge` frames with the 2 px ink shadow of every key, the date in Mono under each (leaves that share a day are tagged `2024-12-17/1`, `/2`, … in the order shown); three columns on phones. Under the hand the frame turns ink; pressing drops the leaf into its shadow. In dark mode the paper rests at `--tile-dim` and lights fully under the hand. Tiles are served at 300 × 540 as WebP; each links to its original scan, which the lightbox opens. The lightbox shows the whole leaf, contained.
- **About.** Head (`Updated 2026-09-16`) over the opening sentence as the title; the contents in the body block's rail under `On this page`, the introduction itself as the first entry (`About`) and then one per section, like any long article. The portrait stands beside the introduction at the right of the column, 216 px wide past the measure; when the rail stacks it floats right and the text wraps around it. Then one block per section through the `section` shortcode: Newsletter (`All dispatches →`), Books (`Not awards. Things that exist.`), Exhibitions, Curation, Programs and training, Speaking, Video, Print, and Tools I made, each a block of its own with the venue as each record row's tail, then Philosophy, Extended About, Tools I use (`Updated 2026-09 · Nothing here is sponsored`), How I use AI, Get in Touch. The principles are `h3.principle` with Mono numerals in the rail.
- **Colophon.** Head (`v8.0.351`). Body.
- **Figures.** Head. The body block, one section per job (diagrams, one series, two series, part to whole, difference, relationship, calendar, small multiples, instruments, pictures), every figure drawn with the shared parts of `docs/figures.md`. Linked from the Colophon.
- **Index.** Head (`78 entries`). Start Here: a grid of door switches, three across, one per page named in the Index's `hub_sections` front matter (hubs the masthead does not reach, and the Ambient Computing stream), with its title and `filter_dek` or description. A–Z: letter groups in three columns (one on phones), each an `h3` without a count; a 14 px mail icon (a stroke icon, since Plex has no envelope) after a title that also went out as a dispatch, and the legend under the letters. Log: the archive grid.
- **Search.** The overlay above.
- **404.** `layouts/404.html`: head (`404 · Not found` / the path), one sentence pointing to search, the index, and home.
- **`/links/` and `/found/`.** Avatar, logo, the description, then pills on 2 px ink shadows 12 px apart with the kind in the label voice at the right, the form and legend under them. No masthead.
- **Membership (`/membership/`) keeps its own styles, and the Flâneur email has its own design (Dispatch, above).** The Jinny website page is an ordinary project page; a gallery holding one image renders as a 760 px figure in the image's own proportions.

## Media Chrome

The viewers (`model-viewer`, `model-viewer-comparison`, `gaussian-splat`, `spatial-long-exposure`) share one geometry:

- The viewers span the inner page (1120 px) on an article whose rail is empty beside the body; on a page with the table of contents in the rail they stay in the column. Galleries always stay in the column, starting where the text starts.
- A bar above the frame only where the viewer has controls: the kind at left in the label voice, the controls at right as quiet blocks; the comparison viewer's two dates and the map's `Places · Connections · Both` modes are one segmented control, the pressed key in ink, and the splat has its `Reset view` key. 12 px between the bar and the frame. A viewer with nothing to press (`model-viewer`) has no bar, and no bar names the file or its size.
- The frame: 16:10, the column's width, a 1 px `--edge` frame with radius 2, the media well dark (`#111`, a deliberate exception). The fullscreen key at the bottom right: 32 px (44 px for touch), 1 px white at 60%, black at 50% behind, a stroke icon. A status badge at the bottom left (`Loading scan…`, `Showing after Kyojima · 2026-08-03`) in 14 px white on black at 55%, which keeps white text at 4.5:1 over a light poster; the map's OpenStreetMap credit is the same badge at the top right.
- A legend under the frame teaches the gestures. It names the download, with its size in Mono and `↓`, only when the page's head does not already offer the same file as a chip (`resources:`); the comparison viewer drops it when the head offers both scans. Where the viewer reaches back across the empty rail, the legend starts at the column's edge, where every other line of text on the page starts.
- Galleries (`photo-gallery`, the trace photographs): three columns of 4:3 tiles on `--edge` frames, 16 px gaps, two columns on phones. Each thumbnail is served at the size it is shown, 600 × 450 (1520 px wide in a single-picture gallery), as WebP; its link keeps the original, which the lightbox opens. The lightbox: black at 94%, the image contained, a counter `2 / 57 · 2025-04-19` in white at 72% at the bottom left with the numbers in Mono, `× ← →` keys as 44 px squares with a 1 px white frame at 50% and radius 2. Escape, the arrow keys, and the focus trap are unchanged.
- The pronunciation control: a 32 px block on a 1 px shadow with the stroke icon, whose touch target grows to 44 px around the same face so the line keeps its rhythm; it stays inline in the sentence, centred on the x-height of the word beside it. Its styles and the clip's live in `components/_model-viewer.scss` with the rest of the media chrome.
- Two tall photographs can stand side by side as one `figure.pair` at bleed width, 12 px apart, one caption under both (About's flags).
- A YouTube video sits behind a key (the `youtube` shortcode). A 16:9 frame at bleed width with the figure rhythm, on the 1 px `--edge` frame with radius 2 and the dark media well, holds the poster, a Play key in the centre, and a `YouTube` badge at the bottom left in the status badge's voice. The key follows the controls over media: 1 px white at 60%, black at 50% behind, a stroke triangle and the word Play at 16/24, 500, 44 px high, the signal focus ring. It is a link to the video, so it works without JavaScript; pressed, `assets/js/video.js` puts the youtube-nocookie player in the frame and moves focus to it. Under the frame the legend, in the label voice: `<title>, <channel> · loads from YouTube on Play`, the title linked to the video. The poster (`/visuals/youtube/<id>.webp`), the title, and the channel are fetched at build time inside `try` and served from the site, so no third-party request leaves with the page and a failed fetch never fails the build; then the well stands alone and the legend reads `Video on YouTube · loads on Play`. Feeds get the poster linked to the video with the title under it.
- The reply-following instrument (the `reply-following` shortcode) is an instrument in the figures guide's sense: Play and the Time scrubber above, the readout and caption under the well. Its four phones are pictures of Hank's interface, so they keep Hank's colors, glass, and the system font, light and dark, as a screenshot keeps a program's; their names, notes, and status lines are Panel. Feeds and readers without its script get the PNG still beside it.
- The square-crops diagram (the `square-crops` shortcode): its screen ratios are one segmented control of radio keys, the checked key in ink; its 320 px square sits on the figure tile (`--surface`, 1 px `--edge`, radius 2) with the grid in `--edge`, the source dashed in faint ink, the chosen crop filled with `--highlight` under an ink stroke, and the point of interest in ink; the chosen ratio reads under it in the label voice. Feeds, print, and browsers without `:has()` get the PNG instead.

## Dark Mode and High Contrast

Dark follows `prefers-color-scheme`; there is no toggle. The signature inverts through a CSS filter; its files (`static/ui/ttvl_signature*.png`) are black strokes on transparency with no outline, so it turns light on the dark ground with no halo around it. The older `ttvl_logo*.png` files, with a white outline baked in, stay for Membership only. Picture tiles rest one step down at `--tile-dim` (Cards). Shadows under buttons use the same tokens, so they read as light blocks on the dark ground. High contrast folds the tiers as the Color section says.

## Implementation Map

| What | Where |
|---|---|
| Fonts | `static/fonts/plex/*.woff2`, `assets/scss/_fonts.scss`, preloads in `partials/head.html` |
| Color tokens | `assets/scss/_tokens.scss` |
| Sizes, weights, scale, rhythm, widths, mixins | `assets/scss/_variables.scss` |
| Document shell, prose, figures, quotations, numerals | `assets/scss/_base.scss` |
| Masthead, nav, footer | `partials/header.html`, `nav.html`, `footer.html`, `assets/scss/_layout.scss` |
| Page head and rail lines | `partials/page-head.html`, `page-meta.html`, `components/_page-head.scss` |
| Blocks | `components/_block.scss`; the `section` shortcode; `page-list` and `project-grid` |
| Rows | `partials/row.html`, `components/_row.scss` |
| Cards | `partials/card.html`, `partials/sized-image.html`, `components/_card.scss` |
| Projects facets and sheet | `partials/project-facets.html`, `partials/project-offers.html`, `projects/list.html`, `assets/js/project-facets.js`, `sections/_projects.scss` |
| Blueprints | `tools/blueprint.py`, `tools/blueprint-lines.py` (Blender); `docs/concepts.md` |
| Strip, chips, manifest | `partials/resource-strip.html`, `shortcodes/resources.html`, `components/_resources.scss` |
| Buttons, forms, legends | `partials/subscribe-form.html`, `components/_control.scss` |
| End matter | `partials/mentioned-in.html`, `research/single.html` |
| Search | `assets/js/search.js`, `components/_search.scss` |
| Viewers, galleries, lightbox, clip, video | the shortcodes (`shortcodes/youtube.html` among them) and `components/_model-viewer.scss`, `_gaussian-splat.scss`, `_spatial-long-exposure.scss`, `_photo-gallery.scss`, `_lightbox.scss`, `_video.scss`; `assets/js/video.js` |
| Drawings, charts, instruments | `docs/figures.md`; the `drawing`, `bars`, `units`, `spark`, and `site-chart` shortcodes and `{.bars}` tables, `components/_drawing.scss` and `_table.scss`, the toggle and scrubber in `components/_control.scss`, `assets/js/scrub.js`; `tools/figurelib.py`, `figure-specimens.py`, `chart.py`, `map.py`, `drawing-png.py` |
| Annotated pictures, comparisons | the `annotate` and `compare` shortcodes, `components/_pictures.scss`, `assets/js/compare.js` |
| Social cards | `tools/social-cards.py` (Plex from the system font files) |

Mixins: `type-title`, `type-body`, `type-heading`, `type-dek`, `type-control`, `type-small`, `type-meta` (small plus tabular Mono numbers are opted in per element through `time` and `.n`, not the mixin). Placement rule: a style used by two or more sections goes in `components/`, by one in `sections/`.

## Checklists

**A new page type.** Use `page-head.html`; add its rail lines to the table above and its case to `page-meta.html`. Wrap its body in a block. End it with `mentioned-in.html` if it is an article.

**A new list.** Use `row.html`. Decide what the meta column orders by and what the one tail says. If it groups, each group is a block of its own with its name in the rail; nothing groups rows inside a block, and no group carries a count.

**A new control.** It is a block on a shadow; pick the row of the table above. Check it pressed, focused, in dark, and at 375 px.

**A new hub.** Title, the count and `Updated` in the rail, the intro as the dek, then blocks from `page-list` or `project-grid`. Give it a `filter_label` and `filter_dek` if its pages carry `project.category` (the Projects hub's Hub facet names it by its label), and run `make cards`.

**A new figure.** Follow `docs/figures.md`: pick the kind from its table, draw in the palette, place it with `drawing`, `bars`, or `units`, and check it against its checklist and the Figures page (`/figures/`).

## Changelog

- **2026-12-11, v8.1, research archive.** A research stream can be archived: its door leaves the hub for a row in a new Archive block under Latest, its entries leave Latest and the home page, and its rail says when it was archived. Its pages, entries, and feed stay where they were.
- **2026-12-10, v8.1, facets and concepts.** The Projects hub lists concepts beside projects and filters with three facets in a sticky rail (Show, Hub, You can take), drawn like the contents rail, each choice counted against the other two; on phones a Filter key opens them in a sheet, and chips under the dek remove a choice. The hub switches are gone from Projects; the years are headings in the column. A concept's card shows its blueprint, framed and shadowed in `--blueprint` at rest and ink under the hand.
- **2026-12-01, v8.0, dispatch pictures.** A dispatch's photographs stand in three widths centered on the text: 640 for a portrait or square, 880 for a landscape or a clip, the 1120 spread for a pair or a picture wider than 2:1, each sized before it loads and never taller than the window. The email is rebuilt for Campaign Monitor on tables: IBM Plex, the text's 552 px for every picture, pairs side by side, no JavaScript.
- **2026-11-10, v8.0, review pass.** Every hub's rail reads in two lines: the count (with a stream's status or the journal's feed), then `Updated` and the date; a stream no longer names Research. A block's lead leaves the rail and takes the heading's line in the column, and row deks hold the measure. A figure's picture stays within the window, 760 px or 86% of its height at most. In dark mode the signature loses the halo its old outline made, and picture tiles, research plates, and leaves rest at 86% until the hand lights them. On phones cards lie down, the tile beside the words, and the Projects hub is less than half as tall. The Log hub opens with the Archive and prints the six latest months; months drop the hub's line as their dek; the grid's months are 44 px targets for touch. A viewer's bar appears only with controls, its legend teaches the gestures and leaves the file to the head's chip, and it starts at the column's edge. Stacked row keys read left; the footer's links are 44 px targets for touch; the walks' map credit is set at 14 px; root pages in Mentioned In are `Page` without a date. A YouTube video waits behind a Play key on its own poster, served from the site, and loads the youtube-nocookie player only when pressed. Card tiles, gallery thumbnails, and leaves are served as WebP at the size they are shown, linked to their originals.
- **2026-10-20, v8.0, more figures.** The figures standard grows to every form sketched on the Figures page: eras, shapes for an argument, states, sequences, sizes to scale, keyboards, maps (`tools/map.py`), distributions, bars in tables, sparklines, the zone scale and characteristic curve, steps, annotated pictures, comparisons, figures the build draws, charts from a CSV (`tools/chart.py`), and drawings in the Flâneur email as 600 px PNGs. A drawing never grows past its design width. The Solaris highway article gets a map of its six places and a comparison for each film still.
- **2026-10-20, v8.0, figures.** Drawings, charts, and instruments get their own standard, `docs/figures.md`: a drawing palette of eleven literal values mapped to the tokens (three new tones of ink among them), so an SVG follows the theme when the `drawing` shortcode inlines it; two weights of line; the chrome's type at a 14 px floor; bar lists (single or paired) and unit charts in HTML; specs for every chart form by its job (two series, before and after, stacked, diverging, scatter, calendar, small multiples) and for system, pipeline, tree, and span diagrams; instruments with a segmented control, a toggle with a lamp, or a scrubber above a well and a readout under it. Illustrations made for one page stay images. The Figures page, linked from the Colophon, shows each.
- **2026-10-20, v8.0, stream doors.** The Research hub's streams are door tiles like the Index's, each with its count, status, description, and a pulse of one mark per day for 13 weeks. Under them, Latest shows the six newest entries as cards, each figure contained on a white plate. The Streams ledger and the per-stream lists are gone; the all-streams feed moves to the head rail.
- **2026-10-14, v8.0, the contact sheet as film.** The Flâneur's Contact Sheet is a strip of 35mm film: true proportions, a grey keyed to the theme, real edge data (title, frame number, date) in one faint condensed print, faded edges while it scrolls, and a cut leader after the oldest frame.
- **2026-10-14, v8.0, quiet headings.** Every heading below the title is body size: sections in SemiBold with their numeral in the rail, now counted from 02 since the opening is 01; subheadings in italic. The title drops to 28/36 Regular. The space above headings scales down with them (40 and 24).
- **2026-10-14, v8.0, doors hang their arrows.** A rail's `All notes →` keeps its words flush with the heading and hangs the arrow in the gap; the arrow lights in the signal color under the hand.
- **2026-10-13, v8.0, galleries in the column.** Photo galleries start where the text starts and fill the column; viewers still span the page. Contact sheet frames press like card tiles. The map's tiles fade as one layer on a pale ground.
- **2026-10-13, v8.0, masthead and footer on the grid.** The signature and the nav stand on the column's edge above the title; search is a lone loupe flush right in the rail, opening the overlay on click. The footer mirrors it: a rule above, the version flush right in the rail, the copyright and links in the column.
- **2026-10-13, v8.0, flush right.** Everything in the first column sits flush right against the gap on wide screens: head rail, block headings and meta, numerals, list keys, and the contents with its numerals and lamp at the gap.
- **2026-10-13, v8.0, light lists.** Rows lose their hairlines and sit 4 px apart (16 with deks) with 16/24 titles and the tail inline after the title, as in Air; on wide screens the key sits flush right in the rail, next to its title.
- **2026-10-10, v8.0, leaves as keys.** Loose Leaves tiles take the notebook's page proportion and the key's shadow; the lightbox fits a tall scan whole.
- **2026-10-10, v8.0, file plates.** The `resources` manifest renders as plates, the switch tile with the type in Mono and Download ↓; file links in paragraphs are inline keys.
- **2026-10-10, v8.0, doors on the Index.** Start Here is a grid of door switches, the switch a shared component; the dispatch marker is a stroke icon instead of a glyph Plex lacks.
- **2026-10-10, v8.0, review pass.** The switch lamp sits after the name; empty meta columns drop when the rail stacks; the newsletter's years are tight blocks with their qualifier in front matter; the pagers use `row.html` with a `rel`; end-matter headings in Title Case; the switch door uses `→`.
- **2026-10-10, v8.0, the card as a key.** A project or trace card stays quiet at rest; under the hand its tile becomes a key (ink frame, shadow, color, the title underlined) and pressing drops it.
- **2026-10-10, v8.0, switches and the phone menu.** The Projects hub filters with one switch per hub, each a face that filters and a door that opens the hub; the Hubs end block is gone. On phones the nav is one line that scrolls with a fade. Hairlines fainter; the newsletter's 2021 qualifier beside its year; phone rows give long keys room; Log months get a pager; the pulse on its own line on phones.
- **2026-10-10, v8.0, flat sections.** Nothing nests inside a block: About's record kinds, the streams on the Research hub, and the newsletter's years are blocks of their own, and the group-head grammar is retired.
- **2026-10-07, v8.0, responsive refinement.** Rails stack at 1024 px; cards keep a 240 px minimum; mobile navigation wraps. Controls share 16/24 labels and 44 px touch targets. Search has a visible Close action, full-width mobile results, and short excerpts. Prose section headings use 22/30. Project Humane has the same name in filters, cards, and page metadata; Note titles use sentence case, preserving proper names. Grayscale tiles and hard shadows remain.

- **2026-10-07, v8.0, second pass.** One column of labels: lists use the rail as their meta column and group heads align with the content column (ledger blocks); viewers and galleries span the page; the table of contents in the body rail; the logo at 44 px (64 since 2026-10-10); the search key faded; the Projects filter is chips only, like Notes, and the page ends with Hubs; counts only in the head rail, which follows the filter.
- **2026-10-07, v8.0.** Panel replaces Air: IBM Plex Sans and Mono self-hosted; body 18/28 in full ink and titles 34/40; a 192 px rail beside every head and block; words in Sans and numbers in Mono; hairlines only between rows; one row grammar for everything listed; buttons as blocks on hard shadows with the project doors joined into one row; a two-line masthead; research entries with their metadata in the rail; the social cards reset in Plex.
- **2026-10-06, v7.11.** Air: contrast floor, three sizes, one page head, one row, inline group counts. Superseded.
