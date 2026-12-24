#!/usr/bin/env python3
"""Build the ten-page atlas, the plain-English companion, and their previews.

    python scripts/build-book.py            # both books and previews
    python scripts/build-book.py --atlas    # ten-page atlas only

Needs: pip install -r requirements.txt, then: playwright install chromium
"""
import argparse, shutil, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
BOOK = ROOT / '05-premium-book'
sys.path.insert(0, str(BOOK / 'source/components'))
from primitives import fontcss, W, H                      # noqa: E402
from curriculum import DATA                               # noqa: E402
import atlas_pages                                        # noqa: E402

ATLAS = 'XAUUSD_SMC_Visual_Knowledge_Atlas_Satender_Kumar'
PLAIN = 'XAUUSD_SMC_Plain_English_Edition_Satender_Kumar'
NAMES = ['01-cover', '02-master-roadmap', '03-market-foundations', '04-liquidity', '05-price-imbalances', '06-market-context',
         '07-execution', '08-trading-system', '09-practical-mastery', '10-golden-rules']
LAYOUT = f'''@page{{size:210mm 297mm;margin:0}}*{{box-sizing:border-box}}html,body{{margin:0;padding:0}}
.page{{position:relative;width:{W}px;height:{H}px;overflow:hidden;break-after:page;break-inside:avoid}}.page:last-child{{break-after:auto}}
svg{{display:block}}text{{font-variant-numeric:lining-nums;white-space:pre}}.lk{{position:absolute;display:block}}
@media print{{.page{{zoom:.99965}}}}
@media screen{{body{{background:#2a3342;padding:28px 0}}.page{{margin:0 auto 28px}}}}'''
OVERLAP = '''()=>{const out=[];document.querySelectorAll('.page').forEach((p,i)=>{const o=p.getBoundingClientRect();
const t=[...p.querySelectorAll('text')].filter(e=>!e.getAttribute('transform')&&e.textContent.trim()).map(e=>{const r=e.getBoundingClientRect(),z=e.getAttribute('font-size')*r.height/Math.max(e.getBBox().height,1);
const b=r.bottom-o.top-z*.32;return{s:e.textContent,x0:r.left-o.left,x1:r.right-o.left,y0:b-z*.7,y1:b}});
t.forEach((a,j)=>{if(a.x0<30||a.x1>764||a.y1>1115)out.push('page '+(i+1)+' edge: '+a.s);
for(const b of t.slice(j+1)){if(Math.min(a.x1,b.x1)-Math.max(a.x0,b.x0)>1.5&&Math.min(a.y1,b.y1)-Math.max(a.y0,b.y0)>1.5)out.push('page '+(i+1)+' overlap: '+a.s+' | '+b.s)}})});return out}'''


def html(title, css, pages):
    return (f'<!DOCTYPE html>\n<html lang="en"><head><meta charset="utf-8"><meta name="author" content="Satender Kumar">'
            f'<title>{title}</title>{css}</head><body>\n' + '\n'.join(pages) + '\n</body></html>\n')


def render(browser, source, target, title, outline):
    from pypdf import PdfReader, PdfWriter
    page = browser.new_page(viewport={'width': 850, 'height': 1200})
    page.goto(source.as_uri()); page.evaluate('document.fonts.ready')
    problems = page.evaluate(OVERLAP)
    tmp = target.with_suffix('.tmp.pdf')
    page.pdf(path=str(tmp), prefer_css_page_size=True, print_background=True); page.close()
    w = PdfWriter(clone_from=PdfReader(str(tmp)))
    for i, name in enumerate(outline): w.add_outline_item(name, i)
    w.add_metadata({'/Title': title, '/Author': 'Satender Kumar', '/Creator': '', '/Subject': 'The Visual Trading Knowledge Atlas'})
    w.write(str(target)); tmp.unlink()
    print(f'{target.relative_to(ROOT)}: {len(w.pages)} pages, {len(problems)} layout warnings')
    for p in problems: print('  ', p)
    return problems


def previews(pdf):
    import pypdfium2 as pdfium
    from PIL import Image, ImageDraw, ImageFilter
    out = BOOK / 'previews'; (out / 'pages').mkdir(parents=True, exist_ok=True)
    P = [pg.render(scale=2).to_pil().convert('RGB') for pg in pdfium.PdfDocument(str(pdf))]
    for n, im in zip(NAMES, P): im.save(out / 'pages' / f'{n}.png')
    P[0].save(out / 'cover-preview.png')
    w, h, g = 480, 679, 32
    sheet = Image.new('RGB', (5*w+6*g, 2*h+3*g), '#1B2536')
    for i, im in enumerate(P): sheet.paste(im.resize((w, h), Image.LANCZOS), (g+(i % 5)*(w+g), g+(i//5)*(h+g)))
    sheet.save(out / 'contact-sheet.png')
    w, h = 800, 1131; M = Image.new('RGB', (1960, h+240), '#D8D2C4'); x, y = 180, 110
    sh = Image.new('L', M.size, 0); ImageDraw.Draw(sh).rectangle((x-6, y+16, x+2*w+6, y+h+30), fill=120)
    M.paste(Image.new('RGB', M.size, '#1a1a1a'), (0, 0), sh.filter(ImageFilter.GaussianBlur(24)))
    d = ImageDraw.Draw(M)
    for e in range(4): d.rectangle((x-10+2*e, y+8-2*e, x+2*w+10-2*e, y+h+10-2*e), fill='#EFE9DA' if e % 2 else '#BFB8A6')
    s = Image.new('RGB', (2*w, h)); s.paste(P[3].resize((w, h), Image.LANCZOS), (0, 0)); s.paste(P[4].resize((w, h), Image.LANCZOS), (w, 0))
    m = Image.new('L', (2*w, 1), 0)
    for i in range(2*w): m.putpixel((i, 0), int(120*max(0, 1-abs(i-w)/90)**2))
    s.paste(Image.new('RGB', s.size, '#000'), (0, 0), m.resize(s.size)); M.paste(s, (x, y)); M.save(out / 'book-mockup.png')


def main():
    a = argparse.ArgumentParser(); a.add_argument('--atlas', action='store_true'); a.add_argument('--no-previews', action='store_true'); a = a.parse_args()
    from playwright.sync_api import sync_playwright
    src = BOOK / 'source'; ed = BOOK / 'editions'; ed.mkdir(exist_ok=True)
    fonts = fontcss().replace('@font-face', '\n@font-face')
    (src / 'styles.css').write_text(LAYOUT + fonts, encoding='utf-8')
    title = 'XAUUSD Smart Money Concepts: Beginner to Advanced'
    for n, p in zip(NAMES, atlas_pages.pages):
        (src / 'pages' / f'{n}.html').write_text(html(title, '<link rel="stylesheet" href="../styles.css">', [p]), encoding='utf-8')
    (src / 'index.html').write_text(html(title, '<link rel="stylesheet" href="styles.css">', atlas_pages.pages), encoding='utf-8')
    bad = []
    with sync_playwright() as pw:
        b = pw.chromium.launch()
        ol = ['Cover', 'The Journey to Trading Mastery'] + [f"Day {m['day']:02d}: {m['title']}" for m in DATA['modules']] + ['Days 07–10: Practical Mastery', 'The Golden Code of Trading']
        bad += render(b, src / 'index.html', ed / f'{ATLAS}.pdf', title, ol)
        (ed / 'archive').mkdir(exist_ok=True)
        shutil.copy(ed / f'{ATLAS}.pdf', ed / 'archive' / f"{ATLAS}_v{DATA['version']}.pdf")
        if not a.atlas:
            import companion_pages as cp
            f = BOOK / 'companion/index.html'; f.write_text(html('XAUUSD Smart Money Concepts: Plain-English Edition', f'<style>{cp.css}</style>', cp.out), encoding='utf-8')
            bad += render(b, f, ed / f'{PLAIN}.pdf', 'XAUUSD Smart Money Concepts: Plain-English Edition', [n for n, _ in cp.ol])
        b.close()
    if not a.no_previews: previews(ed / f'{ATLAS}.pdf')
    return 1 if any(' overlap: ' in p for p in bad) else 0


if __name__ == '__main__':
    sys.exit(main())
