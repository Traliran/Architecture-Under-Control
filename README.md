# Architecture Under Control

A study guide: "KISS Management of an AI Development Team".

## Repository layout

- `Ru/` — the Russian edition of the book (source Markdown, assembled book, PDF, cover, and build script).
- `En/` — the English edition, with the same layout as `Ru/`.
- `UA/` — the Ukrainian edition, with the same layout as `Ru/`.
- `README.md` — this overview.

Each edition directory has its own `README.md` with local build instructions.

## Editions

| Language | Directory | Assembled Markdown | PDF |
| --- | --- | --- | --- |
| Russian | `Ru/` | `Архитектура-под-контролем.md` | `Архитектура-под-контролем.pdf` |
| English | `En/` | `Architecture-Under-Control.md` | `Architecture-Under-Control.pdf` |
| Ukrainian | `UA/` | `Архітектура-під-контролем.md` | `Архітектура-під-контролем.pdf` |

Every edition contains:

- the assembled Markdown file — the full text of the book (18 chapters, 6 parts, appendices A–G);
- the PDF — a large-format edition for a 6-inch screen: page size 4.1 × 5.6 inches, body text 10.4 pt, monospaced code 7.6 pt, table of contents with page numbers, and PDF bookmarks;
- `src/` — the source Markdown parts from which the book is assembled;
- `cover.svg` — the cover source (600 × 820, dark-blue palette with green accents);
- `cover.png` — the cover rendered at 300 dpi and embedded in the PDF;
- `build_pdf.py` — the PDF generator (ReportLab, Liberation Serif and Fira Code Mono fonts).

## Build

Run from the directory of the edition you want to build, because the build script uses relative paths:

```bash
cd Ru
cat src/*.md > "Архитектура-под-контролем.md"
python3 build_pdf.py
```

```bash
cd En
cat src/*.md > "Architecture-Under-Control.md"
python3 build_pdf.py
```

```bash
cd UA
cat src/*.md > "Архітектура-під-контролем.md"
python3 build_pdf.py
```

Requires Python 3 and the `reportlab` package. `cairosvg` is needed only when the cover must be regenerated from the SVG. Fonts are taken from the system directories
`/usr/share/fonts/liberation-serif-fonts/` and `/usr/share/fonts/firacode-nerd-font/`.
The `cover.png` cover is rebuilt from `cover.svg` automatically if the SVG is newer than the PNG.

## Structure

The structure is the same in all three editions.

Part 0. Orientation — chapter 1.

Part I. The Architectural Foundation — chapters 2–5.

Part II. Designing for Agent Management — chapters 6–9.

Part III. The AI Agent Team — chapters 10–12.

Part IV. Management — chapters 13–15.

Part V. Practice and Capstone — chapters 16–18.

Appendices: glossary, 10 templates, "good / bad" examples,
self-check answers, an 8-week roadmap, FAQ, readiness checklist.

## License

© 2026 Traliran.

This work is licensed under the Creative Commons
Attribution-NonCommercial-ShareAlike 4.0 International License
(CC BY-NC-SA 4.0). The Russian, English, and Ukrainian editions are the
same work; translations are distributed under the same license.

You are free to:

- **Share** — copy and redistribute the material in any medium or format;
- **Adapt** — remix, transform, and build upon the material.

Under the following terms:

- **Attribution** — you must give appropriate credit, provide a link to the
  license, and indicate if changes were made.
- **NonCommercial** — you may not use the material for commercial purposes
  (including selling copies and translations).
- **ShareAlike** — if you remix, transform, or build upon the material, you
  must distribute your contributions under the same license as the original
  (CC BY-NC-SA 4.0).

The book may be used freely in schools, study groups, and educational
programs without additional permission from the author, provided that
attribution is preserved and distribution remains non-commercial.

Full license text: https://creativecommons.org/licenses/by-nc-sa/4.0/deed.en
