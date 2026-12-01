"""Builds the handbook HTML (print + offline) from data/lessons.json and content/*.md"""
import glob
import html
import json
import os
import re
import sys

import content_lib as C
import diagram
import fonts

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, 'out')
SITE = 'https://designed-to-scale.vercel.app'
esc = C.esc


def chapter_files():
    files = {}
    for p in sorted(glob.glob(os.path.join(HERE, 'content', '[0-9][0-9]-*.md'))):
        ch = C.load_chapter(p)
        files[ch['meta']['id']] = ch
    return files


class Ctx:
    def __init__(self, mode):
        self.mode = mode  # 'print' | 'web'
        self.animate = mode == 'web'
        self.fig = 0
        self.chapter_no = 0

    def md(self, text):
        return C.render_md(text, {'animate': self.animate, 'fig_next': self.fig_next})

    def fig_next(self):
        self.fig += 1
        return f'{self.chapter_no}.{self.fig}'


def chips_html(lid, i):
    out = []
    for c in C.CHIPS[lid][i]:
        lvl = f' {c["level"]}' if c.get('level') in ('good', 'warn', 'bad') else ''
        out.append(f'<div class="chip{lvl}"><b>{esc(c["label"])}</b><span>{esc(c["value"])}</span></div>')
    return f'<div class="chips">{"".join(out)}</div>'


def changes_html(changes):
    if not changes:
        return ''
    lis = []
    for c in changes:
        s = str(c)
        cls = 'add' if s.startswith('+') else ('del' if s.startswith('-') or s.startswith('−') else 'chg')
        lis.append(f'<li class="{cls}">{esc(s)}</li>')
    return f'<div class="chg-wrap"><div class="chg-h">Τι άλλαξε στο διάγραμμα</div><ul class="changes">{"".join(lis)}</ul></div>'


def legend_html(lesson):
    items = []
    for k in lesson.get('legend', []):
        if isinstance(k, list):
            key, label = k[0], k[1]
            label = {'handshake': 'handshake', 'waiting': 'σε αναμονή'}.get(label, label)
        else:
            key, label = k, C.LEGEND_EL.get(k, k)
        cls = C.LEGEND_CLASS.get(key, 'k-req')
        items.append(f'<span class="lg"><i class="lg-l {cls}"></i>{esc(label)}</span>')
    items.append('<span class="lg"><i class="lg-d k-res"></i>response (επιστροφή)</span>')
    return f'<div class="legend"><span class="lg-t">Υπόμνημα</span>{"".join(items)}</div>'


def split_callout(text):
    """lines beginning with '> ' form the callout paraphrase"""
    body, call = [], []
    for line in text.split('\n'):
        if line.startswith('> '):
            call.append(line[2:])
        elif line.startswith('>') and line.strip() == '>':
            call.append('')
        else:
            body.append(line)
    return '\n'.join(body).strip(), '\n'.join(call).strip()


def step_html(ctx, lid, i, st_data, st_txt, nsteps, part_key):
    n = i + 1
    title = st_txt['title'] if st_txt else st_data['title']
    body_md, call_md = split_callout(st_txt['text']) if st_txt else ('', '')
    kind = st_data.get('chapter', 'technique')
    svg, size, panels = diagram.render_scene(st_data['scene'], uid=f'{lid}-s{n}', animate=ctx.animate, title=title)
    w, h = size
    layout = 'side' if (w <= 480 and w / max(h, 1) < 1.7) else 'stack'
    pan = ''.join(diagram.panel_html(p) for p in panels)
    callout = ''
    co = st_data.get('callout') or {}
    if co and call_md:
        t, ic = C.CALLOUT_EL.get(co.get('kind'), ('Σημείωση', 'info'))
        callout = (f'<aside class="callout co-{co.get("kind")}"><div class="co-h">{diagram.inline_icon(ic, 13)}<span>{t}</span></div>'
                   f'<div class="co-b">{ctx.md(call_md)}</div></aside>')
    elif call_md:
        callout = f'<aside class="callout co-tip"><div class="co-b">{ctx.md(call_md)}</div></aside>'
    orig = esc(st_data['title'])
    fig = (f'<figure class="stage"><div class="svgwrap">{svg}</div>'
           f'<figcaption class="stage-cap">Διάγραμμα {n}/{nsteps} · <span lang="en">{orig}</span></figcaption></figure>')
    header = (f'<header class="step-h"><span class="step-n">{n}</span><span class="step-k k-{kind}">{C.CHAPTER_EL.get(kind, kind)}</span>'
              f'<h4>{esc(title)}</h4><span class="step-of">{n}/{nsteps}</span></header>{chips_html(lid, i)}')
    if ctx.mode == 'print' and layout == 'stack':
        grid = (f'<div class="step-opening">{header}{fig}</div>{pan}'
                f'<div class="step-txt">{ctx.md(body_md)}{callout}{changes_html(st_data.get("changes"))}</div>')
    elif layout == 'side':
        txt = f'<div class="step-txt">{ctx.md(body_md)}{pan}{callout}{changes_html(st_data.get("changes"))}</div>'
        grid = f'{header}<div class="step-grid">{fig}{txt}</div>'
    else:
        txt = f'<div class="step-txt">{ctx.md(body_md)}{callout}{changes_html(st_data.get("changes"))}</div>'
        grid = f'{header}<div class="step-grid">{fig}{pan}{txt}</div>'
    return f'<section class="step st-{layout}" id="{lid}-s{n}" data-i="{i}">{grid}</section>'


def qa_html(ctx, items, kind, lid):
    if kind == 'interview':
        out = []
        for k, it in enumerate(items, 1):
            if ctx.mode == 'web':
                out.append(f'<details class="qa"><summary><span class="qn">Ε{k}</span>{esc(it["q"])}</summary><div class="qa-a">{ctx.md(it["a"])}</div></details>')
            else:
                out.append(f'<div class="qa"><div class="qa-q"><span class="qn">Ε{k}</span>{esc(it["q"])}</div><div class="qa-a">{ctx.md(it["a"])}</div></div>')
        return ''.join(out)
    # exercises
    if ctx.mode == 'web':
        out = []
        for k, it in enumerate(items, 1):
            out.append(f'<details class="ex"><summary><span class="qn">{k}</span>{ctx.md(it["q"])}</summary><div class="qa-a"><b>Απάντηση.</b> {ctx.md(it["a"])}</div></details>')
        return ''.join(out)
    qs = ''.join(f'<li>{C.render_inline(it["q"])}</li>' for it in items)
    ans = ''.join(f'<li>{C.render_inline(it["a"]) if chr(10) not in it["a"] else ctx.md(it["a"])}</li>' for it in items)
    return f'<ol class="ex-list">{qs}</ol><div class="answers"><div class="ans-h">Απαντήσεις</div><ol>{ans}</ol></div>'


def chapter_html(ctx, no, module, lid, ch, toc):
    lesson = C.LESSONS[lid]
    meta = ch['meta'] if ch else {}
    ctx.chapter_no = no
    ctx.fig = 0
    part_key = module['id']
    color = C.PART_COLOR[part_key]
    steps = lesson['steps']
    el = meta.get('el', '')
    goals = meta.get('goals') or [g['text'] for g in lesson['goals']]
    gsteps = [g['step'] + 1 for g in lesson['goals']]
    goal_li = ''.join(f'<li>{esc(g)}<span class="gs">βήμα {gsteps[k] if k < len(gsteps) else ""}</span></li>' for k, g in enumerate(goals))
    prereq = meta.get('prereq') or []
    pre = ''
    if prereq:
        links = ', '.join(f'<a href="#ch-{p}">{esc(C.LESSONS[p]["title"])}</a>' for p in prereq if p in C.LESSONS)
        pre = f'<div class="prereq"><b>Προαπαιτούμενα:</b> {links}</div>'
    sec = []
    sid = lambda s: f'ch-{lid}-{s}'
    entries = []
    # opener
    sec.append(f'<header class="ch-open"><div class="ch-kick"><span class="ch-no">Κεφάλαιο {no}</span>'
               f'<span class="ch-part">Μέρος {int(module["num"])} · {esc(C.MODULE_EL[part_key][0])}</span></div>'
               f'<h1 class="ch-title" id="ch-{lid}">{esc(lesson["title"])}</h1>'
               f'<p class="ch-el">{esc(el)}</p>'
               f'<p class="ch-sum">{esc(meta.get("summary", lesson["summary"]))}</p>'
               f'<div class="ch-meta"><span>{diagram.inline_icon("signal", 13)} {C.LEVEL_EL.get(lesson["level"], lesson["level"])}</span>'
               f'<span>{diagram.inline_icon("clock", 13)} ~{lesson["minutes"]} λεπτά στο πρωτότυπο</span>'
               f'<span>{diagram.inline_icon("listOrdered", 13)} {len(steps)} βήματα · {len(steps)} διαγράμματα</span>'
               f'<span class="src">{diagram.inline_icon("globe", 13)} <a href="{SITE}/#/{lid}/1">{SITE.replace("https://", "")}/#/{lid}</a></span></div>'
               f'<div class="goals"><div class="goals-h">Θα μάθεις</div><ul>{goal_li}</ul></div>{pre}</header>')
    if ch and ch.get('overview'):
        sec.append(f'<section class="sec sec-sup" id="{sid("overview")}"><h2>Με μια ματιά <span class="badge b-sup">Συμπληρωματικό</span></h2>'
                   f'{ctx.md(ch["overview"][0]["text"])}</section>')
        entries.append(('Με μια ματιά', sid('overview')))
    # walkthrough
    stp = []
    for i, st in enumerate(steps):
        txt = ch['steps'].get(i + 1) if ch else None
        stp.append(step_html(ctx, lid, i, st, txt, len(steps), part_key))
    walk_ctrl = ''
    if ctx.mode == 'web':
        dots = ''.join(f'<button class="wdot" data-go="{i}" title="{esc((ch["steps"].get(i + 1) or {}).get("title", s["title"]) if ch else s["title"])}">{i + 1}</button>' for i, s in enumerate(steps))
        walk_ctrl = (f'<div class="walk-ctrl"><button class="wbtn wprev" aria-label="Προηγούμενο βήμα">← Πίσω</button>'
                     f'<div class="wdots">{dots}</div><button class="wbtn wnext" aria-label="Επόμενο βήμα">Επόμενο →</button>'
                     f'<button class="wbtn wplay" aria-label="Παύση animation" title="Παύση/συνέχεια animation (Space)">❚❚</button>'
                     f'<button class="wbtn wmode" title="Εναλλαγή: ένα βήμα / όλα τα βήματα">Όλα τα βήματα</button></div>')
    sec.append(f'<section class="sec sec-orig" id="{sid("walk")}"><h2>Οδηγός βημάτων <span class="badge b-orig">Από το πρωτότυπο · ελληνική απόδοση</span></h2>'
               f'<p class="orig-note">Τα {len(steps)} βήματα του διαδραστικού μαθήματος, με τη σειρά τους. '
               + ('Κάθε animated διάγραμμα έχει γίνει αριθμημένο, στατικό στιγμιότυπο· ' if ctx.mode == 'print' else 'Τα πακέτα κινούνται όπως στο πρωτότυπο (παύση με Space)· ') +
               f'οι μετρικές πάνω από κάθε διάγραμμα είναι οι τιμές του πρωτοτύπου σε εκείνο το βήμα.</p>'
               f'{legend_html(lesson)}<div class="walk" data-lesson="{lid}">{walk_ctrl}{"".join(stp)}</div></section>')
    entries.append(('Οδηγός βημάτων', sid('walk')))
    if ch and ch.get('deep'):
        sec.append(f'<section class="sec sec-sup deep" id="{sid("deep")}"><h2>Εμβάθυνση <span class="badge b-sup">Συμπληρωματικό</span></h2>'
                   f'{ctx.md(ch["deep"][0]["text"])}</section>')
        entries.append(('Εμβάθυνση', sid('deep')))
    if ch and ch.get('remember'):
        sec.append(f'<section class="sec sec-rem" id="{sid("remember")}"><h2>Να θυμάσαι</h2><div class="remember">{ctx.md(ch["remember"][0]["text"])}</div></section>')
        entries.append(('Να θυμάσαι', sid('remember')))
    if ch and ch.get('interview'):
        sec.append(f'<section class="sec sec-int" id="{sid("interview")}"><h2>Ερωτήσεις συνέντευξης</h2>'
                   f'{qa_html(ctx, C.parse_qa(ch["interview"][0]["text"]), "interview", lid)}</section>')
        entries.append(('Ερωτήσεις συνέντευξης', sid('interview')))
    if ch and ch.get('exercises'):
        sec.append(f'<section class="sec sec-ex" id="{sid("exercises")}"><h2>Ασκήσεις αυτοαξιολόγησης</h2>'
                   f'{qa_html(ctx, C.parse_qa(ch["exercises"][0]["text"]), "exercises", lid)}</section>')
        entries.append(('Ασκήσεις αυτοαξιολόγησης', sid('exercises')))
    done = ''
    if ctx.mode == 'web':
        nxt = ''
        done = (f'<div class="ch-end"><label class="done-toggle"><input type="checkbox" data-done="{lid}"> Ολοκλήρωσα αυτό το κεφάλαιο</label>'
                f'<span class="ch-nav"></span></div>')
    toc.append({'level': 2, 'title': f'{no}. {lesson["title"]}', 'id': f'ch-{lid}', 'lid': lid, 'el': el, 'subs': entries})
    return (f'<article class="chapter" id="chapter-{lid}" data-lid="{lid}" data-part="{part_key}" style="--part:{color}">'
            + ''.join(sec) + done + '</article>')


def part_html(ctx, module, toc):
    key = module['id']
    t, d = C.MODULE_EL[key]
    lis = ''.join(f'<li><a href="#ch-{l["id"]}">{esc(C.LESSONS[l["id"]]["title"])}</a></li>' for l in module['lessons'])
    toc.append({'level': 1, 'title': f'Μέρος {int(module["num"])} · {t}', 'id': f'part-{key}', 'part': key})
    return (f'<section class="part" id="part-{key}" data-part="{key}" style="--part:{C.PART_COLOR[key]}">'
            f'<div class="part-num">{module["num"]}</div><div class="part-kick">Μέρος {int(module["num"])}</div>'
            f'<h1 class="part-title">{esc(t)}</h1><p class="part-en" lang="en">{esc(module["title"])}</p>'
            f'<p class="part-desc">{esc(d)}</p><ol class="part-list">{lis}</ol></section>')


def special_html(ctx, path, toc, level=1, cls='front'):
    """front/back matter written as markdown with '# Title {#id}' headings"""
    text = open(path, encoding='utf-8').read()
    meta, body = C.parse_front(text)
    sid = meta.get('id', os.path.basename(path)[:-3])
    title = meta.get('title', '')
    ctx.chapter_no = meta.get('figno', 'Π')
    ctx.fig = 0
    h = ctx.md(body)
    # collect h2 for toc
    subs = [(html.unescape(re.sub('<[^>]+>', '', m.group(2))), m.group(1)) for m in re.finditer(r'<h2 id="([^"]+)">(.*?)</h2>', h)]
    toc.append({'level': level, 'title': title, 'id': sid, 'subs': subs, 'special': True, 'pos': cls})
    return f'<section class="special {cls} {meta.get("class", "")}" id="{sid}"><h1 class="sp-title">{esc(title)}</h1>{h}</section>'


def glossary_html(ctx, chs, toc):
    import unicodedata
    terms = []
    order = {l['id']: k + 1 for k, (m, l) in enumerate([(m, l) for m in C.MODULES for l in m['lessons']])}
    for lid, ch in chs.items():
        for sec in ('overview', 'deep'):
            for blk in ch.get(sec, []):
                for m in re.finditer(r'^:::define (.+?)\n(.*?)^:::\s*$', blk['text'], flags=re.S | re.M):
                    terms.append((m.group(1).strip(), m.group(2).strip(), lid))
    def key(t):
        s = unicodedata.normalize('NFD', t[0]).lower()
        return ''.join(c for c in s if not unicodedata.combining(c))
    terms.sort(key=key)
    rows, letter = [], None
    for title, body, lid in terms:
        k = key((title,))[:1].upper()
        if k != letter:
            letter = k
            rows.append(f'<div class="gl-letter">{esc(k)}</div>')
        ref = f'<a class="gl-ref" href="#ch-{lid}">κεφ. {order[lid]}</a>'
        rows.append(f'<dt>{esc(title)} <span class="gl-el">· {ref}</span></dt><dd>{C.render_md(body)}</dd>')
    toc.append({'level': 1, 'title': 'Γλωσσάρι', 'id': 'glossary', 'subs': [], 'special': True, 'pos': 'back'})
    intro = (f'<p>Όλοι οι όροι που ορίζονται στα κεφάλαια του βιβλίου ({len(terms)} όροι), αλφαβητικά. '
             f'Ο σύνδεσμος οδηγεί στο κεφάλαιο όπου εμφανίζεται ο ορισμός για πρώτη φορά.</p>')
    return f'<section class="special back glossary" id="glossary"><h1 class="sp-title">Γλωσσάρι</h1>{intro}<dl>{"".join(rows)}</dl></section>'


def build(mode):
    ctx = Ctx(mode)
    chs = chapter_files()
    toc = []
    body = []
    front = sorted(glob.glob(os.path.join(HERE, 'content', 'front-*.md')))
    back = sorted(glob.glob(os.path.join(HERE, 'content', 'back-*.md')))
    for p in front:
        body.append(special_html(ctx, p, toc, 1, 'front'))
    no = 0
    only = os.environ.get('ONLY', '').split(',') if os.environ.get('ONLY') else sorted(chs.keys())
    for m in C.MODULES:
        if only and not any(l['id'] in only for l in m['lessons']):
            no += len(m['lessons'])
            continue
        body.append(part_html(ctx, m, toc))
        for l in m['lessons']:
            no += 1
            if only and l['id'] not in only:
                continue
            body.append(chapter_html(ctx, no, m, l['id'], chs.get(l['id']), toc))
    for p in back:
        body.append(special_html(ctx, p, toc, 1, 'back'))
    body.append(glossary_html(ctx, {k: v for k, v in chs.items() if k in (only or chs)}, toc))
    return ctx, toc, body, chs


if __name__ == '__main__':
    import book_print
    import book_web
    import book_cheat
    import book_notes
    import book_coverage
    which = sys.argv[1:] or ['all']
    if 'all' in which:
        which = ['print', 'web', 'notes', 'cheat', 'coverage']
    if 'print' in which:
        book_print.make(build('print'))
    if 'web' in which:
        book_web.make(build('web'))
    chs = chapter_files()
    if 'notes' in which:
        book_notes.make(chs)
    if 'cheat' in which:
        book_cheat.make(chs)
    if 'coverage' in which or 'coverage-web' in which:
        book_coverage.make(chs, include_pdf='coverage' in which)
