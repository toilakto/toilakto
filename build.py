#!/usr/bin/env python3
"""Generate the profile's portrait-led SVG identity.

Edit the CONFIG section or replace assets/anime-avatar.jpg, then run
`python3 build.py`. The generator uses only Python's standard library; animation
is native SVG/SMIL so the assets work directly in GitHub README images.
"""
from base64 import b64encode
from html import escape
from pathlib import Path

ROOT = Path(__file__).resolve().parent
ASSETS = ROOT / "assets"
AVATAR_PATH = ASSETS / "anime-avatar.jpg"

# ----------------------------- CONFIG ---------------------------------------
NAME = "Sabit Al Mahi"
ROLES = [
    "App Builder",
    "Creative Builder",
    "Photo & Video Editor",
    "Problem Solver",
    "Lifelong Learner",
]

# Ink, warm paper, and a quiet copper accent.
BG = "#111518"
BG_LIGHT = "#1a2022"
PAPER = "#f1eee8"
MUTED = "#abb1af"
ACCENT = "#c89a73"
GREEN = "#9ab6a3"
BORDER = "#3a4243"
W, H = 1200, 520
# ---------------------------------------------------------------------------


def xml(value):
    """Escape text before inserting it into SVG/XML."""
    return escape(str(value), quote=True)


def hero():
    """Build an editorial hero around the uploaded portrait."""
    if not AVATAR_PATH.is_file():
        raise FileNotFoundError(
            f"Missing profile portrait: {AVATAR_PATH}. "
            "Add assets/anime-avatar.jpg, then run python3 build.py."
        )
    avatar = "data:image/jpeg;base64," + b64encode(AVATAR_PATH.read_bytes()).decode("ascii")
    out = []
    a = out.append
    a(f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}"
  viewBox="0 0 {W} {H}" role="img" aria-labelledby="title desc">
  <title id="title">{xml(NAME)} — app builder and creative maker</title>
  <desc id="desc">An editorial profile banner with a gently moving anime portrait,
  warm copper details, and an introduction to Sabit's creative work.</desc>
  <defs>
    <linearGradient id="background" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0" stop-color="{BG}"/>
      <stop offset=".66" stop-color="{BG_LIGHT}"/>
      <stop offset="1" stop-color="#222729"/>
    </linearGradient>
    <radialGradient id="ambient" cx="81%" cy="46%" r="62%">
      <stop offset="0" stop-color="#c89a73" stop-opacity=".12"/>
      <stop offset="1" stop-color="{BG}" stop-opacity="0"/>
    </radialGradient>
    <linearGradient id="portraitBlend" gradientUnits="userSpaceOnUse"
      x1="580" y1="0" x2="930" y2="0">
      <stop offset="0" stop-color="#14191b" stop-opacity="1"/>
      <stop offset=".34" stop-color="#14191b" stop-opacity=".9"/>
      <stop offset=".76" stop-color="#14191b" stop-opacity=".24"/>
      <stop offset="1" stop-color="#14191b" stop-opacity="0"/>
    </linearGradient>
    <linearGradient id="photoShade" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0" stop-color="#111518" stop-opacity=".12"/>
      <stop offset=".47" stop-color="#111518" stop-opacity="0"/>
      <stop offset="1" stop-color="#111518" stop-opacity=".19"/>
    </linearGradient>
    <linearGradient id="photoSheen" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0" stop-color="#fff" stop-opacity="0"/>
      <stop offset=".5" stop-color="#fff" stop-opacity=".15"/>
      <stop offset="1" stop-color="#fff" stop-opacity="0"/>
    </linearGradient>
    <pattern id="grid" width="48" height="48" patternUnits="userSpaceOnUse">
      <path d="M48 0H0V48" fill="none" stroke="#f1eee8" stroke-opacity=".025" stroke-width="1"/>
    </pattern>
    <clipPath id="frame"><rect width="{W}" height="{H}" rx="22"/></clipPath>
    <clipPath id="portraitClip"><rect x="680" y="0" width="520" height="520"/></clipPath>
  </defs>

  <g clip-path="url(#frame)">
    <rect width="{W}" height="{H}" fill="url(#background)"/>
    <rect width="{W}" height="{H}" fill="url(#ambient)"/>
    <rect x="0" y="0" width="690" height="520" fill="url(#grid)"/>

    <!-- The portrait is embedded, with gentle pan/zoom and a slow light pass. -->
    <g clip-path="url(#portraitClip)">
      <image x="666" y="-14" width="552" height="552" preserveAspectRatio="xMidYMid slice"
        href="{avatar}" aria-label="Uploaded anime profile portrait">
        <animate attributeName="x" values="666;673;666" dur="18s" repeatCount="indefinite"/>
        <animate attributeName="y" values="-14;-8;-14" dur="20s" repeatCount="indefinite"/>
        <animate attributeName="width" values="552;562;552" dur="18s" repeatCount="indefinite"/>
        <animate attributeName="height" values="552;562;552" dur="20s" repeatCount="indefinite"/>
      </image>
      <rect x="680" y="0" width="520" height="520" fill="url(#photoShade)"/>
      <rect x="680" y="-140" width="520" height="76" fill="url(#photoSheen)"
        opacity=".55" transform="rotate(-12 940 260)">
        <animate attributeName="y" values="-140;560;-140" dur="16s" repeatCount="indefinite"/>
      </rect>
      <rect x="560" y="0" width="370" height="520" fill="url(#portraitBlend)"/>
    </g>

    <!-- Editorial divider and portrait crop marks. -->
    <path d="M680 48V472" stroke="{ACCENT}" stroke-opacity=".48" stroke-width="1"/>
    <path d="M704 28h28M704 28v28M1176 28h-28M1176 28v28M704 492h28M704 492v-28M1176 492h-28M1176 492v-28"
      fill="none" stroke="#f1eee8" stroke-opacity=".42" stroke-width="1.2"/>

    <!-- Personal monogram and wordmark. -->
    <rect x="72" y="52" width="42" height="42" rx="9" fill="{ACCENT}"/>
    <text x="93" y="81" text-anchor="middle" font-family="Georgia,'Times New Roman',serif"
      font-size="21" font-weight="700" fill="{BG}">SA</text>
    <text x="132" y="69" font-family="'Segoe UI',Arial,sans-serif" font-size="11"
      font-weight="700" letter-spacing="1.7" fill="{PAPER}">SABIT AL MAHI</text>
    <text x="132" y="85" font-family="'Segoe UI',Arial,sans-serif" font-size="9.5"
      font-weight="500" letter-spacing="1.15" fill="{MUTED}">APP BUILDER  /  CREATIVE PRACTICE</text>

    <!-- Oversized serif name gives the profile a distinct editorial identity. -->
    <text x="72" y="181" font-family="Georgia,'Times New Roman',serif" font-size="78"
      font-weight="500" letter-spacing="-2.2" fill="{PAPER}">Sabit</text>
    <text x="72" y="259" font-family="Georgia,'Times New Roman',serif" font-size="78"
      font-weight="500" letter-spacing="-2.2" fill="{ACCENT}">Al Mahi</text>
    <path d="M75 281H206" stroke="{ACCENT}" stroke-width="1.4" stroke-linecap="round"/>

    <text x="75" y="316" font-family="'Segoe UI',Arial,sans-serif" font-size="13"
      font-weight="700" letter-spacing="1.4" fill="{PAPER}">APP BUILDER  ·  VISUAL STORYTELLER</text>
    <text x="75" y="352" font-family="'Segoe UI',Arial,sans-serif" font-size="16.5"
      fill="#d5d7d3">I learn by making—testing app ideas, creative code,</text>
    <text x="75" y="377" font-family="'Segoe UI',Arial,sans-serif" font-size="16.5"
      fill="#d5d7d3">and visual stories, then refining the details.</text>

    <path d="M75 402H566" stroke="#f1eee8" stroke-opacity=".13" stroke-width="1"/>
    <circle cx="82" cy="432" r="4" fill="{GREEN}">
      <animate attributeName="opacity" values=".62;1;.62" dur="3.2s" repeatCount="indefinite"/>
    </circle>
    <text x="96" y="436" font-family="'Segoe UI',Arial,sans-serif" font-size="10.5"
      font-weight="700" letter-spacing="1.25" fill="{PAPER}">OPEN TO OPPORTUNITIES</text>
    <path d="M280 425V442" stroke="#f1eee8" stroke-opacity=".25"/>
    <text x="300" y="436" font-family="'Segoe UI',Arial,sans-serif" font-size="12.5"
      fill="{MUTED}">Khulna, Bangladesh</text>

    <text x="75" y="488" font-family="monospace" font-size="10" letter-spacing="1.05"
      fill="#9aa19f">APPS  ·  CREATIVE CODE  ·  PHOTO / VIDEO</text>
  </g>
</svg>''')
    return "\n".join(out)


def typing():
    """Generate a subtle cross-fade ticker for the creator's current interests."""
    role_x = 274
    cycle = 4.4
    fade = 0.38
    duration = cycle * len(ROLES)

    out = []
    a = out.append
    a(f'''<svg xmlns="http://www.w3.org/2000/svg" width="1000" height="84"
  viewBox="0 0 1000 84" role="img" aria-label="Rotating focus areas: {xml(', '.join(ROLES))}">
  <rect x="20" y="12" width="960" height="60" rx="12" fill="#171c1f"
    stroke="{BORDER}" stroke-width="1"/>
  <text x="48" y="49" font-family="'Segoe UI',Arial,sans-serif" font-size="10.5"
    font-weight="700" letter-spacing="1.45" fill="#aab0ae">CURRENTLY EXPLORING</text>
  <path d="M238 31V53" stroke="{ACCENT}" stroke-width="2" stroke-linecap="round"/>''')

    for index, role in enumerate(ROLES):
        start = index * cycle
        end = start + cycle
        if index == 0:
            values = "1;1;0;0;1"
            times = (0, (end - fade) / duration, end / duration,
                     (duration - fade) / duration, 1)
        elif index == len(ROLES) - 1:
            values = "0;0;1;1;0"
            times = (0, start / duration, (start + fade) / duration,
                     (end - fade) / duration, 1)
        else:
            values = "0;0;1;1;0;0"
            times = (0, start / duration, (start + fade) / duration,
                     (end - fade) / duration, end / duration, 1)
        key_times = ";".join(f"{value:.5f}" for value in times)
        a(f'''\n  <text x="{role_x}" y="51" font-family="'Segoe UI',Arial,sans-serif" font-size="20"
    font-weight="500" fill="#f1eee8" opacity="{1 if index == 0 else 0}">{xml(role)}
    <animate attributeName="opacity" values="{values}" keyTimes="{key_times}"
      calcMode="linear" dur="{duration:.3f}s" repeatCount="indefinite"/>
  </text>''')

    a('\n</svg>')
    return "".join(out)


def footer():
    """Generate a small signature footer with a quiet animated rule."""
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="94"
  viewBox="0 0 1200 94" role="img" aria-label="Sabit Al Mahi — Khulna, Bangladesh">
  <defs>
    <linearGradient id="footerAccent" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0" stop-color="{ACCENT}" stop-opacity="0"/>
      <stop offset=".5" stop-color="{ACCENT}"/>
      <stop offset="1" stop-color="{ACCENT}" stop-opacity="0"/>
    </linearGradient>
  </defs>
  <path d="M48 18H1152" stroke="#353c3e" stroke-width="1"/>
  <path d="M48 18H240" stroke="url(#footerAccent)" stroke-width="1.5" stroke-dasharray="192"
    stroke-dashoffset="192">
    <animate attributeName="stroke-dashoffset" values="192;0;192" dur="8s" repeatCount="indefinite"/>
  </path>
  <text x="48" y="54" font-family="'Segoe UI',Arial,sans-serif" font-size="11"
    font-weight="700" letter-spacing="1.6" fill="#e9e6e0">{xml(NAME).upper()}</text>
  <text x="600" y="54" text-anchor="middle" font-family="'Segoe UI',Arial,sans-serif"
    font-size="10" letter-spacing="1.3" fill="#969d9c">APP BUILDING  ·  CREATIVE WORK</text>
  <text x="1152" y="54" text-anchor="end" font-family="'Segoe UI',Arial,sans-serif"
    font-size="10" letter-spacing="1" fill="#969d9c">KHULNA, BANGLADESH</text>
  <text x="600" y="79" text-anchor="middle" font-family="'Segoe UI',Arial,sans-serif"
    font-size="10" fill="#747d7d">Thank you for visiting.</text>
</svg>'''


def main():
    ASSETS.mkdir(parents=True, exist_ok=True)
    generated = {
        "hero.svg": hero(),
        "typing.svg": typing(),
        "footer.svg": footer(),
    }
    for filename, contents in generated.items():
        path = ASSETS / filename
        path.write_text(contents, encoding="utf-8")
        print(f"wrote {path.relative_to(ROOT)} ({len(contents):,} bytes)")


if __name__ == "__main__":
    main()
