import pymupdf, sys, json
d=pymupdf.open('/home/claude/src_pdfs/rulebook.pdf')
C=json.load(open(sys.argv[1]))
for name,(pn,r) in C.items():
    d[pn-1].get_pixmap(clip=pymupdf.Rect(*r),dpi=400).save(f'icons/{name}.png')
