# Great Western Trail 2nd Edition: teaching script and player aid (3 players)

## Contents
- output/ – final 6-page player aid PDF (print double-sided, flip on long edge)
- source-pdfs/ – official rulebook and appendix, plus the community 5-page guide used for cross-checking
- build/ – build scripts and content (build.py writes aid.html; render.py prints it to PDF with headless Chromium)
  - build/pages/ – the hand-written HTML for each page (page1, page2a, page2b, page4); the building pages are generated from content.json
  - crops.json + crop.py – where each icon was cropped from the rulebook
- assets/ – cropped icons, building tiles, cattle/station master/objective images, and fonts (Rye, Roboto Condensed; open licences)
- notes/ – build notes and plain-text extracts of the rulebook and appendix

## Teaching script
The teaching script is a Claude Doc:
https://claude.ai/artifact/D3GcCX8bTXVnCSzu6z3W7N
Use the doc's Export menu to save it as Word, PDF or Markdown.

## Rebuilding the aid
Requires Python 3 with pymupdf, pillow and playwright (plus `playwright install chromium`).
The scripts use absolute paths under /home/claude/work; change the `W = ...` line in build.py,
the paths in render.py and crop.py, and point the font paths at assets/fonts/, then run:
    python3 build.py && python3 render.py
