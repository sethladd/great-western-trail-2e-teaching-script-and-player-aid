import json, sys
from pathlib import Path
import pymupdf

ROOT = Path(__file__).resolve().parent.parent
RULEBOOK = ROOT / 'source-pdfs' / 'GWT_RttN_2e.pdf'
CROPS_JSON = Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT / 'build' / 'crops_rttn.json'
OUT_DIR = ROOT / 'assets' / 'rttn'

OUT_DIR.mkdir(parents=True, exist_ok=True)
d = pymupdf.open(RULEBOOK)
C = json.load(open(CROPS_JSON))
for name, (pn, r) in C.items():
    d[pn - 1].get_pixmap(clip=pymupdf.Rect(*r), dpi=400).save(str(OUT_DIR / f'{name}.png'))
print(f'Cropped {len(C)} RttN assets into {OUT_DIR}')
