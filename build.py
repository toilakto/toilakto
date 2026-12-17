#!/usr/bin/env python3
"""Generate the profile's restrained, animated SVG artwork.

Edit the CONFIG section or replace assets/anime-avatar.jpg, then run
`python3 build.py`. The generator uses only Python's standard library; motion
is SVG/SMIL so the assets work as images in a GitHub README.
"""
from base64 import b64encode
from html import escape
from pathlib import Path

ROOT = Path(__file__).resolve().parent
ASSETS = ROOT / "assets"
AVATAR_PATH = ASSETS / "anime-avatar.jpg"

# ----------------------------- CONFIG ---------------------------------------
NAME = "Sabit Al Mahi"
TITLE = "App Developer  /  Creative Builder"
TAGLINE_LINES = (
    "I build useful apps and craft visual experiences",
    "with care for clarity, detail, and purpose.",
)
ROLES = [
    "App Developer",
    "Creative Builder",
    "Photo & Video Editor",
    "Problem Solver",
    "Lifelong Learner",
]

# Graphite, warm white, and a restrained copper accent.
BG = "#111518"
BG_LIGHT = "#1a2022"
PAPER = "#f1eee8"
MUTED = "#abb1af"
ACCENT = "#c89a73"
GREEN = "#9ab6a3"
BORDER = "#3a4243"
W, H = 1200, 460
# ---------------------------------------------------------------------------


def xml(value):
    """Escape text before inserting it into SVG/XML."""
    return escape(str(value), quote=True)


def hero():
    """Portrait-led, editorial banner with subtle code-based camera motion."""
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
  <title id="title">{xml(NAME)} — {xml(TITLE)}</title>
  <desc id="desc">A professional profile banner with a gently moving anime portrait,
  concise introduction, and a quiet graphite-and-copper palette.</desc>
  <defs>
    <linearGradient id="background" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0" stop-color="{BG}"/>
      <stop offset=".62" stop-color="{BG_LIGHT}"/>
      <stop offset="1" stop-color="#202326"/>
    </linearGradient>
    <radialGradient id="ambient" cx="80%" cy="48%" r="64%">
      <stop offset="0" stop-color="#c89a73" stop-opacity=".13"/>
      <stop offset="1" stop-color="{BG}" stop-opacity="0"/>
    </radialGradient>
    <linearGradient id="portraitBlend" gradientUnits="userSpaceOnUse"
      x1="620" y1="0" x2="940" y2="0">
      <stop offset="0" stop-color="#151a1c" stop-opacity="1"/>
      <stop offset=".37" stop-color="#151a1c" stop-opacity=".88"/>
      <stop offset=".78" stop-color="#151a1c" stop-opacity=".24"/>
      <stop offset="1" stop-color="#151a1c" stop-opacity="0"/>
    </linearGradient>
    <linearGradient id="photoShade" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0" stop-color="#111518" stop-opacity=".16"/>
      <stop offset=".42" stop-color="#111518" stop-opacity="0"/>
      <stop offset="1" stop-color="#111518" stop-opacity=".20"/>
    </linearGradient>
    <linearGradient id="photoSheen" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0" stop-color="#fff" stop-opacity="0"/>
      <stop offset=".48" stop-color="#fff" stop-opacity=".16"/>
      <stop offset="1" stop-color="#fff" stop-opacity="0"/>
    </linearGradient>
    <linearGradient id="accentRule" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0" stop-color="#c89a73"/>
      <stop offset="1" stop-color="#c89a73" stop-opacity="0"/>
    </linearGradient>
    <clipPath id="frame"><rect width="{W}" height="{H}" rx="20"/></clipPath>
    <clipPath id="portraitClip"><rect x="690" y="0" width="510" height="460"/></clipPath>
  </defs>

  <g clip-path="url(#frame)">
    <rect width="{W}" height="{H}" fill="url(#background)"/>
    <rect width="{W}" height="{H}" fill="url(#ambient)"/>

    <!-- The supplied illustration is embedded so the banner has no external image dependency. -->
    <g clip-path="url(#portraitClip)">
      <image x="680" y="-22" width="548" height="548" preserveAspectRatio="xMidYMid slice"
        href="{avatar}" aria-label="Uploaded anime profile portrait">
        <animate attributeName="x" values="680;686;680" dur="18s" repeatCount="indefinite"/>
        <animate attributeName="y" values="-22;-16;-22" dur="20s" repeatCount="indefinite"/>
        <animate attributeName="width" values="548;558;548" dur="18s" repeatCount="indefinite"/>
        <animate attributeName="height" values="548;558;548" dur="20s" repeatCount="indefinite"/>
      </image>
      <rect x="690" y="0" width="510" height="460" fill="url(#photoShade)"/>
      <rect x="690" y="-120" width="510" height="70" fill="url(#photoSheen)" opacity=".55"
        transform="rotate(-12 945 230)">
        <animate attributeName="y" values="-120;500;-120" dur="16s" repeatCount="indefinite"/>
      </rect>
      <rect x="600" y="0" width="340" height="460" fill="url(#portraitBlend)"/>
    </g>

    <!-- A fine divider makes the image edge feel intentional, not card-like. -->
    <path d="M690 42V418" stroke="#d3a27c" stroke-opacity=".48" stroke-width="1"/>
    <path d="M72 55H122" stroke="{ACCENT}" stroke-width="2" stroke-linecap="round"/>
    <text x="72" y="81" font-family="'Segoe UI',Arial,sans-serif" font-size="11"
      font-weight="600" letter-spacing="2.1" fill="{MUTED}">PROFILE  /  CREATIVE TECHNOLOGY</text>

    <text x="72" y="166" font-family="'Segoe UI',Arial,sans-serif" font-size="64"
      font-weight="700" letter-spacing="-1.5" fill="{PAPER}">{xml(NAME)}</text>
    <text x="75" y="211" font-family="'Segoe UI',Arial,sans-serif" font-size="19"
      font-weight="600" letter-spacing=".15" fill="{ACCENT}">{xml(TITLE)}</text>
    <text x="75" y="264" font-family="'Segoe UI',Arial,sans-serif" font-size="18"
      fill="#d5d7d3">{xml(TAGLINE_LINES[0])}</text>
    <text x="75" y="291" font-family="'Segoe UI',Arial,sans-serif" font-size="18"
      fill="#d5d7d3">{xml(TAGLINE_LINES[1])}</text>

    <path d="M75 322H570" stroke="#f1eee8" stroke-opacity=".13" stroke-width="1"/>
    <circle cx="82" cy="359" r="4" fill="{GREEN}">
      <animate attributeName="opacity" values=".58;1;.58" dur="3.2s" repeatCount="indefinite"/>
    </circle>
    <text x="96" y="363" font-family="'Segoe UI',Arial,sans-serif" font-size="11"
      font-weight="700" letter-spacing="1.35" fill="{PAPER}">OPEN TO OPPORTUNITIES</text>
    <path d="M280 351V368" stroke="#f1eee8" stroke-opacity=".25"/>
    <text x="300" y="363" font-family="'Segoe UI',Arial,sans-serif" font-size="13"
      fill="{MUTED}">Khulna, Bangladesh</text>

    <path d="M75 405H570" stroke="url(#accentRule)" stroke-width="1"/>
    <text x="75" y="429" font-family="monospace" font-size="10.5" letter-spacing="1.15"
      fill="#9aa19f">APPLICATIONS  ·  CREATIVE WORK  ·  VISUAL EDITING</text>
  </g>
</svg>''')
    return "\n".join(out)


def typing():
    """Generate a restrained cross-fading focus ticker."""
    role_x = 252
    cycle = 3.6
    fade = 0.32
    duration = cycle * len(ROLES)

    out = []
    a = out.append
    a(f'''<svg xmlns="http://www.w3.org/2000/svg" width="1000" height="84"
  viewBox="0 0 1000 84" role="img" aria-label="Animated role ticker: {xml(', '.join(ROLES))}">
  <rect x="20" y="12" width="960" height="60" rx="12" fill="#171c1f"
    stroke="{BORDER}" stroke-width="1"/>
  <text x="48" y="49" font-family="'Segoe UI',Arial,sans-serif" font-size="11"
    font-weight="700" letter-spacing="1.7" fill="#aab0ae">CURRENT FOCUS</text>
  <path d="M194 27V57" stroke="#424a4b"/>
  <path d="M218 31V53" stroke="#c89a73" stroke-width="2" stroke-linecap="round"/>''')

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

    a('''
</svg>''')
    return "".join(out)


def footer():
    """Quiet signature footer with a fine animated rule."""
    return '''<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="94"
  viewBox="0 0 1200 94" role="img" aria-label="Sabit Al Mahi — Khulna, Bangladesh">
  <defs>
    <linearGradient id="footerAccent" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0" stop-color="#c89a73" stop-opacity="0"/>
      <stop offset=".5" stop-color="#c89a73"/>
      <stop offset="1" stop-color="#c89a73" stop-opacity="0"/>
    </linearGradient>
  </defs>
  <path d="M48 18H1152" stroke="#353c3e" stroke-width="1"/>
  <path d="M48 18H240" stroke="url(#footerAccent)" stroke-width="1.5" stroke-dasharray="192"
    stroke-dashoffset="192">
    <animate attributeName="stroke-dashoffset" values="192;0;192" dur="8s" repeatCount="indefinite"/>
  </path>
  <text x="48" y="54" font-family="'Segoe UI',Arial,sans-serif" font-size="11"
    font-weight="700" letter-spacing="1.6" fill="#e9e6e0">SABIT AL MAHI</text>
  <text x="600" y="54" text-anchor="middle" font-family="'Segoe UI',Arial,sans-serif"
    font-size="10" letter-spacing="1.3" fill="#969d9c">APP DEVELOPMENT  ·  CREATIVE WORK</text>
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
