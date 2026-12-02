#!/usr/bin/env python3
"""Generates animated SVG assets for this GitHub profile README.

Anime-style animated profile: luminous dusk sky, drifting sakura petals,
twinkling sparkles and soft glows. Edit the CONFIG block, then run:
    python3 build.py
"""
import math
import os
import random

# ----------------------------- CONFIG ---------------------------------------
NAME = "Sabit Al Mahi"
SUBTITLE = "APP BUILDER · CREATIVE PRO"
PROMPT_USER = "sabit@almahi"
PROMPT_CMD = "./hello_world.sh --amazement"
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

# Anime palette — pulled from the profile photo: warm red / terracotta / rose
ROSE, TERRA, AMBER = "#f4887a", "#e07a5f", "#f0a868"
DEEP, GOLD, CREAM = "#b34a3d", "#f7d9b8", "#fff3ea"
SKY_TOP, SKY_MID, SKY_LOW = "#fbe3d8", "#f5b79c", "#e87a6a"
W, H = 1200, 460
# ---------------------------------------------------------------------------


def esc(s):
    return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


def petal(cx, cy, s, rot, dur, delay, fill):
    """A sakura petal drifting down + swaying + spinning."""
    dx = 18 * s
    dy = 130 * s
    return (
        f'<g transform="translate({cx} {cy})">'
        f'<path d="M0 {-14*s} C{11*s} {-10*s} {11*s} {8*s} 0 {14*s} '
        f'C{-11*s} {8*s} {-11*s} {-10*s} 0 {-14*s} Z" fill="{fill}" opacity=".82">'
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
    <stop offset="0" stop-color="#fbe3d8"/><stop offset=".35" stop-color="#f5b79c"/>
    <stop offset=".7" stop-color="#e87a6a"/><stop offset="1" stop-color="#b34a3d"/>
  </linearGradient>
  <radialGradient id="sun"><stop offset="0" stop-color="#fff3ea" stop-opacity=".95"/>
    <stop offset=".4" stop-color="#f7d9b8" stop-opacity=".7"/>
    <stop offset="1" stop-color="#f0a868" stop-opacity="0"/></radialGradient>
  <radialGradient id="glowWarm"><stop offset="0" stop-color="#f4887a" stop-opacity=".45"/>
    <stop offset="1" stop-color="#f4887a" stop-opacity="0"/></radialGradient>
  <linearGradient id="nameGrad" x1="0" y1="0" x2="1" y2="0">
    <stop offset="0" stop-color="#fff3ea"/><stop offset=".33" stop-color="#f4887a"/>
    <stop offset=".66" stop-color="#f0a868"/><stop offset="1" stop-color="#fff3ea"/>
    <animate attributeName="x1" values="-1;1" dur="7s" repeatCount="indefinite"/>
    <animate attributeName="x2" values="0;2" dur="7s" repeatCount="indefinite"/>
  </linearGradient>
  <linearGradient id="subGrad" x1="0" y1="0" x2="1" y2="0">
    <stop offset="0" stop-color="#b34a3d"/><stop offset=".5" stop-color="#fff3ea"/>
    <stop offset="1" stop-color="#b34a3d"/>
    <animate attributeName="x1" values="-1;1" dur="5s" repeatCount="indefinite"/>
    <animate attributeName="x2" values="0;2" dur="5s" repeatCount="indefinite"/>
  </linearGradient>
  <linearGradient id="lineGrad" x1="0" y1="0" x2="1" y2="0">
    <stop offset="0" stop-color="#f4887a" stop-opacity="0"/>
    <stop offset=".5" stop-color="#fff3ea"/>
    <stop offset="1" stop-color="#f0a868" stop-opacity="0"/>
  </linearGradient>
  <filter id="softGlow" x="-60%" y="-60%" width="220%" height="220%">
    <feGaussianBlur stdDeviation="3.5" result="b"/>
    <feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge>
  </filter>
  <filter id="bigBlur" x="-80%" y="-80%" width="260%" height="260%">
    <feGaussianBlur stdDeviation="48"/>
  </filter>
  <clipPath id="frame"><rect width="1200" height="460" rx="22"/></clipPath>
</defs>""")
    a('<g clip-path="url(#frame)">')
    # sky
    a(f'<rect width="{W}" height="{H}" fill="url(#sky)"/>')
    # sun glow with pulsing halo
    a('<circle cx="600" cy="210" r="260" fill="url(#sun)">'
      '<animate attributeName="r" values="245;275;245" dur="5s" '
      'repeatCount="indefinite"/></circle>')
    a('<circle cx="600" cy="210" r="120" fill="#fff3ea" opacity=".55" filter="url(#bigBlur)">'
      '<animate attributeName="r" values="110;132;110" dur="5s" '
      'repeatCount="indefinite"/><animate attributeName="opacity" '
      'values=".5;.7;.5" dur="5s" repeatCount="indefinite"/></circle>')
    # rotating sun rays
    a('<g transform="translate(600 210)" opacity=".22">')
    for ang in range(0, 360, 18):
        a(f'<line x1="0" y1="-150" x2="0" y2="-300" stroke="#fff3ea" '
          f'stroke-width="3" stroke-linecap="round" transform="rotate({ang})"/>')
    a('<animateTransform attributeName="transform" type="rotate" '
      'from="0" to="360" dur="60s" repeatCount="indefinite"/></g>')
    # soft warm blobs
    a('<g filter="url(#bigBlur)">')
    a('<circle cx="220" cy="120" r="150" fill="url(#glowWarm)" opacity=".5"/>')
    a('<circle cx="990" cy="150" r="170" fill="url(#glowWarm)" opacity=".45"/>')
    a('<circle cx="620" cy="430" r="190" fill="url(#glowWarm)" opacity=".35"/>')
    a('</g>')
    # sparkle field
    for _ in range(42):
        x, y = rng.randint(30, 1170), rng.randint(40, 300)
        s = round(rng.uniform(.5, 1.8), 2)
        dur = round(rng.uniform(2, 5), 2)
        dly = round(rng.uniform(0, 4), 2)
        c = rng.choice(["#fff3ea", "#f7d9b8", "#ffffff", "#ffd9c4"])
        a(sparkle(x, y, s, dur, dly, c))
    # sakura petals
    for _ in range(40):
        x, y = rng.randint(0, 1200), rng.randint(-60, 120)
        s = round(rng.uniform(.5, 1.4), 2)
        rot = rng.randint(-40, 40)
        dur = round(rng.uniform(8, 15), 1)
        dly = round(rng.uniform(0, 14), 1)
        c = rng.choice(["#f8b3a4", "#f4887a", "#fff0e8", "#f0a868", "#ffd9c4"])
        a(petal(x, y, s, rot, dur, dly, c))
    # distant skyline silhouette (soft anime city)
    a('<g opacity=".5" fill="#b34a3d">')
    bx = 0
    while bx < 1200:
        bw = rng.randint(40, 90)
        bh = rng.randint(60, 150)
        a(f'<rect x="{bx}" y="{360 - bh}" width="{bw}" height="{bh + 100}" rx="3"/>')
        bx += bw + rng.randint(8, 22)
    a('</g>')
    # foreground hill
    a('<path d="M0 400 Q300 330 600 372 T1200 360 L1200 460 L0 460 Z" fill="#b34a3d" opacity=".85"/>')
    a('<path d="M0 430 Q300 380 600 410 T1200 400 L1200 460 L0 460 Z" fill="#8a3528" opacity=".9"/>')
    # glow behind name — pulsing halo
    a('<circle cx="600" cy="210" r="150" fill="#fff3ea" opacity=".4" filter="url(#bigBlur)">'
      '<animate attributeName="r" values="140;165;140" dur="4.5s" '
      'repeatCount="indefinite"/><animate attributeName="opacity" '
      'values=".3;.5;.3" dur="4.5s" repeatCount="indefinite"/></circle>')
    # floating code glyphs (soft, airy)
    glyphs = [(95, 150, "&lt;/&gt;", 7), (1075, 140, "{ }", 8),
              (115, 340, "=&gt;", 9), (1045, 330, "const", 10),
              (175, 415, "git push", 9), (975, 415, "async", 8)]
    for x, y, t, dur in glyphs:
        a(f'<text x="{x}" y="{y}" font-family="monospace" font-size="20" '
          f'fill="#fff3ea" opacity=".18">{t}'
          f'<animateTransform attributeName="transform" type="translate" '
          f'values="0 0;0 -16;0 0" dur="{dur}s" repeatCount="indefinite"/>'
          f'</text>')
    # prompt — readable on the bright sky
    a(f'<text x="48" y="94" font-family="monospace" font-size="18" '
      f'stroke="#8a3528" stroke-width="2.4" paint-order="stroke">'
      f'<tspan fill="{GOLD}">{esc(PROMPT_USER)}</tspan>'
      f'<tspan fill="#8a3528">:~$ </tspan>'
      f'<tspan fill="{CREAM}">{esc(PROMPT_CMD)}</tspan></text>')
    # main name — dark outline behind bright fill so it never blends,
    # plus a gentle floating motion and pulsing glow
    name_attrs = (f'x="600" y="244" text-anchor="middle" font-family="\'Segoe UI\','
                  f'Arial,sans-serif" font-size="94" font-weight="800" '
                  f'letter-spacing="14" stroke="#8a3528" stroke-width="3.2" '
                  f'paint-order="stroke"')
    a(f'<text {name_attrs} fill="url(#nameGrad)" filter="url(#softGlow)">'
      f'{esc(NAME)}'
      f'<animateTransform attributeName="transform" type="translate" '
      f'values="0 0;0 -7;0 0" dur="4.5s" repeatCount="indefinite"/>'
      f'</text>')
    # subtitle — dark outline for contrast, gentle float
    a(f'<text x="600" y="298" text-anchor="middle" font-family="\'Segoe UI\','
      f'Arial,sans-serif" font-size="22" font-weight="700" letter-spacing="10" '
      f'stroke="#8a3528" stroke-width="1.4" paint-order="stroke" '
      f'fill="url(#subGrad)">{esc(SUBTITLE)}'
      f'<animateTransform attributeName="transform" type="translate" '
      f'values="0 0;0 -4;0 0" dur="3.8s" repeatCount="indefinite"/></text>')
    a('<line x1="360" y1="320" x2="840" y2="320" stroke="url(#lineGrad)" '
      'stroke-width="2" stroke-dasharray="480" stroke-dashoffset="480">'
      '<animate attributeName="stroke-dashoffset" from="480" to="0" dur="1.8s" '
      'fill="freeze"/></line>')
    # status chips
    chip_specs = [(300, 268), (600, 250), (900, 300)]
    for (kind, label), (cx, w) in zip(CHIPS, chip_specs):
        x = cx - w / 2
        a(f'<rect x="{x}" y="354" width="{w}" height="42" rx="21" '
          f'fill="#8a3528" fill-opacity=".92" stroke="#fff3ea" stroke-opacity=".5"/>')
        ix = x + 26
        if kind == "dot":
            a(f'<circle cx="{ix}" cy="375" r="5" fill="{AMBER}">'
              f'<animate attributeName="opacity" values="1;.3;1" dur="1.6s" '
              f'repeatCount="indefinite"/></circle>')
        elif kind == "pin":
            a(f'<circle cx="{ix}" cy="375" r="6" fill="none" stroke="{ROSE}" '
              f'stroke-width="1.6"/><circle cx="{ix}" cy="375" r="2" fill="{ROSE}"/>')
        else:
            a(f'<path d="M{ix} 366 L{ix - 6} 376 L{ix - 1} 376 L{ix - 2} 385 '
              f'L{ix + 6} 373 L{ix + 1} 373 Z" fill="{AMBER}"/>')
        a(f'<text x="{cx + 10}" y="379" text-anchor="middle" font-family="monospace" '
          f'font-size="13" letter-spacing="1" fill="#fff3ea" '
          f'stroke="#5a2418" stroke-width="1.2" paint-order="stroke">'
          f'{esc(label)}</text>')
    a('<text x="600" y="432" text-anchor="middle" font-family="monospace" '
      'font-size="11" letter-spacing="3" fill="#fff3ea" opacity=".7">▼  SCROLL TO EXPLORE'
      '<animate attributeName="opacity" values=".4;.95;.4" dur="2.4s" '
      'repeatCount="indefinite"/></text>')
    a('</g></svg>')
    return "\n".join(o)


def typing():
    """Anime-style typing rotator on a soft translucent card."""
    FONT, CW = 26, 15.6
    TYPE_STEP, DEL_STEP, HOLD, PAUSE = .085, .045, 1.4, .35
    events = []          # (time, width, clip_x) shared by clip rect + cursor
    role_windows = []    # (start, end) visibility per role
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
    <stop offset="0" stop-color="#f4887a"/><stop offset="1" stop-color="#f0a868"/>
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
    a('<rect x="14" y="14" width="972" height="54" rx="27" fill="#fff3ea" '
      'fill-opacity=".2" stroke="#fff3ea" stroke-opacity=".45"/>')
    a('<text x="26" y="50" font-family="monospace" font-size="26" fill="#f4887a">$</text>')
    for role, (start, end) in zip(ROLES, role_windows):
        w = len(role) * CW
        x = 500 - w / 2 + 14
        vis = f"0;{start / total:.5f};{end / total:.5f}"
        a(f'<text x="{x:.1f}" y="50" font-family="monospace" font-size="{FONT}" '
          f'fill="url(#typeGrad)" stroke="#8a3528" stroke-width="2.2" '
          f'paint-order="stroke" filter="url(#tGlow)" clip-path="url(#typer)" '
          f'opacity="0">{esc(role)}'
          f'<animate attributeName="opacity" values="0;1;0" keyTimes="{vis}" '
          f'calcMode="discrete" dur="{total:.3f}s" repeatCount="indefinite"/></text>')
    xs = ";".join(f"{min(e[2] + e[1] + 8, 952):.1f}" for e in events)
    a(f'<rect x="68" y="22" width="11" height="34" rx="2" fill="#f4887a" '
      f'filter="url(#tGlow)"><animate attributeName="x" values="{xs}" '
      f'keyTimes="{key_times}" calcMode="discrete" dur="{total:.3f}s" '
      f'repeatCount="indefinite"/><animate attributeName="opacity" values="1;0" '
      f'keyTimes="0;.5" calcMode="discrete" dur=".8s" repeatCount="indefinite"/></rect>')
    a('</svg>')
    return "\n".join(o)


def footer():
    """Anime footer: layered warm waves with drifting petals."""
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
  <radialGradient id="fGlow"><stop offset="0" stop-color="#f4887a" stop-opacity=".25"/>
    <stop offset="1" stop-color="#f4887a" stop-opacity="0"/></radialGradient>
</defs>""")
    a('<rect width="1200" height="160" fill="#b34a3d"/>')
    a('<ellipse cx="600" cy="0" rx="520" ry="120" fill="url(#fGlow)"/>')
    for base, amp, fill, op, dur, rev in [
        (80, 26, "url(#w1)", .55, 16, False),
        (98, 22, "url(#w2)", .65, 11, True),
        (120, 16, "url(#w1)", .8, 8, False),
    ]:
        frm, to = ("-600 0", "0 0") if rev else ("0 0", "-600 0")
        a(f'<path d="{wave(base, amp)}" fill="{fill}" opacity="{op}">'
          f'<animateTransform attributeName="transform" type="translate" '
          f'from="{frm}" to="{to}" dur="{dur}s" repeatCount="indefinite"/></path>')
    # drifting petals across footer
    for i in range(12):
        x = (i * 113) % 1180 + 10
        a(petal(x, -20, .8, i * 30, 11 + i % 5, (i * 1.3) % 10, "#fff0e8"))
    a(f'<text x="600" y="46" text-anchor="middle" font-family="\'Segoe UI\','
      f'Arial,sans-serif" font-size="20" font-weight="700" letter-spacing="6" '
      f'fill="#fff3ea">{esc(FOOTER_TITLE)}</text>')
    a(f'<text x="600" y="148" text-anchor="middle" font-family="monospace" '
      f'font-size="13" fill="#fff3ea" opacity=".8">{esc(FOOTER_SUB)}</text>')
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
