# GWT 2e player aid — build notes
Scope: 3 players, base game, no Simmental/solo/expansions. Rulebook wins; appendix for tile text.
Sources: src_pdfs/rulebook.pdf (1j1ju mirror), src_pdfs/app/appendix.pdf (user-supplied EN-GWT2-Appendix_low-res).
Icons: raster crops of rendered rulebook pages (crops.json -> crop.py, 400 dpi); aux/objective icons from appendix p4.
Tiles: appendix frames (tiles.json), cropped 300 dpi. Mapping: neutral A–G = p1_00..06; side a 1a–12a = p2_00..11; side b = p3_00..11.
Fonts: Rye (headings), Roboto Condensed (body) via @fontsource; game display fonts are unusable subsets.
Rebuild: python3 build.py && python3 render.py  (content in content.json and side1.html).
Verified by an independent review against rulebook + appendix tile art (all 31 tiles OK).

# GWT 2e + Rails to the North player aid — build notes
Scope: 3 players, base game + Rails to the North (2nd Edition), no Simmental/Brahman/solo. Rulebooks win; appendices for tile text.
Sources: `source-pdfs/GWT2e-rulebook.pdf`, `source-pdfs/GWT2e-appendix.pdf`, `source-pdfs/GWT_RttN_2e.pdf`.
Assets: RttN crops (400 dpi) from `source-pdfs/GWT_RttN_2e.pdf` defined in `build/crops_rttn.json` -> `build/crop_rttn.py` -> `assets/rttn/` (6th aux action, building 13a/13b, 5 medium town tiles, 2 new station master tiles + top halves, branchlet/bell/space icons, 4 town thumbnails, auxiliary add-on, accessibility & Buffalo diagrams, new city strip, Omaha/Milwaukee/Oregon City).
Layout: 8 pages (4 double-sided sheets): Sheet 1 (Your turn w/ 6 aux actions · Icons part 1), Sheet 2 (Icons part 2 · Cattle, KC & scoring w/ all 11 SMs & bell objective), Sheet 3 (dedicated RttN spread: Branchlets & towns · Deliveries, new city strip & new tiles), Sheet 4 (Every building: Neutral A–G + Private 1–6 · Private 7–13 incl. 13a/13b + rules).
Rebuild: `python3 build/build_rttn.py && python3 build/render_rttn.py`.
