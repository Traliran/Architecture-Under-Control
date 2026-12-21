# Architecture Under Control

A study guide: "KISS Management of an AI Development Team", English edition.

## Directory contents

- `Architecture-Under-Control.md` — the full text of the book in Markdown (18 chapters, 6 parts, appendices A–G).
- `Architecture-Under-Control.pdf` — a large-format PDF edition for a 6-inch screen: page size 4.1 × 5.6 inches, body text 10.4 pt, monospaced code 7.6 pt, table of contents with page numbers, and PDF bookmarks.
- `src/` — the source Markdown parts from which the book is assembled.
- `cover.svg` — the cover source (600 × 820, dark-blue palette with green accents).
- `cover.png` — the cover rendered at 300 dpi and embedded in the PDF.
- `build_pdf.py` — the PDF generator (ReportLab, Liberation Serif and Fira Code Mono fonts).

## Build

Run from the `En/` directory, because the build script uses relative paths:

```bash
cd En
cat src/*.md > "Architecture-Under-Control.md"
python3 build_pdf.py
```

Requires Python 3 and the `reportlab` package. `cairosvg` is needed only when the cover must be regenerated from the SVG. Fonts are taken from the system directories
`/usr/share/fonts/liberation-serif-fonts/` and `/usr/share/fonts/firacode-nerd-font/`.
The `cover.png` cover is rebuilt from `cover.svg` automatically if the SVG is newer than the PNG.

## Other languages

- Русский — `../Ru/README.md`
- Українська — `../UA/README.md`
- Repository overview — `../README.md`

## License

© 2026 Traliran. CC BY-NC-SA 4.0 — https://creativecommons.org/licenses/by-nc-sa/4.0/deed.en
