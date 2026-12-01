"""Cheat sheet: A4 landscape, dense multi-column cards built from each chapter's @cheat section."""
import os
import subprocess

import content_lib as C
import fonts

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
esc = C.esc

CSS = r'''
@page { size: A4 landscape; margin: 9mm 9mm 10mm; }
html { -webkit-print-color-adjust: exact; print-color-adjust: exact; }
body { margin: 0; font: 7.4pt/1.36 "Inter", sans-serif; color: #1d2026; }
.cs-head { display: flex; align-items: baseline; justify-content: space-between; border-bottom: 2.5px solid #1d2026; padding-bottom: 1.6mm; margin-bottom: 2.4mm; }
.cs-head h1 { font: 800 17pt/1 "Inter"; letter-spacing: -.02em; margin: 0; }
.cs-head span { font-size: 7.4pt; color: #6a6f78; }
.cols { column-count: 4; column-gap: 4mm; column-fill: auto; }
.card { break-inside: avoid; border: 1px solid #e2ddd3; border-top: 3px solid var(--part); border-radius: 5px; padding: 1.6mm 2.2mm 1mm; margin: 0 0 2.6mm; background: #fff; }
.card h2 { font: 700 8.6pt/1.2 "Inter"; margin: 0 0 1mm; color: #111; display: flex; gap: 5px; align-items: baseline; }
.card h2 .no { color: var(--part); font-variant-numeric: tabular-nums; }
.card h2 .el { font: italic 400 7pt "Source Serif 4", serif; color: #6a6f78; margin-left: auto; text-align: right; }
.part-h { break-after: avoid; font: 800 7.4pt/1 "Inter"; letter-spacing: .14em; text-transform: uppercase; color: var(--part); margin: 1mm 0 1.6mm; padding-left: 2mm; border-left: 3px solid var(--part); }
p { margin: 0 0 .8mm; } ul { margin: 0 0 .9mm; padding-left: 3.2mm; } li { margin: 0 0 .25mm; } li::marker { color: var(--part); }
b, strong { font-weight: 700; color: #000; }
code { font: 6.7pt "JetBrains Mono", monospace; background: #f3f0ea; border-radius: 2px; padding: 0 .25em; }
pre { font: 6.6pt/1.35 "JetBrains Mono", monospace; background: #f6f4ef; border-radius: 3px; padding: 1mm 1.5mm; margin: .6mm 0 1mm; white-space: pre-wrap; }
pre code { background: none; padding: 0; }
table { border-collapse: collapse; width: 100%; margin: .5mm 0 1.2mm; font-size: 6.8pt; }
th { text-align: left; font-weight: 700; border-bottom: 1px solid #1d2026; padding: .5mm 1mm; }
td { border-bottom: .5px solid #e7e2d8; padding: .5mm 1mm; vertical-align: top; }
.foot { position: fixed; bottom: -6mm; left: 0; right: 0; font-size: 6.4pt; color: #8a8f98; display: flex; justify-content: space-between; }
'''


def make(chs):
    order = [(m, l['id']) for m in C.MODULES for l in m['lessons']]
    intro = os.path.join(HERE, 'content', 'cheat-00-intro.md')
    parts = []
    if os.path.exists(intro):
        meta, body = C.parse_front(open(intro, encoding='utf-8').read())
        for blk in body.split('\n### ')[0:]:
            pass
        # intro cards: split on '### Title'
        chunks = [c for c in ('\n' + body).split('\n### ') if c.strip()]
        parts.append('<div class="part-h" style="--part:#1d2026">Γενικά · αριθμοί & πλαίσιο</div>')
        for c in chunks:
            title, _, rest = c.partition('\n')
            parts.append(f'<div class="card" style="--part:#1d2026"><h2>{esc(title.strip())}</h2>{C.render_md(rest)}</div>')
    cur = None
    for no, (m, lid) in enumerate(order, 1):
        ch = chs.get(lid)
        if not ch or not ch.get('cheat'):
            continue
        col = C.PART_COLOR[m['id']]
        if cur != m['id']:
            cur = m['id']
            parts.append(f'<div class="part-h" style="--part:{col}">Μέρος {int(m["num"])} · {esc(C.MODULE_EL[m["id"]][0])}</div>')
        el = ch['meta'].get('el', '')
        parts.append(f'<div class="card" style="--part:{col}"><h2><span class="no">{no:02d}</span>{esc(C.LESSONS[lid]["title"])}<span class="el">{esc(el)}</span></h2>'
                     f'{C.render_md(ch["cheat"][0]["text"])}</div>')
    n = sum(1 for _, lid in order if chs.get(lid) and chs[lid].get('cheat'))
    html = (f'<!doctype html><html lang="el"><head><meta charset="utf-8"><title>System Design — Cheat Sheet</title>'
            f'<style>{fonts.font_css()}{CSS}</style></head><body>'
            f'<div class="cs-head"><h1>System Design · Cheat Sheet</h1><span>Ελληνική έκδοση · {n}/40 κεφάλαια · πηγή: designed-to-scale.vercel.app (Dilum Sanjaya) · συνοδεύει το System-Design-Handbook.pdf</span></div>'
            f'<div class="cols">{"".join(parts)}</div></body></html>')
    h = os.path.join(HERE, 'out', 'cheatsheet.html')
    open(h, 'w', encoding='utf-8').write(html)
    tmp = os.path.join(HERE, 'out', 'cheatsheet-raw.pdf')
    r = subprocess.run(['node', os.path.join(HERE, 'tools', 'pdf.mjs'), h, tmp], capture_output=True, text=True)
    if r.returncode:
        print(r.stderr[:2000])
        raise SystemExit('cheat pdf failed')
    import fitz
    doc = fitz.open(tmp)
    font = fitz.Font(fontfile=os.path.join(HERE, 'assets', 'ttf', 'inter-400.ttf'))
    for i, page in enumerate(doc):
        tw = fitz.TextWriter(page.rect)
        s = f'{i + 1} / {len(doc)}'
        tw.append((page.rect.width - 9 * 2.8346 - font.text_length(s, 6.5), page.rect.height - 4 * 2.8346), s, font=font, fontsize=6.5)
        tw.write_text(page, color=(.55, .56, .6))
    doc.set_toc([])
    doc.set_metadata({'title': 'System Design — Cheat Sheet (ελληνική έκδοση)', 'author': 'Βασισμένο στο μάθημα του Dilum Sanjaya'})
    out = os.path.join(ROOT, 'System-Design-Cheat-Sheet.pdf')
    doc.save(out, garbage=3, deflate=True)
    print('saved', out, len(doc), 'pages')
