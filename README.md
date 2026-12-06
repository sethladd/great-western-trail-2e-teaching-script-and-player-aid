# Great Western Trail 2nd Edition: teaching script and player aid (3 players)

A 25–30 minute teaching script and printable 6-page player aid for *Great Western Trail: Second Edition* (3 players, base game, no Simmental variant).

## Contents
- [output/](output/) – ready-to-use deliverables:
  - [Teaching Script - Great Western Trail 2e (3 players).md](output/Teaching%20Script%20-%20Great%20Western%20Trail%202e%20%283%20players%29.md) – 25–30 minute 3-player teaching script and mid-game rulings reference
  - [Great Western Trail 2e - Player Aid (3p, 6 pages).pdf](output/Great%20Western%20Trail%202e%20-%20Player%20Aid%20%283p,%206%20pages%29.pdf) – 6-page player aid PDF (print double-sided, flip on long edge)
- [source-pdfs/](source-pdfs/) – official rulebook and appendix, plus the community 5-page guide used for cross-checking
- [build/](build/) – build scripts and content (`build.py` writes `aid.html`; `render.py` prints it to PDF with headless Chromium)
  - [build/pages/](build/pages/) – hand-written HTML for each page (`page1`, `page2a`, `page2b`, `page4`); the building pages are generated from `content.json`
  - `crops.json` + `crop.py` – where each icon was cropped from the rulebook
- [assets/](assets/) – cropped icons, building tiles, cattle/station master/objective images, and fonts (Rye, Roboto Condensed; SIL OFL-1.1)
- [notes/](notes/) – build notes and plain-text extracts of the rulebook and appendix
- [.agents/skills/board-game-teaching-script/](.agents/skills/board-game-teaching-script/SKILL.md) & [AGENTS.md](AGENTS.md) – agent skill and repository rule ensuring all enhancements to the teaching script follow the `board-game-teaching-script` workflow
- [LICENSE](LICENSE) – licensing and publisher attribution

## Rebuilding the aid
Requires Python 3 with `pymupdf`, `pillow`, and `playwright` (plus `playwright install chromium`), then run from the repository root:

```sh
python3 build/build.py && python3 build/render.py
```

## License
Original material in this repository is licensed under [CC BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/). All *Great Western Trail: Second Edition* rules, icons, artwork, and official PDFs belong to Plan B Games Europe GmbH / eggertspiele. See [LICENSE](LICENSE) for full details and attribution.
