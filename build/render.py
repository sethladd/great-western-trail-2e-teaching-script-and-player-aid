from playwright.sync_api import sync_playwright
import pymupdf
with sync_playwright() as p:
    b=p.chromium.launch(); pg=b.new_page()
    pg.goto('file:///home/claude/work/aid.html'); pg.wait_for_timeout(500)
    pg.pdf(path='/home/claude/work/GWT2e_player_aid.pdf',format='Letter',print_background=True,margin={'top':'0','bottom':'0','left':'0','right':'0'})
    b.close()
d=pymupdf.open('/home/claude/work/GWT2e_player_aid.pdf'); print('pages',len(d))
for i,pg in enumerate(d): pg.get_pixmap(dpi=100).save(f'/home/claude/work/out{i+1}.png')
