# GWT 2e player aid — build notes
Scope: 3 players, base game, no Simmental/solo/expansions. Rulebook wins; appendix for tile text.
Sources: src_pdfs/rulebook.pdf (1j1ju mirror), src_pdfs/app/appendix.pdf (user-supplied EN-GWT2-Appendix_low-res).
Icons: raster crops of rendered rulebook pages (crops.json -> crop.py, 400 dpi); aux/objective icons from appendix p4.
Tiles: appendix frames (tiles.json), cropped 300 dpi. Mapping: neutral A–G = p1_00..06; side a 1a–12a = p2_00..11; side b = p3_00..11.
Fonts: Rye (headings), Roboto Condensed (body) via @fontsource; game display fonts are unusable subsets.
Rebuild: python3 build.py && python3 render.py  (content in content.json and side1.html).
Verified by an independent review against rulebook + appendix tile art (all 31 tiles OK).
