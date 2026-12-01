"""Verify the source inventory, Obsidian notes and offline coverage routes."""
import re
import sys
from pathlib import Path

BUILD = Path(__file__).resolve().parents[1]
ROOT = BUILD.parent
sys.path.insert(0, str(BUILD))

import build
import content_lib as C
from book_notes import anchor


order = C.lesson_order()
ids = [lid for _, lid in order]
chapters = build.chapter_files()
assert len(C.MODULES) == 9
assert len(ids) == len(set(ids)) == 40
assert set(ids) == set(chapters)
assert len(list((BUILD / 'content').glob('[0-9][0-9]-*.md'))) == len(ids)

expected_routes = set()
for i, (_, lid) in enumerate(order, 1):
    chapter = chapters[lid]
    lesson = C.LESSONS[lid]
    steps = range(1, len(lesson['steps']) + 1)
    source = Path(chapter['path']).read_text(encoding='utf-8')
    assert Path(chapter['path']).name.startswith(f'{i:02d}-'), lid
    assert [int(n) for n in re.findall(r'^@step (\d+) ', source, re.M)] == list(steps), lid
    assert all(chapter['steps'][n]['title'] and chapter['steps'][n]['text'].strip() for n in steps), lid
    assert len(chapter['meta']['goals']) == len(lesson['goals']), lid
    assert set(chapter['meta'].get('prereq', [])) <= set(ids), lid
    assert all(chapter.get(k) for k in ('overview', 'deep', 'remember', 'interview', 'exercises', 'cheat')), lid
    assert all(s['scene']['entities'] for s in lesson['steps']), lid
    expected_routes.update(f'#/chapter-{lid}/{lid}-s{n}' for n in steps)

notes = (ROOT / 'System-Design-Notes.md').read_text(encoding='utf-8')
headings = re.findall(r'^#{1,6} (.+)$', notes, re.M)
expected_titles = [f'{i:02d}. {C.LESSONS[lid]["title"]}' for i, lid in enumerate(ids, 1)]
assert re.findall(r'^### (\d\d\. .+)$', notes, re.M) == expected_titles
assert sum(s.startswith('Μέρος ') for s in headings) == 9
appendices = [C.parse_front(p.read_text(encoding='utf-8')) for p in sorted((BUILD / 'content').glob('back-*.md'))]
assert len(appendices) == 2
for meta, body in appendices:
    assert meta['title'] in headings
    assert f'[[#{anchor(meta["title"])}]]' in notes
    for heading in re.findall(r'^## (.+?) \{#[^}]+\}$', body, re.M):
        assert f'### {heading}' in notes, heading
assert 'chapters: 40/40' in notes
assert '> [!question]-' in notes and '> [!tip]-' in notes and '#system-design/' in notes
assert not re.search(r'^\x60{3}dg|^:::', notes, re.M)
expected_anchors = {anchor(s) for s in headings}
wiki_links = re.findall(r'\[\[#([^\]\n]+)\]\]', notes.replace('[[#…]]', ''))
assert {s.split('|', 1)[0] for s in wiki_links} <= expected_anchors
assert '\ufffd' not in notes

report = (ROOT / 'Coverage-Report.md').read_text(encoding='utf-8')
routes = re.findall(r'^\| \d+ \|.*?\x60(#/chapter-[^\x60]+)\x60 \| ✓ \|$', report, re.M)
assert len(routes) == len(set(routes)) == 445
assert set(routes) == expected_routes
assert len(re.findall(r'^### Ενότητα ', report, re.M)) == 9
assert len(re.findall(r'^#### \d\d\. ', report, re.M)) == 40
print(f'Content: {len(C.MODULES)} modules, {len(ids)} lessons, {len(routes)} coverage routes, '
      f'{len(wiki_links)} internal Notes links, {len(appendices)} appendices.')
