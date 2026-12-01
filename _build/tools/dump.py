import json, re, sys, os, html
B = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
d = json.load(open(os.path.join(B, 'data', 'lessons.json')))
def clean(s):
    s = re.sub(r'<li>', '\n  • ', s); s = re.sub(r'<(b|strong)>(.*?)</\1>', r'*\2*', s)
    s = re.sub(r'<code>(.*?)</code>', r'`\1`', s); s = re.sub(r'<[^>]+>', '', s)
    return html.unescape(s).strip()
for lid in sys.argv[1:]:
    l = d['lessons'][lid]
    print(f"### {lid} | {l['title']} | {l['minutes']}min {l['level']} | {l['summary']}")
    print('GOALS:', ' / '.join(f"{g['text']} (s{g['step']})" for g in l['goals']))
    for i, s in enumerate(l['steps']):
        c = s.get('callout') or {}
        print(f"[{i+1}] {s['chapter']} | {s['short']} | {s['title']}")
        for b in s['body']: print('  ' + clean(b))
        if c: print(f"  >{c.get('kind')}: {clean(c.get('text',''))}")
        if s.get('changes'): print('  Δ ' + ' ; '.join(s['changes']))
        pans = [e for e in s['scene']['entities'].values() if e['type']=='panel']
        for p in pans: print('  PANEL ' + p.get('title','') + ': ' + ' | '.join(p.get('lines') or []) + (' | bars: '+', '.join(f"{b.get('label')}={b.get('note')}" for b in p.get('bars',[])) if p.get('bars') else ''))
    print()
