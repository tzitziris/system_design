import base64, os
HERE = os.path.dirname(os.path.abspath(__file__))
FD = os.path.join(HERE, 'assets', 'fonts')
RANGES = {
    'latin': 'U+0000-00FF, U+0131, U+0152-0153, U+02BB-02BC, U+02C6, U+02DA, U+02DC, U+0304, U+0308, U+0329, U+2000-206F, U+20AC, U+2122, U+2191, U+2193, U+2212, U+2215, U+FEFF, U+FFFD',
    'latin-ext': 'U+0100-02BA, U+02BD-02C5, U+02C7-02CC, U+02CE-02D7, U+02DD-02FF, U+0304, U+0308, U+0329, U+1D00-1DBF, U+1E00-1E9F, U+1EF2-1EFF, U+2020, U+20A0-20AB, U+20AD-20C0, U+2113, U+2C60-2C7F, U+A720-A7FF',
    'greek': 'U+0370-0377, U+037A-037F, U+0384-038A, U+038C, U+038E-03A1, U+03A3-03FF',
}
FAMS = [('Inter', 'inter', [400, 500, 600, 700, 800], False), ('Source Serif 4', 'source-serif-4', [400, 600, 700], True),
        ('JetBrains Mono', 'jetbrains-mono', [400, 600, 700], False)]

def font_css(embed=False):
    out = []
    for fam, slug, weights, italic in FAMS:
        styles = [('normal', w) for w in weights] + ([('italic', 400)] if italic else [])
        for style, w in styles:
            for sub, rng in RANGES.items():
                fn = f'{slug}-{sub}-{w}-{style}.woff2'
                p = os.path.join(FD, fn)
                if not os.path.exists(p):
                    continue
                if embed:
                    src = 'data:font/woff2;base64,' + base64.b64encode(open(p, 'rb').read()).decode()
                else:
                    src = 'file://' + p
                out.append(f"@font-face{{font-family:'{fam}';font-style:{style};font-weight:{w};font-display:swap;src:url({src}) format('woff2');unicode-range:{rng};}}")
    return '\n'.join(out)
