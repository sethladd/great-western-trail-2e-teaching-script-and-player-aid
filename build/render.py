from pathlib import Path
from playwright.sync_api import sync_playwright
import pymupdf

ROOT = Path(__file__).resolve().parent.parent
BUILD = ROOT / 'build'
AID_HTML = BUILD / 'aid.html'
OUT_PDF = ROOT / 'output' / 'Great Western Trail 2e - Player Aid (3p, 6 pages).pdf'

OUT_PDF.parent.mkdir(parents=True, exist_ok=True)

with sync_playwright() as p:
    b = p.chromium.launch()
    pg = b.new_page()
    pg.goto(AID_HTML.as_uri())
    pg.wait_for_timeout(500)
    pg.pdf(path=str(OUT_PDF), format='Letter', print_background=True, margin={'top': '0', 'bottom': '0', 'left': '0', 'right': '0'})
    b.close()

d = pymupdf.open(OUT_PDF)
print('pages', len(d))
for i, pg in enumerate(d):
    pg.get_pixmap(dpi=100).save(str(BUILD / f'out{i+1}.png'))
