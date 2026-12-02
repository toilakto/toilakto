#!/usr/bin/env python3
"""Generates animated SVG assets for this GitHub profile README.

Edit the CONFIG block with your real info, then run:  python3 build.py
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

TERRA, BURNT, AMBER = "#e07a5f", "#c45a2e", "#e8a55c"
GOLD = "#e8b86a"
W, H = 1200, 460
# ---------------------------------------------------------------------------


def esc(s):
    return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


def hero():
    rng = random.Random(7)
    o = []
    a = o.append
    a(f'<svg width="{W}" height="{H}" viewBox="0 0 {W} {H}" '
      f'xmlns="http://www.w3.org/2000/svg" role="img" '
      f'aria-label="{esc(NAME)} — {esc(SUBTITLE)}">')
    a("""<defs>
  <linearGradient id="bg" x1="0" y1="0" x2="1" y2="1">
    <stop offset="0" stop-color="#1a100c"/><stop offset=".5" stop-color="#2a1a12"/>
    <stop offset="1" stop-color="#1a100c"/>
  </linearGradient>
  <radialGradient id="gCyan"><stop offset="0" stop-color="#e07a5f" stop-opacity=".5"/>
    <stop offset="1" stop-color="#e07a5f" stop-opacity="0"/></radialGradient>
  <radialGradient id="gPurple"><stop offset="0" stop-color="#c45a2e" stop-opacity=".45"/>
    <stop offset="1" stop-color="#c45a2e" stop-opacity="0"/></radialGradient>
  <radialGradient id="gPink"><stop offset="0" stop-color="#e8a55c" stop-opacity=".35"/>
    <stop offset="1" stop-color="#e8a55c" stop-opacity="0"/></radialGradient>
  <linearGradient id="nameGrad" x1="0" y1="0" x2="1" y2="0">
    <stop offset="0" stop-color="#e07a5f"/><stop offset=".33" stop-color="#c45a2e"/>
    <stop offset=".66" stop-color="#e8a55c"/><stop offset="1" stop-color="#e07a5f"/>
    <animate attributeName="x1" values="-1;1" dur="7s" repeatCount="indefinite"/>
    <animate attributeName="x2" values="0;2" dur="7s" repeatCount="indefinite"/>
  </linearGradient>
  <linearGradient id="subGrad" x1="0" y1="0" x2="1" y2="0">
    <stop offset="0" stop-color="#6b5a4e"/><stop offset=".5" stop-color="#faf3ea"/>
    <stop offset="1" stop-color="#6b5a4e"/>
    <animate attributeName="x1" values="-1;1" dur="5s" repeatCount="indefinite"/>
    <animate attributeName="x2" values="0;2" dur="5s" repeatCount="indefinite"/>
  </linearGradient>
  <linearGradient id="lineGrad" x1="0" y1="0" x2="1" y2="0">
    <stop offset="0" stop-color="#e07a5f" stop-opacity="0"/>
    <stop offset=".5" stop-color="#c45a2e"/>
    <stop offset="1" stop-color="#e8a55c" stop-opacity="0"/>
  </linearGradient>
  <linearGradient id="scanGrad" x1="0" y1="0" x2="1" y2="0">
    <stop offset="0" stop-color="#e07a5f" stop-opacity="0"/>
    <stop offset=".5" stop-color="#e07a5f" stop-opacity=".8"/>
    <stop offset="1" stop-color="#e07a5f" stop-opacity="0"/>
  </linearGradient>
  <filter id="softGlow" x="-60%" y="-60%" width="220%" height="220%">
    <feGaussianBlur stdDeviation="3.5" result="b"/>
    <feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge>
  </filter>
  <filter id="bigBlur" x="-80%" y="-80%" width="260%" height="260%">
    <feGaussianBlur stdDeviation="55"/>
  </filter>
  <clipPath id="frame"><rect width="1200" height="460" rx="22"/></clipPath>
  <clipPath id="bandA"><rect x="0" y="190" width="1200" height="24">
    <animate attributeName="y" values="168;252;206;268;184;238;168"
      keyTimes="0;.17;.34;.52;.7;.86;1" dur="3.4s" repeatCount="indefinite"/></rect></clipPath>
  <clipPath id="bandB"><rect x="0" y="200" width="1200" height="14">
    <animate attributeName="y" values="262;176;232;196;256;262"
      keyTimes="0;.2;.42;.63;.82;1" dur="2.7s" repeatCount="indefinite"/></rect></clipPath>
</defs>""")
    a('<g clip-path="url(#frame)">')
    a(f'<rect width="{W}" height="{H}" fill="url(#bg)"/>')
    # aurora blobs
    a('<g filter="url(#bigBlur)">')
    for cx, cy, r, fill, op, dur, vals in [
        (240, 90, 160, "url(#gCyan)", .55, 20, "0 0;90 40;-30 70;0 0"),
        (985, 80, 175, "url(#gPurple)", .5, 24, "0 0;-100 60;40 120;0 0"),
        (640, 480, 170, "url(#gPink)", .35, 26, "0 0;140 -60;-120 -40;0 0"),
    ]:
        a(f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{fill}" opacity="{op}">'
          f'<animateTransform attributeName="transform" type="translate" '
          f'values="{vals}" dur="{dur}s" repeatCount="indefinite"/></circle>')
    a('</g>')
    # starfield
    for _ in range(55):
        x, y = rng.randint(25, 1175), rng.randint(52, 328)
        r = round(rng.uniform(.5, 1.4), 2)
        op = round(rng.uniform(.15, .55), 2)
        c = rng.choice(["#fff8f0", "#f2c4a8", "#f5d3b0"])
        dur = round(rng.uniform(2, 5), 2)
        a(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c}" opacity="{op}">'
          f'<animate attributeName="opacity" values="{op};{min(1, op + .4)};{op}" '
          f'dur="{dur}s" begin="-{dur / 2}s" repeatCount="indefinite"/></circle>')
    # synthwave floor
    a('<g stroke-linecap="round">')
    for xb in range(-240, 1681, 120):
        a(f'<line x1="600" y1="330" x2="{xb}" y2="472" stroke="#d97a3e" '
          f'stroke-width="1" opacity=".26"/>')
    ys, y, k = [], 330.0, 0
    while y < 500:
        ys.append(y)
        k += 1
        y = 330 + 6 * (1.55 ** k)
    for i in range(len(ys) - 1):
        y0, y1 = round(ys[i], 1), round(ys[i + 1], 1)
        a(f'<line x1="0" y1="{y0}" x2="1200" y2="{y0}" stroke="#e07a5f" '
          f'stroke-width="1" opacity=".3">'
          f'<animate attributeName="y1" values="{y0};{y1}" dur="1.8s" '
          f'repeatCount="indefinite"/><animate attributeName="y2" '
          f'values="{y0};{y1}" dur="1.8s" repeatCount="indefinite"/></line>')
    a('</g>')
    a('<line x1="0" y1="330" x2="1200" y2="330" stroke="url(#lineGrad)" '
      'stroke-width="1.5" opacity=".6"/>')
    # floating code glyphs
    glyphs = [(95, 165, "&lt;/&gt;", 7), (1075, 155, "{ }", 8),
              (115, 300, "=&gt;", 9), (1045, 292, "const", 10),
              (175, 415, "git push", 9), (975, 415, "async", 8)]
    for x, y, t, dur in glyphs:
        a(f'<text x="{x}" y="{y}" font-family="monospace" font-size="20" '
          f'fill="#a89080" opacity=".16">{t}'
          f'<animateTransform attributeName="transform" type="translate" '
          f'values="0 0;0 -16;0 0" dur="{dur}s" repeatCount="indefinite"/>'
          f'</text>')
    # scanline
    a('<rect x="200" y="160" width="800" height="2" fill="url(#scanGrad)" opacity=".45">'
      '<animate attributeName="y" values="158;292;158" dur="3s" '
      'repeatCount="indefinite"/></rect>')
    # terminal top bar
    a('<line x1="0" y1="40" x2="1200" y2="40" stroke="#fff8f0" stroke-opacity=".08"/>')
    for cx, c in [(34, "#e07a5f"), (56, "#e8a55c"), (78, "#b58a5a")]:
        a(f'<circle cx="{cx}" cy="20" r="6" fill="{c}"/>')
    a('<text x="600" y="25" text-anchor="middle" font-family="monospace" '
      'font-size="13" fill="#6b5a4e">sabit — zsh</text>')
    a('<circle cx="1063" cy="20" r="4" fill="#e8a55c">'
      '<animate attributeName="opacity" values="1;.25;1" dur="1.6s" '
      'repeatCount="indefinite"/></circle>')
    a('<text x="1076" y="25" font-family="monospace" font-size="12" '
      'fill="#8a7a6e">v1.0.0 · ONLINE</text>')
    # prompt
    a(f'<text x="48" y="94" font-family="monospace" font-size="18">'
      f'<tspan fill="{GOLD}">{esc(PROMPT_USER)}</tspan>'
      f'<tspan fill="#6b5a4e">:~$ </tspan>'
      f'<tspan fill="#f5ebe0">{esc(PROMPT_CMD)}</tspan></text>')
    # glitch name
    name_attrs = (f'x="600" y="236" text-anchor="middle" font-family="\'Segoe UI\','
                  f'Arial,sans-serif" font-size="92" font-weight="800" '
                  f'letter-spacing="14"')
    a(f'<text {name_attrs} fill="#e07a5f" clip-path="url(#bandA)" opacity="0">'
      f'{esc(NAME)}<animate attributeName="opacity" values="0;0;.85;0;.7;0;0" '
      f'keyTimes="0;.12;.14;.16;.5;.52;1" dur="3.4s" '
      f'repeatCount="indefinite"/><animateTransform attributeName="transform" '
      f'type="translate" values="-7 0;-7 0;-3 0;-9 0;-7 0" keyTimes="0;.3;.32;.34;1" '
      f'dur="3.4s" repeatCount="indefinite"/></text>')
    a(f'<text {name_attrs} fill="#e8a55c" clip-path="url(#bandB)" opacity="0">'
      f'{esc(NAME)}<animate attributeName="opacity" values="0;.75;0;0;.8;0;0" '
      f'keyTimes="0;.3;.33;.71;.74;.77;1" dur="2.7s" '
      f'repeatCount="indefinite"/><animateTransform attributeName="transform" '
      f'type="translate" values="7 0;7 0;10 0;4 0;7 0" keyTimes="0;.6;.62;.64;1" '
      f'dur="2.7s" repeatCount="indefinite"/></text>')
    a(f'<text {name_attrs} fill="url(#nameGrad)" filter="url(#softGlow)">'
      f'{esc(NAME)}</text>')
    # subtitle
    a(f'<text x="600" y="290" text-anchor="middle" font-family="\'Segoe UI\','
      f'Arial,sans-serif" font-size="22" font-weight="600" letter-spacing="10" '
      f'fill="url(#subGrad)">{esc(SUBTITLE)}</text>')
    a('<line x1="360" y1="312" x2="840" y2="312" stroke="url(#lineGrad)" '
      'stroke-width="2" stroke-dasharray="480" stroke-dashoffset="480">'
      '<animate attributeName="stroke-dashoffset" from="480" to="0" dur="1.8s" '
      'fill="freeze"/></line>')
    # status chips
    chip_specs = [(300, 268), (600, 250), (900, 300)]
    for (kind, label), (cx, w) in zip(CHIPS, chip_specs):
        x = cx - w / 2
        a(f'<rect x="{x}" y="348" width="{w}" height="42" rx="21" '
          f'fill="#fff8f0" fill-opacity=".04" stroke="#fff8f0" stroke-opacity=".12"/>')
        ix = x + 26
        if kind == "dot":
            a(f'<circle cx="{ix}" cy="369" r="5" fill="#e8a55c">'
              f'<animate attributeName="opacity" values="1;.3;1" dur="1.6s" '
              f'repeatCount="indefinite"/></circle>')
        elif kind == "pin":
            a(f'<circle cx="{ix}" cy="369" r="6" fill="none" stroke="{TERRA}" '
              f'stroke-width="1.6"/><circle cx="{ix}" cy="369" r="2" fill="{TERRA}"/>')
        else:
            a(f'<path d="M{ix} 360 L{ix - 6} 370 L{ix - 1} 370 L{ix - 2} 379 '
              f'L{ix + 6} 367 L{ix + 1} 367 Z" fill="#e8a55c"/>')
        a(f'<text x="{cx + 10}" y="374" text-anchor="middle" font-family="monospace" '
          f'font-size="13" letter-spacing="1" fill="#e8a55c">{esc(label)}</text>')
    a('<text x="600" y="432" text-anchor="middle" font-family="monospace" '
      'font-size="11" letter-spacing="3" fill="#8a7a6e">▼  SCROLL TO EXPLORE'
      '<animate attributeName="opacity" values=".3;.9;.3" dur="2.4s" '
      'repeatCount="indefinite"/></text>')
    # HUD corners
    for d in ["M24 66 V24 H66", "M1134 24 H1176 V66", "M24 394 V436 H66",
              "M1134 436 H1176 V394"]:
        a(f'<path d="{d}" fill="none" stroke="{TERRA}" stroke-width="2" opacity=".45" '
          f'stroke-dasharray="60 240"><animate attributeName="stroke-dashoffset" '
          f'from="300" to="0" dur="6s" repeatCount="indefinite"/></path>')
    a('</g></svg>')
    return "\n".join(o)


def typing():
    """Terminal-style typing rotator: types, holds, deletes each role."""
    FONT, CW = 26, 15.6
    TYPE_STEP, DEL_STEP, HOLD, PAUSE = .085, .045, 1.4, .35
    events = []          # (time, width, clip_x) shared by clip rect + cursor
    role_windows = []    # (start, end) visibility per role
    t = 0.0
    for role in ROLES:
        w = len(role) * CW
        rx = 500 - w / 2 + 14          # left edge of the centered role text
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
    <stop offset="0" stop-color="#e07a5f"/><stop offset="1" stop-color="#d97a3e"/>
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
    a('<text x="26" y="50" font-family="monospace" font-size="26" fill="#e8a55c">$</text>')
    for role, (start, end) in zip(ROLES, role_windows):
        w = len(role) * CW
        x = 500 - w / 2 + 14
        vis = f"0;{start / total:.5f};{end / total:.5f}"
        a(f'<text x="{x:.1f}" y="50" font-family="monospace" font-size="{FONT}" '
          f'fill="url(#typeGrad)" filter="url(#tGlow)" clip-path="url(#typer)" '
          f'opacity="0">{esc(role)}'
          f'<animate attributeName="opacity" values="0;1;0" keyTimes="{vis}" '
          f'calcMode="discrete" dur="{total:.3f}s" repeatCount="indefinite"/></text>')
    xs = ";".join(f"{min(e[2] + e[1] + 8, 952):.1f}" for e in events)
    a(f'<rect x="68" y="22" width="11" height="34" rx="2" fill="#e07a5f" '
      f'filter="url(#tGlow)"><animate attributeName="x" values="{xs}" '
      f'keyTimes="{key_times}" calcMode="discrete" dur="{total:.3f}s" '
      f'repeatCount="indefinite"/><animate attributeName="opacity" values="1;0" '
      f'keyTimes="0;.5" calcMode="discrete" dur=".8s" repeatCount="indefinite"/></rect>')
    a('</svg>')
    return "\n".join(o)


def footer():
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
    <stop offset="0" stop-color="#e07a5f"/><stop offset="1" stop-color="#c45a2e"/>
  </linearGradient>
  <linearGradient id="w2" x1="0" y1="0" x2="1" y2="0">
    <stop offset="0" stop-color="#c45a2e"/><stop offset="1" stop-color="#e8a55c"/>
  </linearGradient>
  <radialGradient id="fGlow"><stop offset="0" stop-color="#c45a2e" stop-opacity=".25"/>
    <stop offset="1" stop-color="#c45a2e" stop-opacity="0"/></radialGradient>
</defs>""")
    a('<rect width="1200" height="160" fill="#1a100c"/>')
    a('<ellipse cx="600" cy="0" rx="520" ry="120" fill="url(#fGlow)"/>')
    for base, amp, fill, op, dur, rev in [
        (80, 26, "url(#w1)", .28, 16, False),
        (98, 22, "url(#w2)", .38, 11, True),
        (120, 16, "url(#w1)", .5, 8, False),
    ]:
        frm, to = ("-600 0", "0 0") if rev else ("0 0", "-600 0")
        a(f'<path d="{wave(base, amp)}" fill="{fill}" opacity="{op}">'
          f'<animateTransform attributeName="transform" type="translate" '
          f'from="{frm}" to="{to}" dur="{dur}s" repeatCount="indefinite"/></path>')
    a(f'<text x="600" y="46" text-anchor="middle" font-family="\'Segoe UI\','
      f'Arial,sans-serif" font-size="20" font-weight="700" letter-spacing="6" '
      f'fill="#f5ebe0">{esc(FOOTER_TITLE)}</text>')
    a(f'<text x="600" y="148" text-anchor="middle" font-family="monospace" '
      f'font-size="13" fill="#a89080">{esc(FOOTER_SUB)}</text>')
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
