#!/usr/bin/env python3
"""Generates animated SVG assets for this GitHub profile README.

Premium anime-dusk profile: layered sunset sky, glowing horizon sun,
parallax sakura petals, twinkling stars, layered silhouettes.
Edit the CONFIG block, then run:
    python3 build.py
"""
import math
import os
import random

# ----------------------------- CONFIG ---------------------------------------
NAME = "Sabit Al Mahi"
SUBTITLE = "APP BUILDER · CREATIVE PRO"
ROLES = [
    "App Developer",
    "Creative Builder",
    "Photo & Video Editor",
    "Problem Solver",
    "Lifelong Learner",
]
CHIPS = [
    ("dot", "OPEN TO OPPORTUNITIES"),
    ("pin", "KHULNA · BANGLADESH"),
    ("bolt", "FULL-STACK · CREATIVE CODE"),
]
FOOTER_TITLE = "THANKS FOR STOPPING BY"
FOOTER_SUB = "© 2026 Sabit Al Mahi  •  designed & built with curiosity"

# Palette — warm anime dusk (matches the profile photo)
ROSE, TERRA, AMBER = "#f4887a", "#e07a5f", "#f0a868"
DEEP, GOLD, CREAM = "#b34a3d", "#f7d9b8", "#fff3ea"
W, H = 1100, 420
# ---------------------------------------------------------------------------


def esc(s):
    return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


def petal(cx, cy, s, rot, dur, delay, fill, blur=None, opacity=None):
    """A sakura petal drifting down + swaying + spinning."""
    blur_attr = f' filter="url(#{blur})"' if blur else ""
    op_attr = f' opacity="{opacity}"' if opacity is not None else ""
    dx, dy = 18 * s, 130 * s
    return (
        f'<g{op_attr} transform="translate({cx} {cy})">'
        f'<path d="M0 {-14*s} C{11*s} {-10*s} {11*s} {8*s} 0 {14*s} '
        f'C{-11*s} {8*s} {-11*s} {-10*s} 0 {-14*s} Z" fill="{fill}"{blur_attr}>'
        f'<animateTransform attributeName="transform" type="translate" '
        f'values="0 0; {dx} {dy}; {-2*dx} {2*dy}; 0 {3*dy}" dur="{dur}s" '
        f'begin="{delay}s" repeatCount="indefinite"/>'
        f'<animateTransform attributeName="transform" type="rotate" '
        f'values="{rot}; {rot + 320}" dur="{dur * .8:.1f}s" begin="{delay}s" '
        f'repeatCount="indefinite" additive="sum"/></path></g>'
    )


def sparkle(cx, cy, s, dur, delay, fill):
    """A four-point twinkling sparkle."""
    d = 12 * s
    return (
        f'<g transform="translate({cx} {cy})">'
        f'<path d="M0 {-d} L{2.6*s} {-2.6*s} L{d} 0 L{2.6*s} {2.6*s} L0 {d} '
        f'L{-2.6*s} {2.6*s} L{-d} 0 L{-2.6*s} {-2.6*s} Z" fill="{fill}" opacity="0">'
        f'<animate attributeName="opacity" values="0;.95;0" dur="{dur}s" '
        f'begin="{delay}s" repeatCount="indefinite"/>'
        f'<animateTransform attributeName="transform" type="scale" '
        f'values=".4;1;.4" dur="{dur}s" begin="{delay}s" repeatCount="indefinite" '
        f'additive="sum"/></path></g>'
    )


def hero():
    rng = random.Random(7)
    o = []
    a = o.append
    a(f'<svg width="{W}" height="{H}" viewBox="0 0 {W} {H}" '
      f'xmlns="http://www.w3.org/2000/svg" role="img" '
      f'aria-label="{esc(NAME)} — {esc(SUBTITLE)}">')
    a("""<defs>
  <linearGradient id="sky" x1="0" y1="0" x2="0" y2="1">
    <stop offset="0" stop-color="#5a1f18"/><stop offset=".28" stop-color="#a83a2e"/>
    <stop offset=".55" stop-color="#e07a5f"/><stop offset=".8" stop-color="#f0a868"/>
    <stop offset="1" stop-color="#fbd9b8"/>
  </linearGradient>
  <radialGradient id="sun"><stop offset="0" stop-color="#fff6ef" stop-opacity="1"/>
    <stop offset=".4" stop-color="#ffe0b8" stop-opacity=".9"/>
    <stop offset="1" stop-color="#f4887a" stop-opacity="0"/></radialGradient>
  <radialGradient id="halo"><stop offset="0" stop-color="#ffd9b0" stop-opacity=".5"/>
    <stop offset="1" stop-color="#f4887a" stop-opacity="0"/></radialGradient>
  <linearGradient id="nameGrad" x1="0" y1="0" x2="1" y2="0">
    <stop offset="0" stop-color="#fff3ea"/><stop offset=".5" stop-color="#ffd9b0"/>
    <stop offset="1" stop-color="#fff3ea"/>
    <animate attributeName="x1" values="-1;1" dur="6s" repeatCount="indefinite"/>
    <animate attributeName="x2" values="0;2" dur="6s" repeatCount="indefinite"/>
  </linearGradient>
  <linearGradient id="subGrad" x1="0" y1="0" x2="1" y2="0">
    <stop offset="0" stop-color="#ffd9b0"/><stop offset=".5" stop-color="#fff3ea"/>
    <stop offset="1" stop-color="#ffd9b0"/>
    <animate attributeName="x1" values="-1;1" dur="5s" repeatCount="indefinite"/>
    <animate attributeName="x2" values="0;2" dur="5s" repeatCount="indefinite"/>
  </linearGradient>
  <linearGradient id="lineGrad" x1="0" y1="0" x2="1" y2="0">
    <stop offset="0" stop-color="#ffd9b0" stop-opacity="0"/>
    <stop offset=".5" stop-color="#fff3ea"/>
    <stop offset="1" stop-color="#ffd9b0" stop-opacity="0"/>
  </linearGradient>
  <filter id="softGlow" x="-60%" y="-60%" width="220%" height="220%">
    <feGaussianBlur stdDeviation="3.5"/><feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge>
  </filter>
  <filter id="bigBlur" x="-80%" y="-80%" width="260%" height="260%"><feGaussianBlur stdDeviation="30"/></filter>
  <filter id="farBlur" x="-80%" y="-80%" width="260%" height="260%"><feGaussianBlur stdDeviation="6"/></filter>
  <filter id="nearBlur" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="1.2"/></filter>
  <clipPath id="frame"><rect width="1100" height="420" rx="22"/></clipPath>
</defs>""")
    a('<g clip-path="url(#frame)">')
    a(f'<rect width="{W}" height="{H}" fill="url(#sky)"/>')
    # twinkling stars
    for cx, cy, r, dur, dly in [(120,60,1.4,3,0),(260,40,1,2.5,.4),(430,70,1.2,3.5,.8),
                                (680,45,1,2.8,1.2),(840,65,1.4,3.2,1.6),(970,40,1.1,2.6,2)]:
        a(f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{CREAM}">'
          f'<animate attributeName="opacity" values=".2;1;.2" dur="{dur}s" '
          f'begin="-{dly}s" repeatCount="indefinite"/></circle>')
    # glowing horizon sun
    a('<circle cx="550" cy="300" r="240" fill="url(#halo)" filter="url(#bigBlur)">'
      '<animate attributeName="r" values="225;255;225" dur="6s" repeatCount="indefinite"/>'
      '<animate attributeName="opacity" values=".5;.8;.5" dur="6s" repeatCount="indefinite"/></circle>')
    a('<circle cx="550" cy="300" r="95" fill="url(#sun)">'
      '<animate attributeName="r" values="90;104;90" dur="6s" repeatCount="indefinite"/></circle>')
    a('<circle cx="550" cy="300" r="62" fill="#fff6ef" opacity=".85" filter="url(#softGlow)">'
      '<animate attributeName="opacity" values=".7;.95;.7" dur="6s" repeatCount="indefinite"/></circle>')
    # layered silhouettes
    a('<path d="M0 330 L120 270 L210 310 L330 255 L460 305 L580 250 L720 300 '
      'L860 255 L990 305 L1100 280 L1100 420 L0 420Z" fill="#5a1f18" opacity=".55" filter="url(#farBlur)"/>')
    a('<path d="M0 350 Q200 315 420 345 T840 340 T1100 350 L1100 420 L0 420Z" fill="#7a2820" opacity=".7"/>')
    a('<path d="M0 380 Q250 350 520 378 T1100 372 L1100 420 L0 420Z" fill="#8a3528" opacity=".85"/>')
    a('<path d="M0 400 Q300 378 600 398 T1100 392 L1100 420 L0 420Z" fill="#3a120c"/>')
    # sakura — 3 depth layers for parallax depth
    # far layer (small, blurred, dim)
    for cx, cy, s, rot, dur, dly, c in [(140,0,.6,0,16,0,"#f8b3a4"),(420,10,.5,0,18,2,"#ffd9c4"),
                                         (800,0,.6,20,17,4,"#f8b3a4")]:
        a(petal(cx, cy, s, rot, dur, dly, c, blur="farBlur", opacity=".5"))
    # mid layer
    for cx, cy, s, rot, dur, dly, c in [(250,0,.8,0,13,0,"#f4887a"),(640,-10,.8,30,14,3,"#fff0e8"),
                                         (920,10,.7,0,12,5,"#f0a868")]:
        a(petal(cx, cy, s, rot, dur, dly, c, opacity=".7"))
    # near layer (large, sharp, bright)
    for cx, cy, s, rot, dur, dly, c in [(80,20,1,0,10,0,"#fff0e8"),(1000,30,1,20,11,4,"#f4887a")]:
        a(petal(cx, cy, s, rot, dur, dly, c, blur="nearBlur", opacity=".95"))
    # name with dark outline
    name_attrs = (f'x="550" y="180" text-anchor="middle" font-family="\'Segoe UI\','
                  f'Arial,sans-serif" font-size="88" font-weight="900" '
                  f'letter-spacing="10" stroke="#3a120c" stroke-width="4" '
                  f'paint-order="stroke"')
    a(f'<text {name_attrs} fill="url(#nameGrad)" filter="url(#softGlow)">'
      f'{esc(NAME)}'
      f'<animateTransform attributeName="transform" type="translate" '
      f'values="0 0;0 -7;0 0" dur="5s" repeatCount="indefinite"/></text>')
    a(f'<text x="550" y="214" text-anchor="middle" font-family="\'Segoe UI\','
      f'Arial,sans-serif" font-size="19" font-weight="700" letter-spacing="8" '
      f'stroke="#3a120c" stroke-width="2" paint-order="stroke" '
      f'fill="url(#subGrad)">{esc(SUBTITLE)}'
      f'<animateTransform attributeName="transform" type="translate" '
      f'values="0 0;0 -4;0 0" dur="4s" repeatCount="indefinite"/></text>')
    a('<line x1="430" y1="240" x2="670" y2="240" stroke="url(#lineGrad)" '
      'stroke-width="1.5" stroke-dasharray="240" stroke-dashoffset="240">'
      '<animate attributeName="stroke-dashoffset" from="240" to="0" dur="2s" fill="freeze"/></line>')
    # status chips
    chip_specs = [(280, 230), (550, 210), (820, 250)]
    for (kind, label), (cx, w) in zip(CHIPS, chip_specs):
        x = cx - w / 2
        a(f'<rect x="{x}" y="280" width="{w}" height="38" rx="19" '
          f'fill="#3a120c" fill-opacity=".82" stroke="{CREAM}" stroke-opacity=".4"/>')
        ix = x + 24
        if kind == "dot":
            a(f'<circle cx="{ix}" cy="299" r="5" fill="{AMBER}">'
              f'<animate attributeName="opacity" values="1;.3;1" dur="1.6s" repeatCount="indefinite"/></circle>')
        elif kind == "pin":
            a(f'<circle cx="{ix}" cy="299" r="6" fill="none" stroke="{ROSE}" stroke-width="1.6"/>'
              f'<circle cx="{ix}" cy="299" r="2" fill="{ROSE}"/>')
        else:
            a(f'<path d="M{ix} 290 L{ix - 6} 300 L{ix - 1} 300 L{ix - 2} 309 '
              f'L{ix + 6} 297 L{ix + 1} 297 Z" fill="{AMBER}"/>')
        a(f'<text x="{cx + 8}" y="304" text-anchor="middle" font-family="monospace" '
          f'font-size="12" letter-spacing="1" fill="{CREAM}">{esc(label)}</text>')
    a('</g></svg>')
    return "\n".join(o)


def typing():
    """Typing rotator on a dusk-themed translucent card."""
    FONT, CW = 26, 15.6
    TYPE_STEP, DEL_STEP, HOLD, PAUSE = .085, .045, 1.4, .35
    events = []
    role_windows = []
    t = 0.0
    for role in ROLES:
        w = len(role) * CW
        rx = 500 - w / 2 + 14
        clip_x = rx - 6
        start = t
        for i in range(len(role) + 1):
            events.append((t, i * CW, clip_x))
            t += TYPE_STEP
        events.append((t, w, clip_x))
        t += HOLD
        for i in range(len(role), -1, -1):
            events.append((t, i * CW, clip_x))
            t += DEL_STEP
        role_windows.append((start, t))
        t += PAUSE
    total = t
    key_times = ";".join(f"{e[0] / total:.5f}" for e in events)
    widths = ";".join(f"{e[1]:.1f}" for e in events)
    clip_xs = ";".join(f"{e[2]:.1f}" for e in events)

    o = []
    a = o.append
    a('<svg width="1000" height="80" viewBox="0 0 1000 80" '
      'xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Typing roles">')
    a("""<defs>
  <linearGradient id="typeGrad" x1="0" y1="0" x2="1" y2="0">
    <stop offset="0" stop-color="#fff3ea"/><stop offset="1" stop-color="#ffd9b0"/>
  </linearGradient>
  <filter id="tGlow" x="-40%" y="-60%" width="180%" height="220%">
    <feGaussianBlur stdDeviation="2.2" result="b"/>
    <feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge>
  </filter>
  <clipPath id="typer"><rect x="60" y="16" width="0" height="46">
    <animate attributeName="x" values="__X__" keyTimes="__K__"
      calcMode="discrete" dur="__DUR__s" repeatCount="indefinite"/>
    <animate attributeName="width" values="__W__" keyTimes="__K__"
      calcMode="discrete" dur="__DUR__s" repeatCount="indefinite"/>
  </rect></clipPath>
</defs>""".replace("__W__", widths).replace("__X__", clip_xs)
       .replace("__K__", key_times).replace("__DUR__", f"{total:.3f}"))
    a('<rect x="14" y="14" width="972" height="54" rx="27" fill="#3a120c" fill-opacity=".55" '
      'stroke="#ffd9b0" stroke-opacity=".4"/>')
    a('<text x="26" y="50" font-family="monospace" font-size="26" fill="#ffd9b0">$</text>')
    for role, (start, end) in zip(ROLES, role_windows):
        w = len(role) * CW
        x = 500 - w / 2 + 14
        vis = f"0;{start / total:.5f};{end / total:.5f}"
        a(f'<text x="{x:.1f}" y="50" font-family="monospace" font-size="{FONT}" '
          f'fill="url(#typeGrad)" stroke="#3a120c" stroke-width="2.2" '
          f'paint-order="stroke" filter="url(#tGlow)" clip-path="url(#typer)" '
          f'opacity="0">{esc(role)}'
          f'<animate attributeName="opacity" values="0;1;0" keyTimes="{vis}" '
          f'calcMode="discrete" dur="{total:.3f}s" repeatCount="indefinite"/></text>')
    xs = ";".join(f"{min(e[2] + e[1] + 8, 952):.1f}" for e in events)
    a(f'<rect x="68" y="22" width="11" height="34" rx="2" fill="#ffd9b0" '
      f'filter="url(#tGlow)"><animate attributeName="x" values="{xs}" '
      f'keyTimes="{key_times}" calcMode="discrete" dur="{total:.3f}s" '
      f'repeatCount="indefinite"/><animate attributeName="opacity" values="1;0" '
      f'keyTimes="0;.5" calcMode="discrete" dur=".8s" repeatCount="indefinite"/></rect>')
    a('</svg>')
    return "\n".join(o)


def footer():
    """Dusk footer: warm rolling waves with drifting petals."""
    def wave(base, amp, period=600, width=2400):
        d = f"M0 {base} Q{period / 4} {base - amp} {period / 2} {base}"
        x = period / 2
        while x < width:
            d += f" T{x + period / 2} {base}"
            x += period / 2
        return d + f" L{width} 160 L0 160 Z"

    o = []
    a = o.append
    a('<svg width="1200" height="160" viewBox="0 0 1200 160" '
      'xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Footer">')
    a("""<defs>
  <linearGradient id="w1" x1="0" y1="0" x2="1" y2="0">
    <stop offset="0" stop-color="#f4887a"/><stop offset="1" stop-color="#f0a868"/>
  </linearGradient>
  <linearGradient id="w2" x1="0" y1="0" x2="1" y2="0">
    <stop offset="0" stop-color="#f0a868"/><stop offset="1" stop-color="#b34a3d"/>
  </linearGradient>
  <radialGradient id="fGlow"><stop offset="0" stop-color="#ffd9b0" stop-opacity=".3"/>
    <stop offset="1" stop-color="#f4887a" stop-opacity="0"/></radialGradient>
</defs>""")
    a('<rect width="1200" height="160" fill="#3a120c"/>')
    a('<ellipse cx="600" cy="0" rx="520" ry="120" fill="url(#fGlow)"/>')
    for base, amp, fill, op, dur, rev in [
        (80, 26, "url(#w1)", .6, 16, False),
        (98, 22, "url(#w2)", .75, 11, True),
        (120, 16, "url(#w1)", .9, 8, False),
    ]:
        frm, to = ("-600 0", "0 0") if rev else ("0 0", "-600 0")
        a(f'<path d="{wave(base, amp)}" fill="{fill}" opacity="{op}">'
          f'<animateTransform attributeName="transform" type="translate" '
          f'from="{frm}" to="{to}" dur="{dur}s" repeatCount="indefinite"/></path>')
    for i in range(12):
        x = (i * 113) % 1180 + 10
        a(petal(x, -20, .8, i * 30, 11 + i % 5, (i * 1.3) % 10, "#fff0e8", opacity=".8"))
    a(f'<text x="600" y="46" text-anchor="middle" font-family="\'Segoe UI\','
      f'Arial,sans-serif" font-size="20" font-weight="700" letter-spacing="6" '
      f'fill="#fff3ea">{esc(FOOTER_TITLE)}</text>')
    a(f'<text x="600" y="148" text-anchor="middle" font-family="monospace" '
      f'font-size="13" fill="#ffd9b0">{esc(FOOTER_SUB)}</text>')
    a('</svg>')
    return "\n".join(o)


def main():
    os.makedirs("assets", exist_ok=True)
    for name, svg in [("hero", hero()), ("typing", typing()),
                      ("footer", footer())]:
        path = os.path.join("assets", f"{name}.svg")
        with open(path, "w", encoding="utf-8") as f:
            f.write(svg)
        print(f"wrote {path} ({len(svg):,} bytes)")


if __name__ == "__main__":
    main()
