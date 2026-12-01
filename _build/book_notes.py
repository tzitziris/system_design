"""Obsidian-compatible study notes (one Markdown file) generated from the chapter sources."""
import datetime
import os
import re
from pathlib import Path

import content_lib as C

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
TAG = {'foundations': 'foundations', 'scaling': 'scaling', 'data': 'data-storage', 'communication': 'communication',
       'reliability': 'reliability', 'architecture': 'architecture', 'security': 'security', 'shipping': 'shipping', 'design': 'whole-systems'}


def strip_blocks(text):
    """drop diagrams / compare markers; turn ::: boxes into Obsidian callouts"""
    out, i, lines = [], 0, text.split('\n')
    kinds = {'note': 'important', 'tip': 'tip', 'mistake': 'warning', 'warn': 'warning', 'example': 'example',
             'analogy': 'quote', 'define': 'info', 'interview': 'question', 'recap': 'summary', 'math': 'abstract'}
    while i < len(lines):
        ln = lines[i]
        if ln.startswith('```dg'):
            while i < len(lines) and not (lines[i].startswith('```') and lines[i] != ln):
                i += 1
            i += 1
            continue
        if ln.strip().startswith('{{compare:'):
            i += 1
            continue
        m = re.match(r'^:::(\w+)\s*(.*)$', ln)
        if m and m.group(1) in kinds:
            title = m.group(2) or C.BOX[m.group(1)][1]
            out.append(f'> [!{kinds[m.group(1)]}] {title}')
            i += 1
            while i < len(lines) and lines[i].strip() != ':::':
                out.append('> ' + lines[i] if lines[i].strip() else '>')
                i += 1
            i += 1
            out.append('')
            continue
        out.append(ln)
        i += 1
    return '\n'.join(out)


def anchor(title):
    return title.replace('#', '').replace('|', '').replace('[', '').replace(']', '')


def make(chs):
    appendices = [C.parse_front(p.read_text(encoding='utf-8'))
                  for p in sorted(Path(HERE, 'content').glob('back-*.md'))]
    order = [(m, l['id']) for m in C.MODULES for l in m['lessons']]
    titles = {lid: f'{no:02d}. {C.LESSONS[lid]["title"]}' for no, (m, lid) in enumerate(order, 1)}
    today = datetime.date.today().isoformat()
    L = ['---', 'title: System Design — Σημειώσεις μελέτης', 'aliases: [System Design Notes, Σημειώσεις System Design]',
         'tags: [system-design, σημειώσεις, επανάληψη]', 'source: https://designed-to-scale.vercel.app',
         f'updated: {today}', f'chapters: {len(chs)}/40', '---', '',
         '# System Design — Σημειώσεις μελέτης', '',
         '> [!info] Πώς να τις χρησιμοποιήσεις',
         '> Συμπυκνωμένες σημειώσεις επανάληψης για κάθε κεφάλαιο του *System-Design-Handbook.pdf*: σύνοψη, βασικοί ορισμοί, «να θυμάσαι» και ερωτήσεις αυτοεξέτασης με κρυμμένες απαντήσεις (κάνε κλικ στο βέλος του callout). '
         'Οι σύνδεσμοι `[[#…]]` οδηγούν σε άλλα κεφάλαια μέσα στο ίδιο αρχείο. Πρωτότυπο μάθημα: Dilum Sanjaya, designed-to-scale.vercel.app.', '',
         '## Περιεχόμενα', '']
    for m in C.MODULES:
        ls = [l['id'] for l in m['lessons'] if l['id'] in chs]
        if not ls:
            continue
        L.append(f'- **Μέρος {int(m["num"])} · {C.MODULE_EL[m["id"]][0]}** — ' + ' · '.join(f'[[#{anchor(titles[l])}]]' for l in ls))
    L += [f'- [[#{anchor(meta["title"])}]]' for meta, _ in appendices]
    L.append('')
    for m in C.MODULES:
        ls = [l['id'] for l in m['lessons'] if l['id'] in chs]
        if not ls:
            continue
        L += ['---', '', f'## Μέρος {int(m["num"])} · {C.MODULE_EL[m["id"]][0]}', '', f'*{C.MODULE_EL[m["id"]][1]}*', '']
        for lid in ls:
            ch = chs[lid]
            meta = ch['meta']
            L += [f'### {titles[lid]}', '',
                  f'#system-design/{TAG[m["id"]]} · *{meta.get("el", "")}* · επίπεδο: {C.LEVEL_EL.get(C.LESSONS[lid]["level"])} · [μάθημα](https://designed-to-scale.vercel.app/#/{lid}/1)', '',
                  f'> [!abstract] Σύνοψη', f'> {meta.get("summary", "")}', '']
            pre = [p for p in (meta.get('prereq') or []) if p in titles]
            if pre:
                L += ['**Προαπαιτούμενα:** ' + ', '.join(f'[[#{anchor(titles[p])}]]' for p in pre), '']
            goals = meta.get('goals') or []
            if goals:
                L += ['**Θα μάθεις:**'] + [f'- {g}' for g in goals] + ['']
            defs = []
            for sec in ('overview', 'deep'):
                for blk in ch.get(sec, []):
                    for d in re.finditer(r'^:::define (.+?)\n(.*?)^:::\s*$', blk['text'], flags=re.S | re.M):
                        body = ' '.join(d.group(2).split())
                        defs.append(f'- **{d.group(1).strip()}** — {body}')
            if defs:
                L += ['#### Βασικοί όροι', ''] + defs + ['']
            steps = C.LESSONS[lid]['steps']
            L += ['#### Η πορεία του μαθήματος', '']
            for n in range(1, len(steps) + 1):
                st = ch['steps'].get(n)
                if st:
                    L.append(f'{n}. {st["title"]}')
            L.append('')
            if ch.get('remember'):
                L += ['#### Να θυμάσαι', '', strip_blocks(ch['remember'][0]['text']).strip(), '']
            if ch.get('cheat'):
                L += ['> [!tip]- Σύνοψη cheat sheet'] + ['> ' + x if x.strip() else '>' for x in ch['cheat'][0]['text'].strip().split('\n')] + ['']
            qa = C.parse_qa(ch['interview'][0]['text']) if ch.get('interview') else []
            ex = C.parse_qa(ch['exercises'][0]['text']) if ch.get('exercises') else []
            if qa or ex:
                L += ['#### Αυτοεξέταση', '']
                for it in qa + ex:
                    L.append(f'> [!question]- {it["q"]}')
                    for x in it['a'].split('\n'):
                        L.append('> ' + x if x.strip() else '>')
                    L.append('')
    for meta, body in appendices:
        body = re.sub(r'^## (.+?) \{#[^}]+\}$', r'### \1', body, flags=re.M)
        body = re.sub(r'\[([^\]]+)\]\(#ch-([a-z0-9-]+)\)',
                      lambda m: f'[[#{anchor(titles[m[2]])}|{m[1]}]]', body)
        L += ['---', '', f'## {meta["title"]}', '', strip_blocks(body).strip(), '']
    L += ['---', '', '*Δημιουργήθηκε αυτόματα από τα αρχεία του `_build/content/`. Μην το επεξεργάζεσαι εδώ — άλλαξε την πηγή και ξανατρέξε το build.*', '']
    out = os.path.join(ROOT, 'System-Design-Notes.md')
    content = '\n'.join(L)
    open(out, 'w', encoding='utf-8').write(content)
    print('saved', out, content.count('\n'), 'lines')
