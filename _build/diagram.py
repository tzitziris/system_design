"""Flat, top-down SVG renderer for the lesson scenes.

Takes the structured scene data of each step (entities / links / flows) and
draws an original, print-friendly 2D architecture diagram:
  * entities are laid out on a top-down grid (x -> right, y -> down),
  * overlapping cards are pushed apart,
  * links are drawn as orthogonal polylines with arrowheads and labels,
  * links that carry traffic are coloured by the kind of traffic,
  * optionally (HTML edition) packets are animated along links with SMIL.
Colours are CSS classes so the same SVG works in light and dark themes.
"""
import html
import json
import math
import os

HERE = os.path.dirname(os.path.abspath(__file__))
_ICONS = None
CH = 6.6  # approx. advance of JetBrains Mono at 11px


def icons():
    global _ICONS
    if _ICONS is None:
        d = json.load(open(os.path.join(HERE, 'data', 'lessons.json')))
        _ICONS = d['icons']
        # custom glyphs not present in the Lucide set
        _ICONS['balancer'] = [['circle', {'cx': '5', 'cy': '12', 'r': '2.5'}], ['path', {'d': 'M7.5 12h4'}],
                              ['path', {'d': 'M11.5 12 18 5.5'}], ['path', {'d': 'M11.5 12H19'}], ['path', {'d': 'M11.5 12 18 18.5'}],
                              ['path', {'d': 'M15.5 5h3v3'}], ['path', {'d': 'M16.5 10l2.5 2-2.5 2'}], ['path', {'d': 'M15.5 19h3v-3'}]]
        _ICONS.setdefault('laptop', [['rect', {'x': '4', 'y': '5', 'width': '16', 'height': '11', 'rx': '1.5'}], ['path', {'d': 'M2 19h20'}]])
    return _ICONS


def esc(s):
    return html.escape(str(s), quote=True)


def icon_svg(name, x, y, size=16, cls='ic'):
    ic = icons().get(name)
    if not ic:
        return ''
    sc = size / 24
    parts = []
    for tag, attrs in ic:
        a = ' '.join(f'{k}="{esc(v)}"' for k, v in attrs.items())
        parts.append(f'<{tag} {a}/>')
    return (f'<g class="{cls}" transform="translate({x - size / 2:.1f} {y - size / 2:.1f}) scale({sc:.4f})" '
            f'fill="none" stroke-width="2.1" stroke-linecap="round" stroke-linejoin="round">'
            + ''.join(parts) + '</g>')


def tw(text, size=11):
    return len(str(text)) * size * 0.6


def lines_of(label):
    if label is None:
        return []
    if isinstance(label, list):
        return [str(x) for x in label if str(x) != '']
    return [str(label)] if str(label) else []


COLOR_CLASS = {'blue': 'c-blue', 'orange': 'c-orange', 'green': 'c-green', 'purple': 'c-purple', 'yellow': 'c-yellow',
               'slab': 'c-slate', 'store': 'c-teal', '#8d99ae': 'c-slate', '#9fd28f': 'c-green', None: 'c-slate'}
TONE_CLASS = {'red': 't-red', 'green': 't-green', 'amber': 't-amber', 'violet': 't-violet', 'gray': 't-gray',
              'paper': 't-paper', None: 't-paper'}
KIND_CLASS = {None: 'k-req', 'req': 'k-req', 'write': 'k-write', 'msg': 'k-msg', 'mine': 'k-mine', 'heavy': 'k-heavy',
              'ping': 'k-ping', 'poison': 'k-poison', 'slow': 'k-slow', 'kill': 'k-kill', 'empty': 'k-empty',
              'push': 'k-push'}


class Box:
    def __init__(self, eid, e, cx, cy, w, h, movable=True):
        self.id, self.e, self.cx, self.cy, self.w, self.h, self.movable = eid, e, cx, cy, w, h, movable
        self.top_extra = 0
        self.bot_extra = 0

    def rect(self, pad=0):
        return (self.cx - self.w / 2 - pad, self.cy - self.h / 2 - pad - self.top_extra,
                self.cx + self.w / 2 + pad, self.cy + self.h / 2 + pad + self.bot_extra)

    def card(self, pad=0):
        return (self.cx - self.w / 2 - pad, self.cy - self.h / 2 - pad, self.cx + self.w / 2 + pad, self.cy + self.h / 2 + pad)


def overlap(a, b):
    return min(a[2], b[2]) - max(a[0], b[0]), min(a[3], b[3]) - max(a[1], b[1])


def pill(x, y, text, tone=None, icon=None, size=9.5, anchor='middle'):
    """Return (svg, width, height) for a rounded pill centred at x,y."""
    t = str(text)
    ic = 13 if icon and icon in icons() else 0
    w = tw(t, size) + 14 + ic
    h = size + 9
    x0 = x - w / 2 if anchor == 'middle' else x
    out = [f'<g class="pill {TONE_CLASS.get(tone, "t-paper")}">',
           f'<rect x="{x0:.1f}" y="{y - h / 2:.1f}" width="{w:.1f}" height="{h:.1f}" rx="{h / 2:.1f}"/>']
    if ic:
        out.append(icon_svg(icon, x0 + 7 + 5, y, 11, 'pic'))
    out.append(f'<text x="{x0 + 7 + ic:.1f}" y="{y + size * 0.36:.1f}" font-size="{size}">{esc(t)}</text></g>')
    return ''.join(out), w, h


class Scene:
    def __init__(self, scene, uid='d', kx=19.0, ky=None):
        self.scene = scene
        self.uid = uid
        ents = scene.get('entities', {})
        has_ring = any(e.get('type') == 'ring' for e in ents.values())
        self.kx = kx
        self.ky = ky if ky is not None else (-kx if has_ring else kx * 0.74)
        self.ents = ents
        self.boxes = {}
        self.panels = []
        self.floor = []  # zones
        self.build()

    def P(self, x, y):
        return x * self.kx, y * self.ky

    # ---------- layout -------------------------------------------------
    def build(self):
        for eid, e in self.ents.items():
            t = e.get('type')
            if t == 'panel':
                self.panels.append(e)
                continue
            if t == 'zone':
                x0, y0 = self.P(e['x0'], e['y0'])
                x1, y1 = self.P(e['x1'], e['y1'])
                b = Box(eid, e, (x0 + x1) / 2, (y0 + y1) / 2, abs(x1 - x0), abs(y1 - y0), movable=False)
                self.floor.append(b)
                self.boxes[eid] = b
                continue
            if t == 'crowd':
                x0, y0 = self.P(e['x0'], e['y0'])
                x1, y1 = self.P(e['x1'], e['y1'])
                w, h = max(abs(x1 - x0), 70), max(abs(y1 - y0), 40)
                b = Box(eid, e, (x0 + x1) / 2, (y0 + y1) / 2, w, h)
                b.bot_extra = 22 if e.get('label') else 0
                self.boxes[eid] = b
                continue
            cx, cy = self.P(e['x'], e['y'])
            if t == 'ring':
                r = e['r'] * self.kx
                b = Box(eid, e, cx, cy, 2 * r, 2 * r, movable=False)
                b.bot_extra = 20
                self.boxes[eid] = b
                continue
            if t == 'queue':
                n = max(1, int(e.get('n', 1)))
                dx, dy = e.get('dir', [0, -1])
                cell = 11
                if abs(dx) >= abs(dy):
                    w, h = n * (cell + 3) + 6, cell + 6
                else:
                    w, h = cell + 6, n * (cell + 3) + 6
                b = Box(eid, e, cx, cy, w, h, movable=False)
                self.boxes[eid] = b
                continue
            lab = lines_of(e.get('label'))
            sub = e.get('sub')
            glyph = e.get('glyph')
            if t == 'db' and glyph is None:
                glyph = 'database'
            if t == 'device':
                glyph = 'smartphone' if e.get('form') == 'phone' else 'laptop'
            has_icon = bool(glyph) and glyph in icons()
            textw = max([tw(s, 11) for s in lab] + [tw(sub, 9) if sub else 0] + [0])
            w = textw + 20 + (22 if has_icon else 0)
            w = max(w, 46 if t != 'ghost' else 120)
            nl = max(1, len(lab)) + (1 if sub else 0)
            h = 16 + nl * 13
            cpu = e.get('cpu')
            if t in ('block', 'db') and isinstance(cpu, (int, float)) and cpu >= 0:
                h += 11
            h = max(h, 32)
            b = Box(eid, e, cx, cy, w, h, movable=(t != 'ghost'))
            tags = e.get('tags') or []
            if tags:
                ext = len(tags) * 20 + 4
                if e.get('pills') == 'above':
                    b.top_extra = ext
                else:
                    b.bot_extra = ext
            b.glyph = glyph if has_icon else None
            self.boxes[eid] = b
        self.separate()

    def separate(self):
        movers = [b for b in self.boxes.values() if b.e.get('type') not in ('zone', 'ring', 'queue')]
        for _ in range(120):
            moved = False
            for i, a in enumerate(movers):
                for b in movers[i + 1:]:
                    ra, rb = a.rect(6), b.rect(6)
                    ox, oy = overlap(ra, rb)
                    if ox > 0 and oy > 0:
                        moved = True
                        if not a.movable and not b.movable:
                            continue
                        fa = 0.5 if (a.movable and b.movable) else (1.0 if a.movable else 0.0)
                        fb = 1 - fa
                        # push along the axis of least penetration (prefer vertical when it is close)
                        if oy <= ox * 1.15:
                            d = oy + 0.5
                            sgn = 1 if (a.cy - a.top_extra / 2 + a.bot_extra / 2) >= (b.cy - b.top_extra / 2 + b.bot_extra / 2) else -1
                            a.cy += sgn * d * fa
                            b.cy -= sgn * d * fb
                        else:
                            d = ox + 0.5
                            sgn = 1 if a.cx >= b.cx else -1
                            a.cx += sgn * d * fa
                            b.cx -= sgn * d * fb
            if not moved:
                break

    # ---------- points ---------------------------------------------------
    def anchor(self, eid):
        b = self.boxes.get(eid)
        if b is None:
            return None
        return b.cx, b.cy

    def coord(self, ref, axis):
        if isinstance(ref, (int, float)):
            return ref * (self.kx if axis == 0 else self.ky)
        s = str(ref)
        off = 0.0
        import re
        m = re.match(r'^([\w-]+?)([+-][\d.]+)?$', s)
        if m:
            s = m.group(1)
            if m.group(2):
                off = float(m.group(2))
        a = self.anchor(s)
        if a is None:
            return None
        return a[axis] + off * (self.kx if axis == 0 else self.ky)

    def point(self, p):
        if isinstance(p, str):
            x, y = self.coord(p, 0), self.coord(p, 1)
        elif isinstance(p, list) and len(p) == 2:
            x, y = self.coord(p[0], 0), self.coord(p[1], 1)
        else:
            return None
        if x is None or y is None:
            return None
        return (x, y)

    # ---------- clipping -------------------------------------------------
    @staticmethod
    def inside(p, r):
        return r[0] < p[0] < r[2] and r[1] < p[1] < r[3]

    @staticmethod
    def seg_exit(p, q, r):
        """point where segment p->q (p inside r) leaves rect r"""
        best = 1.0
        dx, dy = q[0] - p[0], q[1] - p[1]
        for edge, val in ((0, r[0]), (0, r[2]), (1, r[1]), (1, r[3])):
            d = dx if edge == 0 else dy
            if abs(d) < 1e-9:
                continue
            t = (val - p[edge]) / d
            if 0 <= t <= best:
                o = p[1 - edge] + t * (dy if edge == 0 else dx)
                lo, hi = (r[1], r[3]) if edge == 0 else (r[0], r[2])
                if lo - 1e-6 <= o <= hi + 1e-6:
                    best = t
        return (p[0] + dx * best, p[1] + dy * best)

    def clip_rect(self, eid, margin):
        b = self.boxes.get(eid)
        if b is None:
            return None
        t = b.e.get('type')
        if t == 'zone':
            return None
        if t == 'ring':
            return None
        return b.rect(margin)

    def clip(self, pts, frm, to, heads):
        r0 = self.clip_rect(frm, 3)
        if r0:
            while len(pts) > 2 and self.inside(pts[1], r0):
                pts = pts[1:]
            if self.inside(pts[0], r0):
                pts = [self.seg_exit(pts[0], pts[1], r0)] + pts[1:]
        r1 = self.clip_rect(to, 4 if heads != 'none' else 3) if to else None
        if r1:
            while len(pts) > 2 and self.inside(pts[-2], r1):
                pts = pts[:-2] + [pts[-1]]
            if self.inside(pts[-1], r1):
                pts = pts[:-1] + [self.seg_exit(pts[-1], pts[-2], r1)]
        return pts

    # ---------- rendering ------------------------------------------------
    def link_data(self):
        out = {}
        for lid, li in self.scene.get('links', {}).items():
            if not isinstance(li.get('to'), (str, type(None))):
                continue
            pts = [self.point(p) for p in li.get('pts', [])]
            pts = [p for p in pts if p]
            # remove consecutive duplicates
            clean = []
            for p in pts:
                if not clean or math.dist(clean[-1], p) > 0.5:
                    clean.append(p)
            if len(clean) < 2:
                continue
            clean = self.clip(clean, li.get('from'), li.get('to'), li.get('heads', 'end'))
            if len(clean) < 2 or math.dist(clean[0], clean[-1]) < 2:
                continue
            out[lid] = (li, clean)
        return out

    def flow_kinds(self):
        """map link id -> (kind, bounce)"""
        res = {}

        def walk(route, kind, bounce):
            for r in route:
                if isinstance(r, list):
                    walk(r, kind, bounce)
                elif isinstance(r, str):
                    res.setdefault(r, (kind, bounce))
        for f in self.scene.get('flows', []):
            kind = f.get('kind')
            bounce = bool(f.get('bounce'))
            if 'route' in f:
                walk(f['route'], kind, bounce)
            for rr in f.get('routes', []) or []:
                walk(rr.get('path', []), rr.get('kind', kind), bounce)
        return res

    @staticmethod
    def path_d(pts, r=9):
        d = f'M{pts[0][0]:.1f},{pts[0][1]:.1f}'
        for i in range(1, len(pts) - 1):
            p0, p1, p2 = pts[i - 1], pts[i], pts[i + 1]
            l1, l2 = math.dist(p0, p1), math.dist(p1, p2)
            rr = min(r, l1 / 2, l2 / 2)
            a = (p1[0] + (p0[0] - p1[0]) * rr / l1, p1[1] + (p0[1] - p1[1]) * rr / l1) if l1 else p1
            b = (p1[0] + (p2[0] - p1[0]) * rr / l2, p1[1] + (p2[1] - p1[1]) * rr / l2) if l2 else p1
            d += f' L{a[0]:.1f},{a[1]:.1f} Q{p1[0]:.1f},{p1[1]:.1f} {b[0]:.1f},{b[1]:.1f}'
        d += f' L{pts[-1][0]:.1f},{pts[-1][1]:.1f}'
        return d

    @staticmethod
    def at_frac(pts, t):
        L = [math.dist(pts[i], pts[i + 1]) for i in range(len(pts) - 1)]
        tot = sum(L) or 1
        target = tot * t
        for i, l in enumerate(L):
            if target <= l or i == len(L) - 1:
                f = 0 if l == 0 else min(1, target / l)
                p, q = pts[i], pts[i + 1]
                return (p[0] + (q[0] - p[0]) * f, p[1] + (q[1] - p[1]) * f), (q[0] - p[0], q[1] - p[1])
            target -= l
        return pts[-1], (1, 0)

    def render(self, animate=False, title=''):
        S = []  # svg chunks (floor, links, ents, over)
        floor, links, ents, over, pk = [], [], [], [], []
        bb = [math.inf, math.inf, -math.inf, -math.inf]

        def grow(r):
            bb[0] = min(bb[0], r[0]); bb[1] = min(bb[1], r[1]); bb[2] = max(bb[2], r[2]); bb[3] = max(bb[3], r[3])

        # zones
        for b in self.floor:
            e = b.e
            r = b.card()
            grow(r)
            floor.append(f'<rect class="zone" x="{r[0]:.1f}" y="{r[1]:.1f}" width="{b.w:.1f}" height="{b.h:.1f}" rx="10"/>')
            if e.get('label'):
                floor.append(f'<text class="zone-l" x="{r[0] + 9:.1f}" y="{r[1] + 14:.1f}">{esc(e["label"])}</text>')
                grow((r[0], r[1], r[0] + tw(e['label'], 9) + 20, r[1] + 20))

        kinds = self.flow_kinds()
        ld = self.link_data()
        for lid, (li, pts) in ld.items():
            style = li.get('style') or 'solid'
            kind, bounce = kinds.get(lid, (None, False))
            flowing = lid in kinds
            fail = li.get('fail')
            cls = ['lk', f's-{style}']
            if flowing and style not in ('off', 'cut'):
                cls.append(KIND_CLASS.get(kind, 'k-req'))
            elif style not in ('off',):
                cls.append('k-idle')
            if isinstance(fail, (int, float)) and fail >= 0.5:
                cls.append('k-fail')
            heads = li.get('heads', 'end')
            tone = 'muted' if style == 'off' else ('fail' if 'k-fail' in cls else (KIND_CLASS.get(kind, 'k-req')[2:] if flowing else 'idle'))
            m_end = f' marker-end="url(#ah-{tone})"' if heads in ('end', 'both') and style not in ('beat', 'cut') else ''
            m_start = f' marker-start="url(#ah-{tone})"' if heads == 'both' and style not in ('beat', 'cut') else ''
            pid = f'{self.uid}-{lid}'
            d = self.path_d(pts)
            links.append(f'<path id="{pid}" class="{" ".join(cls)}" d="{d}"{m_end}{m_start}/>')
            for p in pts:
                grow((p[0] - 6, p[1] - 6, p[0] + 6, p[1] + 6))
            if style == 'cut':
                (mx, my), _ = self.at_frac(pts, 0.5)
                over.append(f'<g class="cutx"><circle cx="{mx:.1f}" cy="{my:.1f}" r="8"/><path d="M{mx - 3.5:.1f},{my - 3.5:.1f} L{mx + 3.5:.1f},{my + 3.5:.1f} M{mx + 3.5:.1f},{my - 3.5:.1f} L{mx - 3.5:.1f},{my + 3.5:.1f}"/></g>')
            if isinstance(fail, (int, float)) and fail > 0:
                (mx, my), _ = self.at_frac(pts, 0.78)
                pct = f'{round(fail * 100)}%'
                s, w, h = pill(mx, my, f'✕ {pct}' if fail < 1 else '✕', 'red', None, 8.5)
                over.append(s)
            if li.get('label'):
                t = li.get('labelAt', 0.5)
                (mx, my), _ = self.at_frac(pts, t)
                s, w, h = pill(mx, my, li['label'], li.get('labelTone'), None, 9.5)
                over.append(s)
                grow((mx - w / 2, my - h / 2, mx + w / 2, my + h / 2))
            if not animate and flowing and style not in ('off', 'cut') and not (isinstance(fail, (int, float)) and fail >= 1):
                (px, py), _ = self.at_frac(pts, 0.32 if heads != 'both' else 0.3)
                pk.append(f'<circle class="pkt {KIND_CLASS.get(kind, "k-req")}" cx="{px:.1f}" cy="{py:.1f}" r="3.6"/>')
                if bounce:
                    (px, py), _ = self.at_frac(pts, 0.7)
                    pk.append(f'<circle class="pkt k-res" cx="{px:.1f}" cy="{py:.1f}" r="3.6"/>')

        if animate:
            pk.extend(self.animate_flows(ld))

        # entities, painter's order: top to bottom
        order = sorted([b for b in self.boxes.values() if b.e.get('type') != 'zone'],
                       key=lambda b: (0 if b.e.get('type') in ('ring', 'queue') else 1, b.cy))
        for b in order:
            svg, r = self.entity(b)
            ents.append(svg)
            grow(r)

        pad = 14
        if bb[0] == math.inf:
            bb = [-100, -60, 100, 60]
        x, y, w, h = bb[0] - pad, bb[1] - pad, bb[2] - bb[0] + 2 * pad, bb[3] - bb[1] + 2 * pad
        aria = esc(title) if title else 'diagram'
        svg = (f'<svg class="dg" xmlns="http://www.w3.org/2000/svg" viewBox="{x:.0f} {y:.0f} {w:.0f} {h:.0f}" '
               f'width="{w:.0f}" height="{h:.0f}" role="img" aria-label="{aria}">'
               f'<g class="floor">{"".join(floor)}</g><g class="links">{"".join(links)}</g>'
               f'<g class="pkts">{"".join(pk)}</g><g class="ents">{"".join(ents)}</g><g class="over">{"".join(over)}</g></svg>')
        return svg, (w, h)

    def animate_flows(self, ld):
        out = []
        n = 0
        for fi, f in enumerate(self.scene.get('flows', [])):
            kind = f.get('kind')
            bounce = bool(f.get('bounce'))
            routes = []
            if 'route' in f:
                routes.append(f['route'])
            for rr in f.get('routes', []) or []:
                routes.append(rr.get('path', []))
            rate = float(f.get('rate', 1) or 1)
            for ri, route in enumerate(routes):
                # expand nested choices into several linear routes
                seqs = [[]]
                for step in route:
                    if isinstance(step, list):
                        opts = [s for s in step if isinstance(s, str)]
                        seqs = [s + [o] for s in seqs for o in opts] if opts else seqs
                    else:
                        seqs = [s + [step] for s in seqs]
                seqs = seqs[:4]
                for si, seq in enumerate(seqs):
                    segs = [(lid, ld[lid][1]) for lid in seq if lid in ld]
                    if not segs:
                        continue
                    lens = [sum(math.dist(p[i], p[i + 1]) for i in range(len(p) - 1)) for _, p in segs]
                    speed = 150.0 * float(f.get('speed', 1) or 1)
                    durs = [max(0.35, L / speed) for L in lens]
                    one = sum(durs)
                    hold = float(f.get('hold', 0) or 0) * 0.5
                    T = (2 * one + hold) if bounce else one
                    T = T + 0.6
                    offset = (ri * 0.45 + si * T / max(1, len(seqs)) + fi * 0.3) % T
                    t0 = 0.0
                    for (lid, pts), du in zip(segs, durs):
                        pid = f'{self.uid}-{lid}'
                        s, e_ = t0 / T, (t0 + du) / T
                        out.append(self._pkt(pid, KIND_CLASS.get(kind, 'k-req'), s, e_, T, offset, forward=True))
                        if bounce:
                            bs, be = (2 * one + hold - t0 - du) / T, (2 * one + hold - t0) / T
                            out.append(self._pkt(pid, 'k-res', bs, be, T, offset, forward=False))
                        t0 += du
                    n += 1
                    if n > 14:
                        return out
        return out

    @staticmethod
    def _pkt(pid, cls, s, e, T, offset, forward=True):
        s = max(0.0, min(1.0, s)); e = max(s + 0.001, min(1.0, e))
        kp = '0;0;1;1' if forward else '1;1;0;0'
        kt = f'0;{s:.4f};{e:.4f};1'
        op_kt = f'0;{max(0, s - 0.0005):.4f};{s:.4f};{e:.4f};{min(1, e + 0.0005):.4f};1'
        return (f'<circle class="pkt {cls}" r="3.8" opacity="0">'
                f'<animateMotion dur="{T:.2f}s" begin="-{offset:.2f}s" repeatCount="indefinite" keyPoints="{kp}" keyTimes="{kt}" calcMode="linear">'
                f'<mpath href="#{pid}"/></animateMotion>'
                f'<animate attributeName="opacity" dur="{T:.2f}s" begin="-{offset:.2f}s" repeatCount="indefinite" values="0;0;1;1;0;0" keyTimes="{op_kt}"/></circle>')

    def entity(self, b):
        e = b.e
        t = e.get('type')
        if t == 'crowd':
            return self.crowd(b)
        if t == 'ring':
            return self.ring(b)
        if t == 'queue':
            return self.queue(b)
        x0, y0, x1, y1 = b.card()
        col = e.get('color')
        if t == 'db' and not col:
            col = 'purple'
        if t == 'device':
            col = None
        cc = COLOR_CLASS.get(col, 'c-slate')
        cls = ['node', cc, f'n-{t}']
        if e.get('heat') == 1:
            cls.append('hot')
        if e.get('dead') == 1:
            cls.append('dead')
        if e.get('dim') or (e.get('opacity') is not None and e.get('opacity') < 1):
            cls.append('dim')
        out = [f'<g class="{" ".join(cls)}">']
        rx = 7 if t != 'db' else 9
        if t == 'ghost':
            out.append(f'<rect class="ghost" x="{x0:.1f}" y="{y0:.1f}" width="{b.w:.1f}" height="{b.h:.1f}" rx="{rx}"/>')
        else:
            out.append(f'<rect class="bg" x="{x0:.1f}" y="{y0:.1f}" width="{b.w:.1f}" height="{b.h:.1f}" rx="{rx}"/>')
            if t == 'db':
                out.append(f'<path class="cap" d="M{x0 + 1:.1f},{y0 + 7:.1f} Q{b.cx:.1f},{y0 + 13:.1f} {x1 - 1:.1f},{y0 + 7:.1f}"/>')
            else:
                out.append(f'<rect class="band" x="{x0:.1f}" y="{y0:.1f}" width="4" height="{b.h:.1f}" rx="2"/>')
        lab = lines_of(e.get('label'))
        sub = e.get('sub')
        glyph = getattr(b, 'glyph', None)
        tx = x0 + 10
        if glyph:
            out.append(icon_svg(glyph, x0 + 18, b.cy - (5 if (isinstance(e.get('cpu'), (int, float)) and e.get('cpu') >= 0 and t in ('block', 'db')) else 0), 15, 'ic'))
            tx = x0 + 31
        nl = len(lab) + (1 if sub else 0)
        cpu = e.get('cpu')
        has_cpu = t in ('block', 'db') and isinstance(cpu, (int, float)) and cpu >= 0
        block_h = nl * 13
        ty = b.cy - block_h / 2 + 10 - (5.5 if has_cpu else 0)
        for i, s in enumerate(lab):
            out.append(f'<text class="nl" x="{tx:.1f}" y="{ty + i * 13:.1f}">{esc(s)}</text>')
        if sub:
            out.append(f'<text class="ns" x="{tx:.1f}" y="{ty + len(lab) * 13:.1f}">{esc(sub)}</text>')
        if has_cpu:
            bw = min(b.w - 20, 70)
            bx = b.cx - bw / 2 if not glyph else tx
            bw = min(bw, x1 - 8 - bx)
            by = y1 - 9
            lvl = 'hi' if cpu >= 0.85 else ('mid' if cpu >= 0.6 else 'lo')
            out.append(f'<rect class="cpu-t" x="{bx:.1f}" y="{by:.1f}" width="{bw:.1f}" height="4" rx="2"/>')
            out.append(f'<rect class="cpu-f {lvl}" x="{bx:.1f}" y="{by:.1f}" width="{max(2, bw * min(1, cpu)):.1f}" height="4" rx="2"/>')
            out.append(f'<text class="cpu-l" x="{x1 - 5:.1f}" y="{by - 2:.1f}" text-anchor="end">{round(cpu * 100)}%</text>')
        if e.get('dead') == 1:
            out.append(f'<path class="strike" d="M{x0 + 4:.1f},{y1 - 4:.1f} L{x1 - 4:.1f},{y0 + 4:.1f}"/>')
        out.append('</g>')
        r = [x0, y0, x1, y1]
        tags = e.get('tags') or []
        if tags:
            above = e.get('pills') == 'above'
            yy = (y0 - 13) if above else (y1 + 13)
            for tg in tags:
                if isinstance(tg, dict):
                    s, w, h = pill(b.cx, yy, tg.get('text', ''), tg.get('tone'), tg.get('icon'))
                else:
                    s, w, h = pill(b.cx, yy, tg, None, None)
                out.append(s)
                r = [min(r[0], b.cx - w / 2), min(r[1], yy - h / 2), max(r[2], b.cx + w / 2), max(r[3], yy + h / 2)]
                yy += -20 if above else 20
        return ''.join(out), r

    def crowd(self, b):
        e = b.e
        x0, y0, x1, y1 = b.card()
        out = [f'<g class="crowd"><rect class="bg" x="{x0:.1f}" y="{y0:.1f}" width="{b.w:.1f}" height="{b.h:.1f}" rx="10"/>']
        n = max(1, min(int(e.get('count', 5)), 15))
        cols = min(n, max(1, int((b.w - 10) // 18)))
        rows = math.ceil(n / cols)
        cw, rh = 18, min(22, (b.h - 8) / max(1, rows))
        gx = b.cx - (cols - 1) * cw / 2
        gy = b.cy - (rows - 1) * rh / 2
        tones = ['p1', 'p2', 'p3', 'p4', 'p5']
        k = 0
        for rr in range(rows):
            for c in range(cols):
                if k >= n:
                    break
                px, py = gx + c * cw, gy + rr * rh
                out.append(f'<g class="person {tones[k % 5]}"><circle cx="{px:.1f}" cy="{py - 4:.1f}" r="3.2"/><rect x="{px - 4.5:.1f}" y="{py:.1f}" width="9" height="8" rx="3.5"/></g>')
                k += 1
        out.append('</g>')
        r = [x0, y0, x1, y1]
        if e.get('label'):
            s, w, h = pill(b.cx, y1 + 13, e['label'], None, 'users')
            out.append(s)
            r = [min(x0, b.cx - w / 2), y0, max(x1, b.cx + w / 2), y1 + 13 + h / 2]
        return ''.join(out), r

    def queue(self, b):
        e = b.e
        n = max(1, int(e.get('n', 1)))
        dx, dy = e.get('dir', [0, -1])
        cell = 11
        col = COLOR_CLASS.get(e.get('color'), 'c-orange')
        out = [f'<g class="queue {col}">']
        x0, y0, x1, y1 = b.card()
        out.append(f'<rect class="qbg" x="{x0:.1f}" y="{y0:.1f}" width="{b.w:.1f}" height="{b.h:.1f}" rx="5"/>')
        for i in range(n):
            if abs(dx) >= abs(dy):
                cx = x0 + 3 + i * (cell + 3)
                cy = y0 + 3
            else:
                cx = x0 + 3
                cy = y0 + 3 + i * (cell + 3)
            out.append(f'<rect class="qm" x="{cx:.1f}" y="{cy:.1f}" width="{cell}" height="{cell}" rx="2.5"/>')
        out.append('</g>')
        return ''.join(out), [x0, y0, x1, y1]

    def ring(self, b):
        e = b.e
        r = b.w / 2
        cx, cy = b.cx, b.cy
        sg = -1 if self.ky < 0 else 1
        out = [f'<g class="ring"><circle class="rc" cx="{cx:.1f}" cy="{cy:.1f}" r="{r:.1f}"/>']
        nodes = sorted(e.get('nodes', []), key=lambda n: n['a'])
        moved = set(e.get('moved', []) or [])

        def owner(a):
            o = nodes[-1] if nodes else None
            for nd in nodes:
                if nd['a'] <= a:
                    o = nd
            return o
        # arcs owned by each node
        for i, nd in enumerate(nodes):
            a0 = nd['a']
            a1 = nodes[(i + 1) % len(nodes)]['a']
            if a1 <= a0:
                a1 += 360
            p0 = (cx + r * math.cos(math.radians(a0)), cy + sg * r * math.sin(math.radians(a0)))
            p1 = (cx + r * math.cos(math.radians(a1)), cy + sg * r * math.sin(math.radians(a1)))
            large = 1 if (a1 - a0) > 180 else 0
            sweep = 1 if sg > 0 else 0
            out.append(f'<path class="arc {COLOR_CLASS.get(nd.get("color"), "c-slate")}" d="M{p0[0]:.1f},{p0[1]:.1f} A{r:.1f},{r:.1f} 0 {large} {sweep} {p1[0]:.1f},{p1[1]:.1f}"/>')
        for k in e.get('keys', []) or []:
            o = owner(k)
            kx, ky = cx + r * math.cos(math.radians(k)), cy + sg * r * math.sin(math.radians(k))
            mc = ' moved' if k in moved else ''
            out.append(f'<circle class="key {COLOR_CLASS.get(o.get("color") if o else None, "c-slate")}{mc}" cx="{kx:.1f}" cy="{ky:.1f}" r="{4.2 if mc else 3.2}"/>')
        out.append('</g>')
        rr = [cx - r - 6, cy - r - 6, cx + r + 6, cy + r + 6]
        if e.get('label'):
            s, w, h = pill(cx, cy, e['label'], 'paper', None, 9)
            out.append(s)
        return ''.join(out), rr


def render_scene(scene, uid='d', animate=False, title=''):
    sc = Scene(scene, uid=uid)
    svg, size = sc.render(animate=animate, title=title)
    return svg, size, sc.panels


ARROW_TONES = ['idle', 'req', 'write', 'msg', 'mine', 'heavy', 'ping', 'poison', 'slow', 'kill', 'empty', 'push', 'muted', 'fail', 'res']


def defs_svg():
    marks = []
    for t in ARROW_TONES:
        marks.append(f'<marker id="ah-{t}" viewBox="0 0 10 10" refX="8.6" refY="5" markerWidth="8" markerHeight="8" '
                     f'markerUnits="userSpaceOnUse" orient="auto-start-reverse"><path class="ah ah-{t}" d="M0.5,0.8 L9.5,5 L0.5,9.2 Z"/></marker>')
    return f'<svg width="0" height="0" style="position:absolute" aria-hidden="true"><defs>{"".join(marks)}</defs></svg>'


def panel_html(p):
    """HTML card for a scene 'panel' (side card with lines / bar chart)."""
    ic = p.get('icon')
    head = f'<div class="pn-h">{inline_icon(ic, 14) if ic else ""}<span>{esc(p.get("title", ""))}</span></div>'
    body = []
    lines = p.get('lines') or []
    if lines:
        rows = []
        for ln in lines:
            s = str(ln)
            if s.startswith('#'):
                rows.append(f'<div class="pn-c">{_pb(s.lstrip("# "))}</div>')
            elif s.startswith('='):
                rows.append(f'<div class="pn-t">{_pb(s.lstrip("= "))}</div>')
            elif s.startswith('!'):
                rows.append(f'<div class="pn-w">{_pb(s.lstrip("! "))}</div>')
            elif s.startswith('+') and not s.startswith('++'):
                rows.append(f'<div class="pn-a">{_pb(s)}</div>')
            else:
                rows.append(f'<div class="pn-l">{_pb(s)}</div>')
        body.append('<div class="pn-lines">' + ''.join(rows) + '</div>')
    if p.get('chart') == 'bars':
        rows = []
        for bar in p.get('bars', []):
            fr, to = float(bar.get('from', 0) or 0), float(bar.get('to', 0) or 0)
            tone = bar.get('tone', 'gray')
            lab = str(bar.get('label', ''))
            ind = len(lab) - len(lab.lstrip(' '))
            rows.append(f'<div class="pb-r{" pb-b" if bar.get("bold") else ""}"><span class="pb-l" style="padding-left:{ind * 8}px">{esc(lab.strip())}</span>'
                        f'<span class="pb-t"><span class="pb-f t-{tone}" style="left:{fr * 100:.1f}%;width:{max(1.5, (to - fr) * 100):.1f}%"></span></span>'
                        f'<span class="pb-n">{esc(bar.get("note", ""))}</span></div>')
        body.append('<div class="pn-bars">' + ''.join(rows) + '</div>')
    if p.get('chart') == 'hockey':
        m = float(p.get('marker', 0.5))
        pts = []
        for i in range(0, 101):
            u = i / 100 * 0.97
            yv = 1 / (1 - u)
            pts.append((i * 2.2, 70 - min(66, (yv - 1) * 2.4)))
        d = 'M' + ' L'.join(f'{x:.1f},{y:.1f}' for x, y in pts)
        mu = m * 0.97
        my = 70 - min(66, (1 / (1 - mu) - 1) * 2.4)
        lvl = 'bad' if m >= 0.88 else ('warn' if m >= 0.75 else 'good')
        body.append(f'<svg class="hockey" viewBox="-6 -4 236 92" role="img" aria-label="latency vs utilization">'
                    f'<path class="hk-ax" d="M0,0 L0,72 L222,72"/><path class="hk-c" d="{d}"/>'
                    f'<line class="hk-m" x1="{m * 220:.1f}" y1="72" x2="{m * 220:.1f}" y2="{my:.1f}"/>'
                    f'<circle class="hk-d {lvl}" cx="{m * 220:.1f}" cy="{my:.1f}" r="4.5"/>'
                    f'<text x="110" y="86" text-anchor="middle">utilization → {round(m * 100)}%</text>'
                    f'<text x="4" y="8">latency</text></svg>')
    return f'<div class="panel">{head}{"".join(body)}</div>'


def _pb(s):
    import re as _re
    return _re.sub(r'\*\*(.+?)\*\*', r'<b>\1</b>', esc(s))


def inline_icon(name, size=14):
    ic = icons().get(name)
    if not ic:
        return ''
    parts = []
    for tag, attrs in ic:
        a = ' '.join(f'{k}="{esc(v)}"' for k, v in attrs.items())
        parts.append(f'<{tag} {a}/>')
    return (f'<svg class="ii" width="{size}" height="{size}" viewBox="0 0 24 24" fill="none" stroke="currentColor" '
            f'stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{"".join(parts)}</svg>')
