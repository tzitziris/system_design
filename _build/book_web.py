"""Offline edition: one self-contained HTML file (fonts, SVG, CSS, JS inline)."""
import os

import content_lib as C
import diagram
import fonts

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
esc = C.esc
SEARCH_IC = '<svg width="15" height="15" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"><circle cx="11" cy="11" r="7"/><path d="m20 20-3.5-3.5"/></svg>'


def sidebar(toc, written, where):
    out = []
    specials = [e for e in toc if e.get('special') and e['level'] == 1]
    for e in specials:
        if e.get('pos') == where:
            out.append(f'<div class="grp"><a class="it solo" data-page="{e["id"]}" href="#/{e["id"]}">{esc(e["title"])}</a></div>')
    if where == 'back':
        return ''.join(out)
    for m in C.MODULES:
        key = m['id']
        t = C.MODULE_EL[key][0]
        has = any(l['id'] in written for l in m['lessons'])
        head = (f'<a href="#/part-{key}" style="color:inherit">Μέρος {int(m["num"])} · {esc(t)}</a>' if has
                else f'<span>Μέρος {int(m["num"])} · {esc(t)}</span>')
        out.append(f'<div class="grp" data-part="{key}"><div class="gh"><i style="background:{C.PART_COLOR[key]}"></i>{head}<span class="cnt"></span></div><div class="items">')
        for l in m['lessons']:
            lid = l['id']
            n = len(C.LESSONS[lid]['steps'])
            title = C.LESSONS[lid]['title']
            if lid in written:
                out.append(f'<a class="it" data-page="chapter-{lid}" data-lid="{lid}" data-n="{n}" href="#/chapter-{lid}"><span class="ck">✓</span>'
                           f'<span>{esc(title)}</span><span class="pc"></span></a>')
            else:
                out.append(f'<span class="it" style="opacity:.45;cursor:default" title="Σε επόμενη έκδοση"><span class="ck"></span><span>{esc(title)}</span><span class="pc">σύντομα</span></span>')
        out.append('</div></div>')
    return ''.join(out)


def home(written):
    stripes = ''.join(f'<i style="background:{c}"></i>' for c in C.PART_COLOR.values())
    cards = []
    for m in C.MODULES:
        t, d = C.MODULE_EL[m['id']]
        ls = ','.join(l['id'] for l in m['lessons'])
        cards.append(f'<a class="pc" data-part="{m["id"]}" data-lessons="{ls}" style="--part:{C.PART_COLOR[m["id"]]}" href="#/part-{m["id"]}">'
                     f'<div class="n">Μέρος {int(m["num"])}</div><div class="t">{esc(t)}</div><div class="d">{esc(d)}</div><div class="p"></div></a>')
    nsteps = sum(len(l['steps']) for l in C.LESSONS.values())
    return (f'<section id="home" class="home"><div class="stripes">{stripes}</div>'
            f'<div style="font:600 12px var(--sans);letter-spacing:.2em;text-transform:uppercase;color:var(--muted)">Εγχειρίδιο · Ελληνική έκδοση · offline</div>'
            f'<h1>System Design</h1><p class="sub">Από έναν server σε εκατομμύρια χρήστες</p>'
            f'<p class="prose" style="font-size:18px;color:var(--ink2)">Διαδραστικό εγχειρίδιο βασισμένο στο μάθημα <b>System Design</b> του Dilum Sanjaya '
            f'(<a href="https://designed-to-scale.vercel.app">designed-to-scale.vercel.app</a>), με ελληνική απόδοση, επεκτάσεις, νέα διαγράμματα, ερωτήσεις συνέντευξης και ασκήσεις. '
            f'Λειτουργεί εξ ολοκλήρου χωρίς σύνδεση· η πρόοδός σου αποθηκεύεται μόνο σε αυτόν τον browser.</p>'
            f'<div class="stats"><div><b>9</b>μέρη</div><div><b>40</b>κεφάλαια</div><div><b>{nsteps}</b>διαγράμματα βημάτων</div><div><b>{len(written)}</b>κεφάλαια διαθέσιμα</div></div>'
            f'<button class="cta" id="continue">Συνέχισε από εκεί που σταμάτησες →</button>'
            f'<a class="cta alt" href="#/chapter-request-lifecycle">Ξεκίνα από την αρχή</a>'
            f'<p style="font:13px var(--sans);color:var(--muted);margin-top:14px">Συντομεύσεις: <b>←/→</b> βήματα · <b>Space</b> παύση animation · <b>/</b> ή <b>⌘K</b> αναζήτηση</p>'
            f'<div class="parts">{"".join(cards)}</div></section>')


def make(built):
    ctx, toc, body, chs = built
    written = set(chs.keys())
    css = (fonts.font_css(embed=True) + open(os.path.join(HERE, 'templates', 'diagram.css')).read()
           + open(os.path.join(HERE, 'templates', 'web.css')).read())
    js = open(os.path.join(HERE, 'templates', 'web.js')).read()
    html = (f'<!doctype html><html lang="el" data-theme="light"><head><meta charset="utf-8">'
            f'<meta name="viewport" content="width=device-width, initial-scale=1">'
            f'<title>System Design — Εγχειρίδιο (offline)</title><style>{css}</style></head><body>'
            f'{diagram.defs_svg()}'
            f'<header class="top"><button class="iconbtn" id="menu" aria-label="Μενού">☰</button>'
            f'<a class="brand" href="#/home">System Design <span>· Εγχειρίδιο</span></a>'
            f'<div class="search">{SEARCH_IC}<input id="q" type="search" placeholder="Αναζήτηση σε όλο το βιβλίο…" autocomplete="off" aria-label="Αναζήτηση"><div class="results" id="results"></div></div>'
            f'<div class="prog" title="Ολοκληρωμένα κεφάλαια"><span class="bar"><i id="progbar"></i></span><span id="progtxt"></span></div>'
            f'<button class="iconbtn" id="theme" aria-label="Εναλλαγή θέματος">☾</button></header>'
            f'<div class="backdrop"></div><div class="wrap"><nav class="side" aria-label="Περιεχόμενα">'
            f'<div class="grp"><a class="it solo" data-page="home" href="#/home">Αρχική</a></div>{sidebar(toc, written, 'front')}{sidebar(toc, written, 'back')}</nav>'
            f'<main>{home(written)}{"".join(body)}</main></div><script>{js}</script></body></html>')
    out = os.path.join(ROOT, 'System-Design-Offline.html')
    open(out, 'w', encoding='utf-8').write(html)
    print('saved', out, round(len(html) / 1e6, 2), 'MB')
