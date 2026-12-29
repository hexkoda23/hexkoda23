"""Draws the animated SVGs used in README.md.

Usage: python tools/build.py <path to outfit-latin-wght-normal.woff2> <folder with site screenshots>
Every picture is self contained: font inside, no scripts, no outside services.
"""
import base64, io, math, sys
from pathlib import Path
from fontTools import subset
from fontTools.ttLib import TTFont

FONT, SHOTS = Path(sys.argv[1]), Path(sys.argv[2])
OUT = Path(__file__).resolve().parent.parent / 'assets'
THEMES = {
    'dark': dict(bg='#07090b', panel='#0f1517', line='#253135', edge='#55666a', text='#f1f5f5', soft='#adbcbf',
                 accent='#a5e4e2', ink='#06201f', stop='#ff9f8c', wait='#ffd587'),
    'light': dict(bg='#edf2f2', panel='#ffffff', line='#c6d3d4', edge='#7d8f92', text='#0b1416', soft='#465558',
                  accent='#0a6664', ink='#ffffff', stop='#ad3519', wait='#855600'),
}


def font_css(text):
    f = TTFont(FONT)
    s = subset.Subsetter(subset.Options(flavor='woff2', layout_features=['kern', 'liga']))
    s.populate(text=text + ' ')
    s.subset(f)
    f.flavor = 'woff2'
    b = io.BytesIO()
    f.save(b)
    return ("@font-face{font-family:O;font-weight:100 900;src:url(data:font/woff2;base64,"
            + base64.b64encode(b.getvalue()).decode() + ") format('woff2')}text{font-family:O,'Segoe UI',Arial,sans-serif}")


def svg(name, w, h, title, chars, css, body):
    (OUT / name).write_text(
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" role="img" aria-label="{title}">'
        f'<title>{title}</title><style>{font_css(chars)}{css}'
        '@media(prefers-reduced-motion:reduce){*{animation:none!important}.mv{display:none}.st{display:inline}}</style>'
        f'{body}</svg>', encoding='utf-8')


# ---------- hero ----------
def ridge(pts, h):
    """Smooth curve through pts, closed below so nearer lines hide the ones behind."""
    d = f'M{pts[0][0]:.0f} {pts[0][1]:.1f}'
    for i in range(1, len(pts)):
        p0, p1, p2 = pts[i - 1], pts[i], pts[min(i + 1, len(pts) - 1)]
        k = (p2[1] - p0[1]) / 6
        dx = (p1[0] - p0[0]) / 3
        if i == 1:
            d += f'C{p0[0] + dx:.0f} {p0[1]:.1f} {p1[0] - dx:.0f} {p1[1] - k:.1f} {p1[0]:.0f} {p1[1]:.1f}'
        else:
            d += f'S{p1[0] - dx:.0f} {p1[1] - k:.1f} {p1[0]:.0f} {p1[1]:.1f}'
    return d + f'V{h + 9}H{pts[0][0]:.0f}Z'


def hero(theme, mobile):
    c = THEMES[theme]
    w, h = (400, 430) if mobile else (880, 380)
    lines, frames, step = (15, 12, 25) if mobile else (19, 12, 40)
    top = 285 if mobile else 150
    xs = list(range(-step, w + 2 * step, step))

    def y(x, row, t):
        u, z = x / w, row / (lines - 1)
        lift = (.55 + .45 * u) if mobile else 1 / (1 + math.exp(-(u - .62) * 11))
        amp = (16 + 44 * z) * lift * (.8 if mobile else 1.25)
        v = (math.sin(u * 5.2 + z * 3.1 + t) * .55 + math.sin(u * 9.7 - z * 4.3 + 2 * t) * .27
             + math.sin(u * 15.1 + z * 7.7 - t) * .18)
        return top + (h + 34 - top) * z ** 1.35 - amp * (v + .35)

    waves = ''
    for r in range(lines):
        ds = [ridge([(x, y(x, r, 2 * math.pi * f / frames)) for x in xs], h) for f in range(frames)]
        o = .25 + .75 * r / (lines - 1)
        waves += (f'<path fill="{c["bg"]}" stroke="url(#g)" stroke-opacity="{o:.2f}" stroke-width="{.8 + .6 * o:.2f}" d="{ds[0]}">'
                  f'<animate attributeName="d" dur="22s" repeatCount="indefinite" values="{";".join(ds + ds[:1])}"/></path>')
    still = ''.join(f'<path fill="{c["bg"]}" stroke="url(#g)" stroke-opacity="{.25 + .75 * r / (lines - 1):.2f}" '
                    f'd="{ridge([(x, y(x, r, 0)) for x in xs], h)}"/>' for r in range(lines))
    left = .25 if mobile else .46
    first, last = 'Adeleke', 'Kehinde'

    def word(s, x, yy, size, start):
        # one tspan-free text per letter would break kerning, so each word rises as a whole behind a mask
        return (f'<g clip-path="url(#c{start})"><text class="up" style="animation-delay:{.15 + start * .13:.2f}s" x="{x}" y="{yy}" '
                f'font-size="{size}" font-weight="500" letter-spacing="{-size * .038:.1f}" fill="{c["text"]}">{s}</text></g>')

    if mobile:
        clips = '<clipPath id="c0"><rect y="30" width="400" height="76"/></clipPath><clipPath id="c1"><rect y="94" width="400" height="76"/></clipPath>'
        words = word(first, 26, 90, 66, 0) + word(last, 26, 152, 66, 1)
        intro = [('Software engineer. I build AI systems', 204), ('and the backends they depend on.', 230)]
        size, ix = 19, 28
    else:
        clips = '<clipPath id="c0"><rect y="44" width="880" height="100"/></clipPath><clipPath id="c1"><rect y="126" width="880" height="100"/></clipPath>'
        words = word(first, 44, 122, 88, 0) + word(last, 44, 204, 88, 1)
        intro = [('Software engineer. I build AI systems', 254), ('and the backends they depend on.', 282)]
        size, ix = 21, 48
    text = ''.join(f'<text class="in" style="animation-delay:{.65 + i * .1:.2f}s" x="{ix}" y="{yy}" font-size="{size}" fill="{c["soft"]}">{s}</text>'
                   for i, (s, yy) in enumerate(intro))
    css = ('.st{display:none}.up{animation:up 1.1s cubic-bezier(.16,1,.3,1) both}.in{animation:in 1.2s cubic-bezier(.16,1,.3,1) both}'
           '.w{animation:f 2.4s ease-out both}@keyframes up{from{transform:translateY(110px)}}'
           '@keyframes in{from{opacity:0;transform:translateY(12px)}}@keyframes f{from{opacity:0}}')
    body = (f'<defs><clipPath id="p"><rect width="{w}" height="{h}" rx="18"/></clipPath>{clips}'
            f'<linearGradient id="g" gradientUnits="userSpaceOnUse" x1="0" y1="0" x2="{w}" y2="0"><stop offset="{left}" stop-color="{c["accent"]}" stop-opacity="{.35 if mobile else 0}"/>'
            f'<stop offset=".78" stop-color="{c["accent"]}"/><stop offset="1" stop-color="{c["accent"]}" stop-opacity=".45"/></linearGradient></defs>'
            f'<g clip-path="url(#p)"><rect width="{w}" height="{h}" fill="{c["bg"]}"/><g class="w"><g class="mv">{waves}</g><g class="st">{still}</g></g>'
            + words + text + '</g>')
    svg(f'hero-{theme}{"-mobile" if mobile else ""}.svg', w, h,
        'Adeleke Kehinde. Software engineer. I build AI systems and the backends they depend on.',
        first + last + ''.join(s for s, _ in intro), css, body)


# ---------- how the AI layer works ----------
AGENTS = ['Safety', 'Quantities', 'Bills', 'HR', 'Fleet', 'Drone', 'Cost control', 'Survey']
SCENES = [  # question, agent, final card (heading, detail, colour)
    (['How many excavators', 'do we have?'], 4, ('Answered', ['Counted from', 'the database'], 'accent')),
    (['Show me what', 'everyone earns'], 3, ('Stopped', ['You don’t have', 'access to pay'], 'stop')),
    (['Mark this survey kit', 'as repaired'], 7, ('Approved', ['Saved, and kept', 'in the log'], 'accent')),
]
SCENE = 6.5
TOTAL = SCENE * len(SCENES)


def window(name, scene, a, b, prop='opacity', off='0', on='1', ease=.3):
    """Keyframes that hold `on` between a and b seconds of one scene."""
    p = lambda s: f'{max(0, min(100, (scene * SCENE + s) / TOTAL * 100)):.2f}%'
    return (f'@keyframes {name}{{0%,{p(a)}{{{prop}:{off}}}{p(a + ease)},{p(b)}{{{prop}:{on}}}{p(b + ease)},100%{{{prop}:{off}}}}}'
            f'.{name}{{animation:{name} {TOTAL}s linear infinite both}}')


def travel(name, scene, a, b):
    """A line that draws itself, stays lit, then fades with the scene."""
    p = lambda s: f'{(scene * SCENE + s) / TOTAL * 100:.2f}%'
    return (f'@keyframes {name}{{0%,{p(a)}{{stroke-dashoffset:1;opacity:1;animation-timing-function:cubic-bezier(.65,0,.35,1)}}'
            f'{p(b)},{p(SCENE - .6)}{{stroke-dashoffset:0;opacity:1}}{p(SCENE - .25)}{{stroke-dashoffset:0;opacity:0}}'
            f'{p(SCENE - .24)},100%{{stroke-dashoffset:1;opacity:0}}}}.{name}{{animation:{name} {TOTAL}s infinite both}}')


def flow(theme, mobile):
    c = THEMES[theme]
    css, body, chars = '', '', ''
    if mobile:
        w, h = 400, 640
        q, qw, qh = (60, 24), 280, 76
        hub = (200, 156)
        aw, ah = 142, 40
        ag = [((24 if i % 2 == 0 else 234), 206 + (i // 2) * 54) for i in range(8)]
        gate = (200, 452)
        rx, ry, rw, rh = 60, 512, 280, 104
        start = (200, 100)
        to_agent = lambda i: f'M200 178V{ag[i][1] + 10}H{ag[i][0] + (aw if i % 2 == 0 else 0)}'
        to_gate = lambda i: f'M{ag[i][0] + (aw if i % 2 == 0 else 0)} {ag[i][1] + 30}H200V430'
        gate_out = 'M200 474V512'
        fs, tx = 17, 'middle'
    else:
        w, h = 880, 424
        q, qw, qh = (28, 174), 206, 76
        hub = (300, 212)
        aw, ah = 128, 36
        ag = [(388, 26 + i * 48) for i in range(8)]
        gate = (600, 212)
        rx, ry, rw, rh = 672, 156, 180, 112
        start = (234, 212)
        to_agent = lambda i: f'M322 212C356 212 352 {ag[i][1] + 18} 388 {ag[i][1] + 18}'
        to_gate = lambda i: f'M516 {ag[i][1] + 18}C552 {ag[i][1] + 18} 544 212 578 212'
        gate_out = 'M622 212H672'
        fs, tx = 16, 'start'
    hub_in = f'M{start[0]} {start[1]}' + (f'V{hub[1] - 22}' if mobile else f'H{hub[0] - 22}')
    t = lambda x, y, s, size, col, extra='', anchor='start': (
        f'<text x="{x}" y="{y}" font-size="{size}" fill="{c[col]}" text-anchor="{anchor}" {extra}>{s}</text>')
    paths = [hub_in, gate_out] + [f(i) for i in range(8) for f in (to_agent, to_gate)]
    body += f'<g fill="none" stroke="{c["line"]}" stroke-width="1.5">' + ''.join(f'<path d="{d}"/>' for d in paths) + '</g>'
    # lit routes
    for s, (_, a, final) in enumerate(SCENES):
        last = s == len(SCENES) - 1
        route = [(hub_in, .6, 1.0), (to_agent(a), 1.1, 1.75), (to_gate(a), 2.0, 2.65)]
        if final[2] != 'stop':
            route.append((gate_out, 2.8, 3.1))
        for k, (d, b0, b1) in enumerate(route):
            css += travel(f'r{s}{k}', s, b0, b1)
            body += (f'<path class="r{s}{k}" d="{d}" pathLength="1" stroke-dasharray="1 1" fill="none" stroke="{c["accent"]}" '
                     f'stroke-width="2.25" stroke-linecap="round"{"" if last else " opacity=\"0\""}/>')
    # question card
    body += f'<rect x="{q[0]}" y="{q[1]}" width="{qw}" height="{qh}" rx="14" fill="{c["panel"]}" stroke="{c["line"]}"/>'
    # hub and gate
    body += f'<circle cx="{hub[0]}" cy="{hub[1]}" r="22" fill="{c["panel"]}" stroke="{c["line"]}" stroke-width="1.5"/>'
    body += f'<circle cx="{gate[0]}" cy="{gate[1]}" r="22" fill="{c["panel"]}" stroke="{c["line"]}" stroke-width="1.5"/>'
    css += (f'@keyframes hub{{0%,{1.0 / SCENE * 100:.1f}%{{opacity:0}}{1.2 / SCENE * 100:.1f}%,{5.9 / SCENE * 100:.1f}%{{opacity:1}}{6.2 / SCENE * 100:.1f}%,100%{{opacity:0}}}}'
            f'.hub{{animation:hub {SCENE}s linear infinite both}}')
    hx, hy = hub
    # one dot that leads to three
    ends = [(-7, 7), (0, 7), (7, 7)] if mobile else [(7, -7), (7, 0), (7, 7)]
    sx, sy = (0, -7) if mobile else (-7, 0)
    dot = lambda x, y: f'M{hx + x - 1} {hy + y}a1 1 0 1 0 2 0a1 1 0 1 0-2 0'
    fork = dot(sx, sy) + ''.join(f'M{hx + sx} {hy + sy}L{hx + x} {hy + y}' + dot(x, y) for x, y in ends)
    body += f'<path d="{fork}" fill="none" stroke="{c["soft"]}" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"/>'
    body += (f'<g class="hub"><circle cx="{hx}" cy="{hy}" r="22" fill="{c["accent"]}"/>'
             f'<path d="{fork}" fill="none" stroke="{c["ink"]}" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"/></g>')
    gx, gy = gate
    lock = lambda col: (f'<g fill="none" stroke="{col}" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">'
                        f'<rect x="{gx - 7}" y="{gy - 2}" width="14" height="10" rx="2.5"/><path d="M{gx - 4} {gy - 2}v-3a4 4 0 0 1 8 0v3"/></g>')
    body += lock(c['soft'])
    if mobile:
        body += t(236, hy + 6, 'Coordinator', 15, 'soft') + t(236, gy + 6, 'Your access', 15, 'soft')
    else:
        body += t(hx, hy + 44, 'Coordinator', 14, 'soft', anchor='middle') + t(gx, gy + 44, 'Your access', 14, 'soft', anchor='middle')
    # agents
    for i, name in enumerate(AGENTS):
        x, y = ag[i]
        body += (f'<rect x="{x}" y="{y}" width="{aw}" height="{ah}" rx="{ah / 2}" fill="{c["bg"]}" stroke="{c["line"]}" stroke-width="1.5"/>'
                 + t(x + aw / 2, y + ah / 2 + 5.5, name, 15.5, 'soft', anchor='middle'))
    for s, (question, a, (head, detail, col)) in enumerate(SCENES):
        last = s == len(SCENES) - 1
        hide = '' if last else 'opacity="0"'
        x, y = ag[a]
        css += window(f'q{s}', s, .1, SCENE - .5) + window(f'a{s}', s, 1.65, SCENE - .6) + window(f'g{s}', s, 2.55, SCENE - .6)
        qx = q[0] + (qw / 2 if mobile else 18)
        body += f'<g class="q{s}" {hide}>' + ''.join(
            t(qx, q[1] + 32 + k * 23, l, fs + 1, 'text', 'font-weight="450"', tx) for k, l in enumerate(question)) + '</g>'
        body += (f'<g class="a{s}" {hide}><rect x="{x}" y="{y}" width="{aw}" height="{ah}" rx="{ah / 2}" fill="{c["accent"]}"/>'
                 + t(x + aw / 2, y + ah / 2 + 5.5, AGENTS[a], 15.5, 'ink', 'font-weight="500"', 'middle') + '</g>')
        body += f'<g class="g{s}" {hide}><circle cx="{gx}" cy="{gy}" r="22" fill="{c[col]}"/>{lock(c["bg"] if col == "stop" else c["ink"])}</g>'
        cards = [(f'c{s}', 3.05, SCENE - .5, head, detail, col, hide)]
        if last:  # the change waits for a person first
            cards = [('w', 3.05, 4.15, 'Waiting', ['A person has', 'to approve it'], 'wait', 'opacity="0"'),
                     (f'c{s}', 4.5, SCENE - .5, head, detail, col, '')]
        for cls, t0, t1, hd, dt, cl, hid in cards:
            css += window(cls, s, t0, t1)
            cx = rx + 20
            body += (f'<g class="{cls}" {hid}><rect x="{rx}" y="{ry}" width="{rw}" height="{rh}" rx="14" fill="{c["panel"]}" stroke="{c[cl]}" stroke-width="1.5"/>'
                     + t(cx, ry + 34, hd, 19, cl, 'font-weight="550"')
                     + ''.join(t(cx, ry + 62 + k * 22, l, 16, 'text') for k, l in enumerate(dt)) + '</g>')
            chars += hd + ''.join(dt)
        chars += ''.join(question)
    chars += ''.join(AGENTS) + 'CoordinatorYour access'
    body = (f'<rect x=".75" y=".75" width="{w - 1.5}" height="{h - 1.5}" rx="18" fill="{c["bg"]}"/>' + body)
    svg(f'flow-{theme}{"-mobile" if mobile else ""}.svg', w, h,
        'A question goes to a coordinator, then to one of eight department agents, then through the access of the person asking. '
        'Counts come from the database, blocked records stay blocked, and changes wait for a person to approve them.', chars, css, body)


# ---------- live site cards ----------
def card(name, shots, title, line, theme):
    from PIL import Image
    c = THEMES[theme]
    w, h, bar = 420, 338, 0
    ih = 262
    each, n = 4.5, len(shots)
    T = each * n
    imgs, css = '', ''
    for i, s in enumerate(shots):
        im = Image.open(SHOTS / f'{s}.webp').convert('RGB').resize((840, 525), Image.LANCZOS)
        b = io.BytesIO()
        im.save(b, 'WEBP', quality=80, method=6)
        uri = 'data:image/webp;base64,' + base64.b64encode(b.getvalue()).decode()
        imgs += f'<image class="s s{i}" href="{uri}" width="{w}" height="{ih + .5}" preserveAspectRatio="xMidYMin slice"/>'
        if i:  # later shots fade in on top of the first, one by one, then all clear together
            a, e = i * each / T * 100, (i * each + .8) / T * 100
            css += (f'@keyframes s{i}{{0%,{a:.2f}%{{opacity:0}}{e:.2f}%,{100 - .8 / T * 100:.2f}%{{opacity:1}}100%{{opacity:0}}}}'
                    f'.s{i}{{opacity:0;animation:s{i} {T}s ease-in-out infinite both}}')
    body = (f'<defs><clipPath id="p"><rect width="{w}" height="{h}" rx="16"/></clipPath></defs><g clip-path="url(#p)">'
            f'<rect width="{w}" height="{h}" fill="{c["bg"]}"/>{imgs}<rect y="{ih}" width="{w}" height="{h - ih}" fill="{c["bg"]}"/>'
            f'<text x="20" y="{ih + 32}" font-size="20" font-weight="550" fill="{c["text"]}">{title}</text>'
            f'<text x="20" y="{ih + 56}" font-size="15.5" fill="{c["soft"]}">{line}</text>'
            f'<path d="M{w - 34} {ih + 32}l10-10m-8 0h8v8" fill="none" stroke="{c["accent"]}" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/></g>'
            f'<rect x=".5" y=".5" width="{w - 1}" height="{h - 1}" rx="15.5" fill="none" stroke="{c["line"]}"/>')
    svg(f'{name}-{theme}.svg', w, h, f'{title}. {line}', title + line, css, body)


if __name__ == '__main__':
    OUT.mkdir(exist_ok=True)
    for th in THEMES:
        for m in (False, True):
            hero(th, m)
            flow(th, m)
        card('oyela', ['oyela-1', 'oyela-2', 'oyela-3'], 'Oyela', 'Family assessments with AI written reports', th)
        card('twenty3', ['twenty3-2', 'twenty3-3'], 'TWENTY3', 'A fashion label with a shop and an AI stylist', th)
    for f in sorted(OUT.glob('*.svg')):
        print(f'{f.name:28}{f.stat().st_size // 1024} KB')
