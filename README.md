# Alterity Mono

A monospaced stencil display font built from chamfered brackets and split strokes. Made for titles, headings, labels, and HUD/terminal UI, not body text.

Originally built for Personal Use. Open `docs/index.html` or go to the [site](https://4quarion.github.io/Alterity-Mono/) to try it out!

![Alterity Mono v1.0 specimen](specimens/AlterityMono-v1.0.png)

## What's in v1.0

- **Single Regular weight** (unhinted)
- **95/95 printable ASCII** (`U+0020–U+007E`) — `A–Z`, `0–9`, and 32 punctuation/symbol glyphs (`a–z` map to the uppercase outlines)
- **70 glyphs total**, including `space` and `.notdef`
- **Metrics:** 1000 UPM · 800-unit fixed advance · 720-unit cap height
- **Formats:** TTF, WOFF, WOFF2 (`fonts/`)
- Bold and weight is in the works (I do not guarantee every weight will be accounted for)
- Extended Latin is planned for a future release.

## Building from source

Outlines live in `sources/glyph-outlines.json`. The build script compiles the font and checks every contour against the source JSON; `specimen.py` renders the PNG specimen (uses Noto Sans / Noto Sans Mono if installed, otherwise falls back to your system sans/monospace font).

```bash
# macOS / Linux (bash, zsh)
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
.venv/bin/python scripts/build.py
.venv/bin/python scripts/specimen.py
```

```powershell
# Windows (PowerShell)
python -m venv .venv
.venv\Scripts\python -m pip install -r requirements.txt
.venv\Scripts\python scripts\build.py
.venv\Scripts\python scripts\specimen.py
```

## License

Copyright (c) 2026, /]quarion, with Reserved Font Name "Alterity Mono".

Released under the [SIL Open Font License 1.1](OFL.txt).

History and release notes: [FONTLOG.txt](FONTLOG.txt) · [CHANGELOG.md](CHANGELOG.md)
