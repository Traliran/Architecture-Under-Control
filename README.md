# Architecture Under Control

**KISS Management of an AI Development Team** — a study guide on how to design software, write technical specifications, and manage AI agents to get a predictable result.

Most guides on working with AI agents show prompts and hope for the best. **Architecture Under Control** is a book built from plain Markdown and a small Python script that teaches a boring, verifiable discipline: choose a simple architecture, fix the contracts, split the work into tasks, give the executor a detailed technical specification, limit its permissions, and accept the result by explicit criteria. The book is published in three languages (Russian, English, Ukrainian), each with assembled Markdown and a large-format PDF for a 6-inch screen — no external runtime or platform dependencies.

**About the book**

The book is written for someone who already knows how to talk to an AI agent but is tired of the result being different every time. It is about becoming the project architect. KISS is applied twice: to the application architecture and to the management of executors. [TSkRun](https://github.com/traliran/tskrun) (Apache-2.0) is used as the execution contract — first context and questions, then a plan, then a minimal diff, then a short honest report.

The end-to-end project is the Ticket Service: a web interface, API, database, background job, admin panel, authorization, logging, tests, and runbook. By the end of the book, the reader is left not with a collection of impressions but with a set of artifacts: README, ARCHITECTURE, ADR, API contract, data model, agent permission matrix, technical specification template, tskrun reports, review checklist, runbook, metrics, and capstone defense.

## Why not a prompt collection or framework docs?

A prompt collection teaches phrasing, not contracts: the agent still decides the boundaries, and the result changes with every run. Framework documentation describes one tool's API rather than the architect's responsibilities. This book is a self-contained text in plain Markdown with a reproducible PDF build, and its artifacts are ordinary files you can keep in your own repository.

## Key Features

- **18 chapters across 6 parts** covering architecture, contract design, the AI agent team, management, and a capstone project.
- **Repeatable chapter structure**: problem, KISS rule, example, anti-example, template, exercise, self-check, FAQ.
- **Three routes** for reading: full (8 weeks), fast (one week), and reference (appendices).
- **Appendices A–G**: glossary, 10 templates, "good / bad" examples, self-check answers, an 8-week roadmap, FAQ, and a readiness checklist.
- **Three editions** (Russian, English, Ukrainian) shipped as assembled Markdown and a compact PDF with table of contents and bookmarks.

## Quick Start

```sh
cd En
cat src/*.md > "Architecture-Under-Control.md"
python3 build_pdf.py
```

The finished files are already in the repository:

- `En/Architecture-Under-Control.pdf`
- `Ru/Архитектура-под-контролем.pdf`
- `UA/Архітектура-під-контролем.pdf`

See [Requirements](#requirements) and [Build](#build) for details.

## Requirements

- Python 3
- `reportlab` Python package
- `cairosvg` — only when the cover must be regenerated from `cover.svg`
- Fonts in `/usr/share/fonts/liberation-serif-fonts/` and `/usr/share/fonts/firacode-nerd-font/`

Installation examples:

```sh
# Fedora
sudo dnf install python3 reportlab python3-cairosvg liberation-serif-fonts

# Debian / Ubuntu
sudo apt install python3 python3-reportlab python3-cairosvg fonts-liberation

# Arch Linux
sudo pacman -S python python-reportlab python-cairosvg ttf-liberation
```

## Build

Run from the directory of the edition you want to build, because the build script uses relative paths:

```sh
cd En
cat src/*.md > "Architecture-Under-Control.md"
python3 build_pdf.py
```

```sh
cd Ru
cat src/*.md > "Архитектура-под-контролем.md"
python3 build_pdf.py
```

```sh
cd UA
cat src/*.md > "Архітектура-під-контролем.md"
python3 build_pdf.py
```

`cover.png` is rebuilt from `cover.svg` automatically when the SVG is newer than the PNG.

## Editions

| Language | Directory | Assembled Markdown | PDF |
| --- | --- | --- | --- |
| Russian | `Ru/` | `Архитектура-под-контролем.md` | `Архитектура-под-контролем.pdf` |
| English | `En/` | `Architecture-Under-Control.md` | `Architecture-Under-Control.pdf` |
| Ukrainian | `UA/` | `Архітектура-під-контролем.md` | `Архітектура-під-контролем.pdf` |

Each edition directory has its own `README.md` with local build instructions.

Every edition contains:

- the assembled Markdown file — the full text of the book (18 chapters, 6 parts, appendices A–G);
- the PDF — a large-format edition for a 6-inch screen: page size 4.1 × 5.6 inches, body text 10.4 pt, monospaced code 7.6 pt, table of contents with page numbers, and PDF bookmarks;
- `src/` — the source Markdown parts from which the book is assembled;
- `cover.svg` — the cover source (600 × 820, dark-blue palette with green accents);
- `cover.png` — the cover rendered at 300 dpi and embedded in the PDF;
- `build_pdf.py` — the PDF generator (ReportLab, Liberation Serif and Fira Code Mono fonts).

## Structure

The structure is the same in all three editions.

- Part 0. Orientation — chapter 1.
- Part I. The Architectural Foundation — chapters 2–5.
- Part II. Designing for Agent Management — chapters 6–9.
- Part III. The AI Agent Team — chapters 10–12.
- Part IV. Management — chapters 13–15.
- Part V. Practice and Capstone — chapters 16–18.
- Appendices: glossary, 10 templates, "good / bad" examples, self-check answers, an 8-week roadmap, FAQ, readiness checklist.

## Project layout

- `README.md` — this overview.
- `En/` — English edition: source `src/*.md`, assembled `Architecture-Under-Control.md`, `Architecture-Under-Control.pdf`, `cover.svg`, `cover.png`, `build_pdf.py`, and `README.md`.
- `Ru/` — Russian edition: source `src/*.md`, assembled `Архитектура-под-контролем.md`, `Архитектура-под-контролем.pdf`, `cover.svg`, `cover.png`, `build_pdf.py`, and `README.md`.
- `UA/` — Ukrainian edition: source `src/*.md`, assembled `Архітектура-під-контролем.md`, `Архітектура-під-контролем.pdf`, `cover.svg`, `cover.png`, `build_pdf.py`, and `README.md`.
- `.github/` — repository metadata and donation information.

## Contributing

Contributions are welcome. This repository does not include harness-specific folders.

### AI-Assisted Contributions

AI assistance is accepted only when you use the `TSkRun` skill from [https://github.com/Traliran/tskrun](https://github.com/Traliran/tskrun). Changes made with AI without following `TSkRun` will not be accepted.

In the pull request description, the **very first line** (right after the title/heading) must state that the patch was made with AI, followed by the `TSkRun` task report(s) (each strictly under 1000 tokens). If there were multiple AI tasks or runs, include **all** of them.

### Human Contributions

If a human wrote the patch, state that on the **first line after the heading** in the pull request description, followed by a description from the human author. There are no strict formatting rules for human descriptions beyond that first line.

## License

© 2026 Traliran. Licensed under the Creative Commons Attribution-NonCommercial-ShareAlike 4.0 International License (CC BY-NC-SA 4.0).

The Russian, English, and Ukrainian editions are the same work; translations are distributed under the same license.

You are free to:

- **Share** — copy and redistribute the material in any medium or format;
- **Adapt** — remix, transform, and build upon the material.

Under the following terms:

- **Attribution** — you must give appropriate credit, provide a link to the license, and indicate if changes were made.
- **NonCommercial** — you may not use the material for commercial purposes (including selling copies and translations).
- **ShareAlike** — if you remix, transform, or build upon the material, you must distribute your contributions under the same license as the original (CC BY-NC-SA 4.0).

The book may be used freely in schools, study groups, and educational programs without additional permission from the author, provided that attribution is preserved and distribution remains non-commercial.

Full license text: https://creativecommons.org/licenses/by-nc-sa/4.0/deed.en
