import json, sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import diagram, fonts
B = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
d = json.load(open(os.path.join(B, 'data', 'lessons.json')))
only = sys.argv[1].split(',') if len(sys.argv) > 1 else None
css = open(os.path.join(B, 'templates', 'diagram.css')).read()
parts = []
for lid, l in d['lessons'].items():
    if only and lid not in only: continue
    for i, s in enumerate(l['steps']):
        svg, (w, h), panels = diagram.render_scene(s['scene'], uid=f'{lid}-{i}', title=s['title'])
        ph = ''.join(diagram.panel_html(p) for p in panels)
        parts.append(f'<section id="{lid}-{i+1:02d}" style="width:640px;padding:10px;border-bottom:1px solid #ccc"><h3 style="font:12px Inter">{lid} {i+1} — {s["title"]} ({w:.0f}×{h:.0f})</h3>{svg}{ph}</section>')
html = f'<!doctype html><meta charset=utf-8><style>{fonts.font_css()}{css} body{{margin:0;background:#fff}}</style>{diagram.defs_svg()}' + ''.join(parts)
open(os.path.join(B, 'out', 'gallery.html'), 'w').write(html)
print(len(parts))
