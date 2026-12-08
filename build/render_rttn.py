from pathlib import Path
from playwright.sync_api import sync_playwright
import pymupdf

ROOT = Path(__file__).resolve().parent.parent
BUILD = ROOT / 'build'
AID_HTML = BUILD / 'aid_rttn.html'
OUT_PDF = ROOT / 'output' / 'Great Western Trail 2e + Rails to the North - Player Aid (3p, 8 pages).pdf'

OUT_PDF.parent.mkdir(parents=True, exist_ok=True)

def launch_chromium(p):
    try:
        return p.chromium.launch()
    except Exception:
        for base in (Path.home() / 'Library/Caches/ms-playwright', Path.home() / '.cache/ms-playwright'):
            if base.exists():
                for exe in sorted(base.glob('chromium_headless_shell-*/chrome-headless-shell-*/chrome-headless-shell'), reverse=True):
                    return p.chromium.launch(executable_path=str(exe))
        raise

with sync_playwright() as p:
    b = launch_chromium(p)
    pg = b.new_page()
    pg.goto(AID_HTML.as_uri())
    pg.wait_for_timeout(500)
    pg.pdf(path=str(OUT_PDF), format='Letter', print_background=True, margin={'top': '0', 'bottom': '0', 'left': '0', 'right': '0'})
    b.close()

d = pymupdf.open(OUT_PDF)
print('pages', len(d))
for i, pg in enumerate(d):
    pg.get_pixmap(dpi=130).save(str(BUILD / f'out{i+1}.png'))
