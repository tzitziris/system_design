"""Content parsing + Markdown rendering shared by all outputs."""
import html
import json
import os
import re

import markdown as mdlib

import diagram

HERE = os.path.dirname(os.path.abspath(__file__))
DATA = json.load(open(os.path.join(HERE, 'data', 'lessons.json')))
LESSONS = DATA['lessons']
MODULES = DATA['modules']
CHIPS = DATA['chips']

MODULE_EL = {
    'foundations': ('Θεμέλια', 'Πώς ταξιδεύει ένα request, τι σημαίνει «γρήγορο» και πώς κάνουμε γρήγορους υπολογισμούς χωρητικότητας.'),
    'scaling': ('Κλιμάκωση (Scaling)', 'Από έναν server σε πολλούς: load balancing, stateless υπηρεσίες, caching και CDN.'),
    'data': ('Δεδομένα & Αποθήκευση', 'Βάσεις δεδομένων, indexes, replication, sharding, consistency, consensus και transactions.'),
    'communication': ('Επικοινωνία', 'Πώς μιλούν τα συστήματα μεταξύ τους: APIs, message queues, pub/sub και real-time.'),
    'reliability': ('Αξιοπιστία', 'Πώς επιβιώνουμε από αποτυχίες: redundancy, rate limiting, timeouts/retries, observability.'),
    'architecture': ('Αρχιτεκτονική', 'Monolith vs microservices, service discovery, sagas και επεξεργασία δεδομένων.'),
    'security': ('Ασφάλεια', 'Authentication, authorization, κρυπτογράφηση και διαχείριση secrets.'),
    'shipping': ('Παράδοση λογισμικού', 'Testing και CI/CD: πώς φτάνει ο κώδικας με ασφάλεια στην παραγωγή.'),
    'design': ('Ολοκληρωμένα συστήματα', 'Από τις έννοιες στον σχεδιασμό: HLD/LLD και τρεις κλασικές μελέτες περίπτωσης.'),
}
PART_COLOR = {'foundations': '#9a6b2f', 'scaling': '#2f8a4c', 'data': '#6a4fc4', 'communication': '#cc6a17',
              'reliability': '#2e67c4', 'architecture': '#1b857f', 'security': '#c23d5d', 'shipping': '#748419',
              'design': '#4b5b78'}
LEVEL_EL = {'beginner': 'Αρχάριο', 'intermediate': 'Μέσο', 'advanced': 'Προχωρημένο'}
CHAPTER_EL = {'setup': 'Προετοιμασία', 'problem': 'Πρόβλημα', 'solution': 'Λύση', 'technique': 'Τεχνική',
              'tradeoff': 'Trade-off', 'insight': 'Διαπίστωση', 'recap': 'Ανακεφαλαίωση'}
CALLOUT_EL = {'insight': ('Βασική ιδέα', 'sparkles'), 'tip': ('Καλό να ξέρεις', 'bulb'),
              'warn': ('Προσοχή', 'alert'), 'next': ('Στη συνέχεια', 'arrowRight')}
BOX = {  # custom ::: blocks -> (css class, default title, icon)
    'note': ('bx-note', 'Σημαντικό', 'sparkles'),
    'tip': ('bx-tip', 'Καλό να ξέρεις', 'bulb'),
    'mistake': ('bx-warn', 'Συνηθισμένο λάθος', 'alert'),
    'warn': ('bx-warn', 'Προσοχή', 'alert'),
    'example': ('bx-ex', 'Από πραγματικά συστήματα', 'building'),
    'analogy': ('bx-an', 'Αναλογία', 'puzzle'),
    'define': ('bx-def', 'Ορισμός', 'book'),
    'interview': ('bx-int', 'Στη συνέντευξη', 'message'),
    'recap': ('bx-rec', 'Με μια ματιά', 'listChecks'),
    'math': ('bx-math', 'Υπολογισμός', 'sigma'),
}
LEGEND_EL = {'req': 'request', 'res': 'response', 'slow': 'αργό request', 'queue': 'σε αναμονή', 'heavy': 'βαρύ request',
             'mine': 'request της Alice', 'write': 'write (εγγραφή)', 'kill': 'invalidate', 'msg': 'μήνυμα',
             'poison': 'poison message', 'push': 'server push', 'empty': 'κενή απάντηση', 'retry': 'retry',
             'telemetry': 'telemetry', 'attack': 'επιτιθέμενος', 'ping': 'health check', 'fail': 'αποτυχημένο request'}
LEGEND_CLASS = {'req': 'k-req', 'res': 'k-res', 'slow': 'k-slow', 'queue': 'k-slow', 'heavy': 'k-heavy', 'mine': 'k-mine',
                'write': 'k-write', 'kill': 'k-kill', 'msg': 'k-msg', 'poison': 'k-poison', 'push': 'k-push',
                'empty': 'k-empty', 'retry': 'k-slow', 'telemetry': 'k-ping', 'attack': 'k-poison', 'ping': 'k-ping',
                'fail': 'k-fail'}


def esc(s):
    return html.escape(str(s), quote=True)


def lesson_order():
    out = []
    for m in MODULES:
        for l in m['lessons']:
            out.append((m, l['id']))
    return out


# ---------------------------------------------------------------- parsing
def parse_front(text):
    meta = {}
    if not text.startswith('---'):
        return meta, text
    end = text.index('\n---', 3)
    block = text[3:end].strip('\n')
    body = text[end + 4:]
    key = None
    for line in block.split('\n'):
        if not line.strip():
            continue
        if line.startswith('- ') and key:
            meta.setdefault(key, [])
            if not isinstance(meta[key], list):
                meta[key] = []
            meta[key].append(line[2:].strip())
        elif ':' in line:
            k, v = line.split(':', 1)
            key = k.strip()
            v = v.strip()
            if v.startswith('[') and v.endswith(']'):
                meta[key] = [x.strip() for x in v[1:-1].split(',') if x.strip()]
            else:
                meta[key] = v
    return meta, body


def parse_sections(body):
    """split on lines starting with '@name args'"""
    secs = []
    cur = None
    for line in body.split('\n'):
        m = re.match(r'^@(\w+)\s*(.*)$', line)
        if m:
            cur = {'name': m.group(1), 'arg': m.group(2).strip(), 'lines': []}
            secs.append(cur)
        elif cur is not None:
            cur['lines'].append(line)
    for s in secs:
        s['text'] = '\n'.join(s['lines']).strip('\n')
    return secs


def load_chapter(path):
    text = open(path, encoding='utf-8').read()
    meta, body = parse_front(text)
    secs = parse_sections(body)
    ch = {'meta': meta, 'steps': {}, 'path': path}
    for s in secs:
        if s['name'] == 'step':
            m = re.match(r'^(\d+)\s*(.*)$', s['arg'])
            n = int(m.group(1))
            ch['steps'][n] = {'title': m.group(2).strip(), 'text': s['text']}
        else:
            ch.setdefault(s['name'], [])
            ch[s['name']].append({'arg': s['arg'], 'text': s['text']})
    return ch


# ------------------------------------------------------------ markdown
_MD = None


def md_inline_fix(s):
    return s


def render_md(text, ctx=None):
    """Markdown + ::: boxes + ```dg``` diagrams + {{compare}} + ??? Q&A"""
    ctx = ctx or {}
    ph = {}

    def stash(htmlstr):
        k = f'\u0007PH{len(ph)}\u0007'
        ph[k] = htmlstr
        return f'\n\n{k}\n\n'

    lines = text.split('\n')
    out = []
    i = 0
    while i < len(lines):
        line = lines[i]
        m = re.match(r'^:::(\w+)\s*(.*)$', line)
        if m and m.group(1) in BOX:
            kind, title = m.group(1), m.group(2).strip()
            j = i + 1
            inner = []
            while j < len(lines) and lines[j].strip() != ':::':
                inner.append(lines[j])
                j += 1
            out.append(stash(box_html(kind, title, render_md('\n'.join(inner), ctx))))
            i = j + 1
            continue
        if line.startswith('```dg'):
            cap = line[5:].strip()
            j = i + 1
            inner = []
            while j < len(lines) and not lines[j].startswith('```'):
                inner.append(lines[j])
                j += 1
            out.append(stash(dsl_figure('\n'.join(inner), cap, ctx)))
            i = j + 1
            continue
        mc = re.match(r'^\{\{compare:(.*)\}\}\s*$', line.strip())
        if mc:
            out.append(stash(compare_html(mc.group(1), ctx)))
            i += 1
            continue
        out.append(line)
        i += 1
    src = '\n'.join(out)
    h = mdlib.markdown(src, extensions=['tables', 'fenced_code', 'sane_lists', 'attr_list'], output_format='html')
    for k, v in ph.items():
        h = h.replace(f'<p>{k}</p>', v).replace(k, v)
    h = typo(h)
    return h


def typo(h):
    # Greek question mark is ';' — leave as is. Nice dashes.
    h = h.replace(' -- ', ' — ')
    return h


def box_html(kind, title, inner):
    cls, deft, ic = BOX[kind]
    t = title or deft
    return (f'<aside class="box {cls}"><div class="box-h">{diagram.inline_icon(ic, 14)}<span>{esc(t)}</span></div>'
            f'<div class="box-b">{inner}</div></aside>')


# --------------------------------------------------------- diagram DSL
def _kv(tokens):
    kv, flags, pos = {}, set(), []
    for t in tokens:
        if '=' in t and not t.startswith('"'):
            k, v = t.split('=', 1)
            kv[k] = v.strip('"')
        elif t.startswith('"'):
            pos.append(t.strip('"'))
        else:
            flags.add(t)
    return kv, flags, pos


def tokenize(line):
    return re.findall(r'(?:[\w.-]+=)?"[^"]*"|\S+', line)


def parse_dsl(src):
    ents, links, flows, panels = {}, {}, [], []
    li = 0
    for raw in src.split('\n'):
        line = raw.strip()
        if not line or line.startswith('//'):
            continue
        tk = tokenize(line)
        cmd = tk[0]
        if cmd == 'n':  # n id type[:color[:glyph]] x,y "Label|line2" k=v flags
            eid, typ = tk[1], tk[2]
            parts = typ.split(':')
            x, y = [float(v) for v in tk[3].split(',')]
            kv, flags, pos = _kv(tk[4:])
            e = {'type': parts[0], 'x': x, 'y': y}
            if len(parts) > 1 and parts[1]:
                e['color'] = parts[1]
            if len(parts) > 2:
                e['glyph'] = parts[2]
            if pos:
                e['label'] = pos[0].split('|')
            if 'sub' in kv:
                e['sub'] = kv['sub']
            if 'cpu' in kv:
                e['cpu'] = float(kv['cpu'])
            if 'form' in kv:
                e['form'] = kv['form']
            tags = []
            for k in sorted(kv):
                if k.startswith('tag'):
                    bits = kv[k].split(':')
                    tg = {'text': bits[0]}
                    if len(bits) > 1 and bits[1]:
                        tg['tone'] = bits[1]
                    if len(bits) > 2 and bits[2]:
                        tg['icon'] = bits[2]
                    tags.append(tg)
            if tags:
                e['tags'] = tags
            if 'hot' in flags:
                e['heat'] = 1
            if 'dead' in flags:
                e['dead'] = 1
            if 'dim' in flags:
                e['dim'] = 1
            if 'above' in flags:
                e['pills'] = 'above'
            ents[eid] = e
        elif cmd == 'crowd':
            x0, y0, x1, y1 = [float(v) for v in tk[2].split(',')]
            kv, flags, pos = _kv(tk[3:])
            ents[tk[1]] = {'type': 'crowd', 'x0': x0, 'y0': y0, 'x1': x1, 'y1': y1, 'count': int(kv.get('count', 6)),
                           'label': pos[0] if pos else ''}
        elif cmd == 'zone':
            x0, y0, x1, y1 = [float(v) for v in tk[2].split(',')]
            kv, flags, pos = _kv(tk[3:])
            ents[tk[1]] = {'type': 'zone', 'x0': x0, 'y0': y0, 'x1': x1, 'y1': y1, 'label': pos[0] if pos else ''}
        elif cmd == 'q':
            x, y = [float(v) for v in tk[2].split(',')]
            kv, flags, pos = _kv(tk[3:])
            ents[tk[1]] = {'type': 'queue', 'x': x, 'y': y, 'n': int(kv.get('n', 3)),
                           'dir': [1, 0] if kv.get('dir', 'h') == 'h' else [0, 1], 'color': kv.get('color')}
        elif cmd == 'l':  # l from to k=v flags
            frm, to = tk[1], tk[2]
            kv, flags, pos = _kv(tk[3:])
            lid = kv.get('id', f'l{li}')
            li += 1
            if 'elbow' in flags:
                pts = [frm, [to, frm], to]
            elif 'elbowv' in flags:
                pts = [frm, [frm, to], to]
            elif 'via' in kv:
                pts = [frm] + [[float(a) for a in p.split(',')] for p in kv['via'].split(';')] + [to]
            else:
                pts = [frm, to]
            L = {'from': frm, 'to': to, 'pts': pts, 'heads': kv.get('heads', 'end')}
            if pos:
                L['label'] = pos[0]
            if 'label' in kv:
                L['label'] = kv['label']
            if 'at' in kv:
                L['labelAt'] = float(kv['at'])
            if 'tone' in kv:
                L['labelTone'] = kv['tone']
            if 'style' in kv:
                L['style'] = kv['style']
            if 'fail' in kv:
                L['fail'] = float(kv['fail'])
            links[lid] = L
            if 'kind' in kv or 'flow' in flags or 'bounce' in flags:
                f = {'route': [lid], 'rate': 1}
                if kv.get('kind') and kv.get('kind') != 'req':
                    f['kind'] = kv['kind']
                if 'bounce' in flags:
                    f['bounce'] = True
                flows.append(f)
        elif cmd == 'panel':  # panel "Title" icon=x "line" "line"
            kv, flags, pos = _kv(tk[1:])
            panels.append({'type': 'panel', 'title': pos[0] if pos else '', 'icon': kv.get('icon', 'info'),
                           'lines': pos[1:]})
    return {'entities': ents, 'links': links, 'flows': flows}, panels


_fig_counter = [0]


def dsl_figure(src, caption, ctx):
    scene, panels = parse_dsl(src)
    _fig_counter[0] += 1
    uid = f'x{_fig_counter[0]}'
    svg, (w, h), _ = diagram.render_scene(scene, uid=uid, animate=ctx.get('animate', False), title=caption)
    ph = ''.join(diagram.panel_html(p) for p in panels)
    num = ctx.get('fig_next', lambda: '')()
    cap = f'<figcaption><b>Σχήμα {num}.</b> {render_inline(caption)}</figcaption>' if caption else ''
    return f'<figure class="xfig">{svg}{ph}{cap}</figure>'


def render_inline(s):
    h = mdlib.markdown(s, output_format='html')
    return re.sub(r'^<p>(.*)</p>$', r'\1', h.strip(), flags=re.S)


def step_svg(lid, n, animate=False, uid=None):
    st = LESSONS[lid]['steps'][n - 1]
    svg, size, panels = diagram.render_scene(st['scene'], uid=uid or f'{lid}-c{n}', animate=animate, title=st['title'])
    return svg, panels


def compare_html(arg, ctx):
    # {{compare: lid/3 | lid/7 | Πριν: ... | Μετά: ...}}
    parts = [p.strip() for p in arg.split('|')]
    refs = parts[:2]
    caps = parts[2:4] + [''] * (4 - len(parts[2:4]))
    cells = []
    for k, (ref, cap) in enumerate(zip(refs, caps)):
        lid, n = ref.split('/')
        _fig_counter[0] += 1
        svg, _ = step_svg(lid, int(n), animate=False, uid=f'cmp{_fig_counter[0]}')
        tag = 'cmp-a' if k == 0 else 'cmp-b'
        cells.append(f'<div class="cmp-cell {tag}"><div class="cmp-cap">{render_inline(cap)}</div>{svg}</div>')
    num = ctx.get('fig_next', lambda: '')()
    return (f'<figure class="cmp">{"".join(cells)}<figcaption><b>Σχήμα {num}.</b> Σύγκριση «πριν» και «μετά» '
            f'(βήματα από το πρωτότυπο μάθημα, σχεδιασμένα εκ νέου).</figcaption></figure>')


# --------------------------------------------------------------- Q&A
def parse_qa(text):
    items = []
    cur = None
    for line in text.split('\n'):
        if line.startswith('??? '):
            cur = {'q': line[4:].strip(), 'a': []}
            items.append(cur)
        elif cur is not None:
            cur['a'].append(line)
    for it in items:
        it['a'] = '\n'.join(it['a']).strip()
    return items
