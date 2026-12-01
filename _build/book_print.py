"""Print edition: HTML -> PDF (Chrome) -> page numbers, running heads, bookmarks (PyMuPDF)."""
import html
import json
import os
import re
import subprocess
import sys
import unicodedata

import content_lib as C
import diagram
import fonts

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, 'out')
ROOT = os.path.dirname(HERE)
esc = C.esc
COVER_DSL = '''
crowd users -4,-23,4,-18 count=12 "millions of users"
n cdn block:yellow:globe -12,-12 "CDN" sub="edge"
n lb block:orange:balancer 0,-12 "Load Balancer"
n a block:blue:server -7,-3 "App" sub="stateless"
n b block:blue:server 0,-3 "App"
n c block:blue:server 7,-3 "App"
n cache block:yellow:zap -12,5 "Cache"
n db db:purple 0,7 "Primary DB"
n r1 db:purple -6,14 "Replica"
n r2 db:purple 6,14 "Replica"
q mq 13,5 n=4 dir=v color=orange
n w block:green:cpu 13,14 "Workers"
l users lb kind=req heads=end
l users cdn elbow heads=end style=dashed
l lb a elbow kind=req
l lb b kind=req
l lb c elbow kind=req
l b cache elbow heads=both style=dashed
l b db kind=write heads=both
l db r1 elbowv style=dashed label="replication"
l db r2 elbowv style=dashed
l c mq elbow kind=msg
l mq w kind=msg
'''


def cover_html():
    scene, _ = C.parse_dsl(COVER_DSL)
    svg, _, _ = diagram.render_scene(scene, uid='cover', title='System architecture')
    stripes = ''.join(f'<i style="background:{c}"></i>' for c in C.PART_COLOR.values())
    nsteps = sum(len(l['steps']) for l in C.LESSONS.values())
    return (f'<section class="cover"><div class="cv-stripes">{stripes}</div><div class="cv-inner">'
            f'<div class="cv-kick">Εγχειρίδιο · Ελληνική έκδοση</div><h1>System<br>Design</h1>'
            f'<div class="cv-sub">Από έναν server σε εκατομμύρια χρήστες</div>'
            f'<div class="cv-tag">Ένα πλήρες, οπτικό εγχειρίδιο σχεδίασης κατανεμημένων συστημάτων — από το πώς ταξιδεύει ένα request '
            f'μέχρι τον σχεδιασμό ενός chat για εκατομμύρια χρήστες. Με διαγράμματα βήμα-βήμα, trade-offs, λάθη, ερωτήσεις συνέντευξης και ασκήσεις.</div>'
            f'<div class="cv-stats"><div><b>9</b>μέρη</div><div><b>40</b>κεφάλαια</div><div><b>{nsteps}</b>διαγράμματα βημάτων</div><div><b>150+</b>όροι γλωσσαρίου</div></div>'
            f'<div class="cv-art">{svg}</div>'
            f'<div class="cv-foot"><div>Βασισμένο στο διαδραστικό μάθημα <b>System Design</b> του <b>Dilum Sanjaya</b><br>'
            f'designed-to-scale.vercel.app · ελληνική απόδοση, επέκταση και νέα διαγράμματα</div><div style="text-align:right">Έκδοση 1.0<br>Δεκέμβριος 2026</div></div>'
            f'</div></section>')


def toc_html(toc, pages=None):
    pages = pages or {}
    rows = []
    for e in toc:
        pg = pages.get(e['id'], '')
        if e['level'] == 1:
            col = C.PART_COLOR.get(e.get('part', ''), '#1d2026')
            cls = 't1' + (' tsp' if e.get('special') else '')
            rows.append(f'<a class="{cls}" href="#{e["id"]}" style="--tc:{col}"><span class="tn">{esc(e["title"])}</span><span class="dots"></span><span class="pg">{pg}</span></a>')
        else:
            rows.append(f'<a class="t2" href="#{e["id"]}"><span>{esc(e["title"])}<span class="el">{esc(e.get("el", ""))}</span></span><span class="dots"></span><span class="pg">{pg}</span></a>')
    return f'<section class="toc" id="toc"><h1>Περιεχόμενα</h1>{"".join(rows)}</section>'


def page_html(body, toc, pages=None):
    css = fonts.font_css() + open(os.path.join(HERE, 'templates', 'diagram.css')).read() + open(os.path.join(HERE, 'templates', 'book.css')).read()
    return (f'<!doctype html><html lang="el"><head><meta charset="utf-8"><title>System Design — Εγχειρίδιο</title>'
            f'<meta name="author" content="Ελληνική έκδοση βασισμένη στο μάθημα του Dilum Sanjaya">'
            f'<style>{css}</style></head><body>{diagram.defs_svg()}{cover_html()}{toc_html(toc, pages)}{"".join(body)}</body></html>')


def norm(s):
    s = unicodedata.normalize('NFKD', html.unescape(s)).lower()
    s = ''.join(ch for ch in s if not unicodedata.combining(ch))
    return re.sub(r'[^0-9a-zα-ω]+', '', s)


def heading_matches(entry, outline):
    level, title, _ = outline
    target = norm(entry['title'])
    # Chrome can repeat the first visual line in the outline of a wrapped H1.
    if entry['kind'] in {'part', 'special'}:
        return level == 1 and norm(title).startswith(target[:24])
    return bool(target) and norm(title).startswith(target[:40])


def run_pdf(html_path, pdf_path):
    r = subprocess.run(['node', os.path.join(HERE, 'tools', 'pdf.mjs'), html_path, pdf_path], capture_output=True, text=True)
    print(r.stdout.strip()[:3000], r.stderr.strip()[:3000])
    if r.returncode != 0:
        raise SystemExit('pdf failed')


def expected_headings(toc):
    """sequence of (id, title, level) in document order, as they appear as <h1>/<h2>/<h4> headings"""
    seq = []
    for e in toc:
        if e['level'] == 1 and not e.get('special'):
            seq.append({'id': e['id'], 'title': e['title'].split(' · ', 1)[1], 'lvl': 1, 'kind': 'part'})
        elif e['level'] == 1:
            seq.append({'id': e['id'], 'title': e['title'], 'lvl': 1, 'kind': 'special'})
            for t, i in e.get('subs', []):
                seq.append({'id': i, 'title': t, 'lvl': 2, 'kind': 'sub'})
        else:
            lid = e['lid']
            seq.append({'id': e['id'], 'title': C.LESSONS[lid]['title'], 'lvl': 2, 'kind': 'chapter', 'toc': e['title']})
            for t, i in e['subs']:
                seq.append({'id': i, 'title': t, 'lvl': 3, 'kind': 'sec', 'lid': lid})
    return seq


def make(built):
    ctx, toc, body, chs = built
    import fitz
    os.makedirs(OUT, exist_ok=True)
    h1 = os.path.join(OUT, 'book.html')
    p1 = os.path.join(OUT, 'book-pass1.pdf')
    open(h1, 'w').write(page_html(body, toc))
    run_pdf(h1, p1)
    doc = fitz.open(p1)
    outline = doc.get_toc(simple=False)
    # Chrome outline: one entry per heading in document order -> (lvl, title, page)
    flat = [(o[0], o[1], o[2]) for o in outline]
    seq = expected_headings(toc)
    pages = {}
    j = 0
    misses = []
    for e in seq:
        k = j
        found = None
        while k < len(flat):
            if heading_matches(e, flat[k]):
                found = k
                break
            k += 1
        if found is None:
            misses.append(e['title'])
            continue
        pages[e['id']] = flat[found][2]
        j = found + 1
    # steps (h4 inside chapters): map "lid-sN" by scanning outline titles after chapter start
    print('outline entries', len(flat), 'mapped', len(pages), 'misses', misses[:10])
    doc.close()
    if misses:
        raise ValueError(f'Unmapped PDF headings: {misses}')
    # pass 2 with page numbers in the TOC
    h2 = os.path.join(OUT, 'book.html')
    open(h2, 'w').write(page_html(body, toc, pages))
    p2 = os.path.join(OUT, 'book-pass2.pdf')
    run_pdf(h2, p2)
    finalize(p2, toc, seq, pages, os.path.join(ROOT, 'System-Design-Handbook.pdf'))


def finalize(pdf_in, toc, seq, toc_pages, pdf_out):
    import fitz
    doc = fitz.open(pdf_in)
    outline = doc.get_toc(simple=False)
    flat = [(o[0], o[1], o[2]) for o in outline]
    # re-map with final pagination
    pages, j = {}, 0
    idx_of = {}
    for e in seq:
        k = j
        while k < len(flat) and not heading_matches(e, flat[k]):
            k += 1
        if k < len(flat):
            pages[e['id']] = flat[k][2]
            idx_of[e['id']] = k
            j = k + 1
    if pages != toc_pages:
        raise ValueError('PDF heading pagination changed between TOC passes')
    # build bookmarks: parts > chapters > sections > steps
    bm = [[1, 'Εξώφυλλο', 1], [1, 'Περιεχόμενα', 2]]
    for e in seq:
        if e['id'] not in pages:
            continue
        if e['kind'] == 'part':
            bm.append([1, [t for t in toc if t['id'] == e['id']][0]['title'], pages[e['id']]])
        elif e['kind'] == 'special':
            bm.append([1, e['title'], pages[e['id']]])
        elif e['kind'] == 'sub':
            bm.append([2, e['title'], pages[e['id']]])
        elif e['kind'] == 'chapter':
            bm.append([2, e['toc'], pages[e['id']]])
        elif e['kind'] == 'sec':
            bm.append([3, e['title'], pages[e['id']]])
            if e['title'] == 'Οδηγός βημάτων':
                # following h4 entries in chrome outline = steps
                k = idx_of[e['id']] + 1
                lvl_h = None
                n = 0
                nsteps = len(C.LESSONS[e['lid']]['steps'])
                while k < len(flat) and n < nsteps:
                    lvl, title, pg = flat[k]
                    if lvl_h is None and lvl > flat[idx_of[e['id']]][0]:
                        lvl_h = lvl
                    if lvl_h is not None and lvl == lvl_h:
                        n += 1
                        bm.append([4, f'{n}. {title}', pg])
                    elif lvl <= flat[idx_of[e['id']]][0]:
                        break
                    k += 1
    # fix levels so they never jump by >1
    fixed = []
    prev = 0
    for lvl, t, p in bm:
        lvl = min(lvl, prev + 1)
        fixed.append([lvl, t, p])
        prev = lvl
    doc.set_toc(fixed)
    # running heads + folios
    font_r = fitz.Font(fontfile=os.path.join(HERE, 'assets', 'ttf', 'inter-400.ttf'))
    font_b = fitz.Font(fontfile=os.path.join(HERE, 'assets', 'ttf', 'inter-600.ttf'))
    starts = []  # (page, kind, label_left, label_right, color)
    part_of = {}
    for m in C.MODULES:
        for l in m['lessons']:
            part_of[l['id']] = m
    no_head = set([1, 2])
    for e in seq:
        if e['id'] not in pages:
            continue
        pg = pages[e['id']]
        if e['kind'] == 'part':
            no_head.add(pg)
            starts.append((pg, 'part', '', '', None))
        elif e['kind'] == 'chapter':
            lid = e['id'][3:]
            m = part_of[lid]
            starts.append((pg, 'chapter', e['toc'], f'Μέρος {int(m["num"])} · {C.MODULE_EL[m["id"]][0]}', C.PART_COLOR[m['id']]))
        elif e['kind'] == 'special':
            starts.append((pg, 'special', e['title'], 'System Design — Εγχειρίδιο', '#1d2026'))
    starts.sort()
    # TOC pages have no heads
    first_content = min([s[0] for s in starts] or [3])
    for p in range(2, first_content):
        no_head.add(p)
    W = doc[0].rect.width
    H = doc[0].rect.height
    cur = None
    si = 0
    for i, page in enumerate(doc):
        pno = i + 1
        while si < len(starts) and starts[si][0] <= pno:
            cur = starts[si]
            si += 1
        if pno == 1:
            continue
        tw = fitz.TextWriter(page.rect)
        grey = (0.45, 0.46, 0.49)
        # folio
        s = str(pno)
        fw = font_b.text_length(s, 8.5)
        x = W - 20 * 2.8346 - fw if pno % 2 == 1 else 20 * 2.8346
        tw.append((x, H - 10.5 * 2.8346), s, font=font_b, fontsize=8.5)
        is_start = cur is not None and cur[0] == pno
        if pno not in no_head and cur is not None and cur[1] != 'part' and not is_start:
            left, right = cur[2], cur[3]
            tw.append((20 * 2.8346, 11 * 2.8346), left[:90], font=font_r, fontsize=7.6)
            rw = font_r.text_length(right, 7.6)
            tw.append((W - 20 * 2.8346 - rw, 11 * 2.8346), right, font=font_r, fontsize=7.6)
            page.draw_line((20 * 2.8346, 12.8 * 2.8346), (W - 20 * 2.8346, 12.8 * 2.8346), color=(0.86, 0.84, 0.80), width=0.5)
        tw.write_text(page, color=grey)
    doc.set_metadata({'title': 'System Design — Εγχειρίδιο (ελληνική έκδοση)', 'author': 'Ελληνική απόδοση & επέκταση· πρωτότυπο μάθημα: Dilum Sanjaya',
                      'subject': 'System Design: από έναν server σε εκατομμύρια χρήστες', 'keywords': 'system design, scaling, caching, sharding, replication, CAP',
                      'creator': 'build.py (Chrome + PyMuPDF)', 'producer': 'PyMuPDF'})
    doc.set_page_labels([{'startpage': 0, 'prefix': '', 'style': 'D', 'firstpagenum': 1}])
    staged = os.path.join(OUT, 'handbook-final.pdf')
    doc.save(staged, garbage=3, deflate=True)
    os.replace(staged, pdf_out)
    print('saved', pdf_out, len(doc), 'pages', 'bookmarks', len(fixed))
    json.dump({'pages': pages, 'npages': len(doc)}, open(os.path.join(OUT, 'pagemap.json'), 'w'), ensure_ascii=False, indent=1)
