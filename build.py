#!/usr/bin/env python3
"""Generate the anime-inspired profile artwork.

Edit CONFIG or replace assets/anime-avatar.jpg, then run `python3 build.py`.
The SVGs use native SMIL animation: the portrait drifts, the character blinks,
a light pass sweeps the image, and the role strip cross-fades between interests.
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

# Pulled from the portrait: midnight teal, ink, blush, and warm rose.
BG = "#08151a"
BG_LIGHT = "#12343b"
PAPER = "#fff1eb"
MUTED = "#c6adb2"
ACCENT = "#f18a86"
PEACH = "#f5c3a6"
GREEN = "#aad8c7"
BORDER = "#34515a"
W, H = 1200, 520
# ---------------------------------------------------------------------------


def xml(value):
    """Escape text before inserting it into SVG/XML."""
    return escape(str(value), quote=True)


def hero():
    """Compose the anime portrait with matching color and a real blink overlay."""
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
  <title id="title">{xml(NAME)} — animated anime portrait</title>
  <desc id="desc">Anime-inspired profile art in deep teal and warm rose. The supplied
  character portrait gently drifts, catches a passing light, and blinks every few seconds.</desc>
  <defs>
    <linearGradient id="background" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0" stop-color="{BG}"/>
      <stop offset=".48" stop-color="#102a32"/>
      <stop offset=".78" stop-color="#291d2a"/>
      <stop offset="1" stop-color="#4b202b"/>
    </linearGradient>
    <radialGradient id="animeGlow" cx="83%" cy="44%" r="65%">
      <stop offset="0" stop-color="{ACCENT}" stop-opacity=".24"/>
      <stop offset=".52" stop-color="#a3475b" stop-opacity=".11"/>
      <stop offset="1" stop-color="{BG}" stop-opacity="0"/>
    </radialGradient>
    <linearGradient id="portraitBlend" gradientUnits="userSpaceOnUse"
      x1="575" y1="0" x2="955" y2="0">
      <stop offset="0" stop-color="#0d2026" stop-opacity="1"/>
      <stop offset=".36" stop-color="#0d2026" stop-opacity=".9"/>
      <stop offset=".74" stop-color="#0d2026" stop-opacity=".24"/>
      <stop offset="1" stop-color="#0d2026" stop-opacity="0"/>
    </linearGradient>
    <linearGradient id="photoShade" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0" stop-color="#071317" stop-opacity=".12"/>
      <stop offset=".48" stop-color="#071317" stop-opacity="0"/>
      <stop offset="1" stop-color="#071317" stop-opacity=".17"/>
    </linearGradient>
    <linearGradient id="photoSheen" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0" stop-color="#fff2e8" stop-opacity="0"/>
      <stop offset=".5" stop-color="#fff2e8" stop-opacity=".28"/>
      <stop offset="1" stop-color="#fff2e8" stop-opacity="0"/>
    </linearGradient>
    <linearGradient id="nameGlow" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0" stop-color="#fff1eb"/>
      <stop offset=".58" stop-color="{PEACH}"/>
      <stop offset="1" stop-color="{ACCENT}"/>
    </linearGradient>
    <pattern id="mangaDots" width="12" height="12" patternUnits="userSpaceOnUse">
      <circle cx="2" cy="2" r=".8" fill="{ACCENT}" fill-opacity=".23"/>
    </pattern>
    <filter id="titleGlow" x="-30%" y="-40%" width="160%" height="180%">
      <feGaussianBlur stdDeviation="3" result="blur"/>
      <feMerge><feMergeNode in="blur"/><feMergeNode in="SourceGraphic"/></feMerge>
    </filter>
    <filter id="lidSoft" x="-10%" y="-10%" width="120%" height="120%">
      <feGaussianBlur stdDeviation=".35"/>
    </filter>
    <clipPath id="frame"><rect width="{W}" height="{H}" rx="22"/></clipPath>
    <clipPath id="portraitClip"><rect x="680" y="0" width="520" height="520"/></clipPath>
  </defs>

  <g clip-path="url(#frame)">
    <rect width="{W}" height="{H}" fill="url(#background)"/>
    <rect width="{W}" height="{H}" fill="url(#animeGlow)"/>
    <rect x="0" y="0" width="690" height="520" fill="url(#mangaDots)" opacity=".38"/>
    <ellipse cx="915" cy="270" rx="345" ry="285" fill="{ACCENT}" opacity=".045">
      <animate attributeName="opacity" values=".025;.07;.025" dur="9s" repeatCount="indefinite"/>
    </ellipse>

    <!-- The portrait viewport moves as one layer, keeping the eyelids aligned with the face. -->
    <g clip-path="url(#portraitClip)">
      <svg x="666" y="-14" width="552" height="552" viewBox="0 0 720 720"
        preserveAspectRatio="xMidYMid slice" overflow="hidden" aria-label="Blinking anime portrait">
        <defs>
          <image id="portraitSource" href="{avatar}" x="0" y="0" width="720" height="720"/>
          <clipPath id="largeLidMask" clipPathUnits="userSpaceOnUse">
            <path d="M0 16C22 -2 77 -5 108 14C103 34 84 50 54 54C30 50 10 36 0 16Z"/>
          </clipPath>
          <clipPath id="smallLidMask" clipPathUnits="userSpaceOnUse">
            <path d="M0 13C13 -2 44 -4 62 12C58 29 46 44 30 48C15 42 5 27 0 13Z"/>
          </clipPath>
        </defs>

        <use href="#portraitSource"/>

        <!-- Texture sampled from the cheek makes each closing lid blend into the illustration. -->
        <g transform="translate(207 154)" clip-path="url(#largeLidMask)">
          <g transform="scale(1 0)">
            <use href="#portraitSource" transform="translate(-207 -210)" filter="url(#lidSoft)"/>
            <path d="M2 17C26 1 77 -2 106 15" fill="none" stroke="#311923"
              stroke-width="4.2" stroke-linecap="round"/>
            <path d="M7 22C31 10 75 8 101 20" fill="none" stroke="#d77b83"
              stroke-width="1.2" stroke-linecap="round" opacity=".78"/>
            <animateTransform attributeName="transform" type="scale"
              values="1 0;1 0;1 1;1 1;1 0;1 0"
              keyTimes="0;.23;.25;.27;.30;1" calcMode="linear"
              dur="5.6s" begin="1.05s" repeatCount="indefinite"/>
          </g>
        </g>
        <g transform="translate(108 236)" clip-path="url(#smallLidMask)">
          <g transform="scale(1 0)">
            <use href="#portraitSource" transform="translate(-108 -287)" filter="url(#lidSoft)"/>
            <path d="M1 14C15 0 45 -2 61 13" fill="none" stroke="#311923"
              stroke-width="3.2" stroke-linecap="round"/>
            <path d="M5 18C20 8 43 7 58 18" fill="none" stroke="#d77b83"
              stroke-width="1" stroke-linecap="round" opacity=".75"/>
            <animateTransform attributeName="transform" type="scale"
              values="1 0;1 0;1 1;1 1;1 0;1 0"
              keyTimes="0;.23;.25;.27;.30;1" calcMode="linear"
              dur="5.6s" begin="1.09s" repeatCount="indefinite"/>
          </g>
        </g>

        <animate attributeName="x" values="666;673;666" dur="18s" repeatCount="indefinite"/>
        <animate attributeName="y" values="-14;-8;-14" dur="20s" repeatCount="indefinite"/>
        <animate attributeName="width" values="552;562;552" dur="18s" repeatCount="indefinite"/>
        <animate attributeName="height" values="552;562;552" dur="20s" repeatCount="indefinite"/>
      </svg>
      <rect x="680" y="0" width="520" height="520" fill="url(#photoShade)"/>
      <rect x="680" y="-140" width="520" height="76" fill="url(#photoSheen)"
        opacity=".62" transform="rotate(-12 940 260)">
        <animate attributeName="y" values="-140;560;-140" dur="15s" repeatCount="indefinite"/>
      </rect>
      <rect x="555" y="0" width="390" height="520" fill="url(#portraitBlend)"/>

      <!-- Three sakura petals drift along the frame edges, away from the eyes. -->
      <g transform="translate(710 87)" opacity=".76">
        <path d="M0 -9C7 -6 8 2 0 10C-8 3 -7 -5 0 -9Z" fill="#ffb8bd">
          <animateTransform attributeName="transform" type="translate" additive="sum"
            values="0 0;18 100;-8 220;4 355" dur="17s" repeatCount="indefinite"/>
          <animateTransform attributeName="transform" type="rotate" additive="sum"
            values="0;170;360" dur="8s" repeatCount="indefinite"/>
        </path>
      </g>
      <g transform="translate(1154 144) scale(.72)" opacity=".72">
        <path d="M0 -9C7 -6 8 2 0 10C-8 3 -7 -5 0 -9Z" fill="#ffd0bb">
          <animateTransform attributeName="transform" type="translate" additive="sum"
            values="0 0;-20 110;10 250;-8 385" dur="20s" begin="-6s" repeatCount="indefinite"/>
          <animateTransform attributeName="transform" type="rotate" additive="sum"
            values="20;210;380" dur="9s" repeatCount="indefinite"/>
        </path>
      </g>
      <g transform="translate(1080 420) scale(.58)" opacity=".62">
        <path d="M0 -9C7 -6 8 2 0 10C-8 3 -7 -5 0 -9Z" fill="#f18a86">
          <animateTransform attributeName="transform" type="translate" additive="sum"
            values="0 0;-16 -85;8 -180;0 -285" dur="18s" begin="-9s" repeatCount="indefinite"/>
          <animateTransform attributeName="transform" type="rotate" additive="sum"
            values="0;190;360" dur="7s" repeatCount="indefinite"/>
        </path>
      </g>
    </g>

    <!-- Manga-inspired frame, color-matched to the illustration. -->
    <path d="M680 48V472" stroke="{ACCENT}" stroke-opacity=".72" stroke-width="1.2"/>
    <path d="M704 28h28M704 28v28M1176 28h-28M1176 28v28M704 492h28M704 492v-28M1176 492h-28M1176 492v-28"
      fill="none" stroke="#ffd7cd" stroke-opacity=".66" stroke-width="1.4"/>

    <!-- Monogram and wordmark. -->
    <rect x="72" y="52" width="42" height="42" rx="9" fill="url(#nameGlow)"/>
    <text x="93" y="81" text-anchor="middle" font-family="Georgia,'Times New Roman',serif"
      font-size="21" font-weight="700" fill="{BG}">SA</text>
    <text x="132" y="69" font-family="'Segoe UI',Arial,sans-serif" font-size="11"
      font-weight="700" letter-spacing="1.7" fill="{PAPER}">SABIT AL MAHI</text>
    <text x="132" y="85" font-family="'Segoe UI',Arial,sans-serif" font-size="9.5"
      font-weight="500" letter-spacing="1.15" fill="{MUTED}">APP BUILDER  /  CREATIVE PRACTICE</text>

    <!-- A soft, high-contrast title inspired by anime key art. -->
    <text x="72" y="181" font-family="Georgia,'Times New Roman',serif" font-size="78"
      font-weight="500" letter-spacing="-2.2" fill="url(#nameGlow)" filter="url(#titleGlow)">Sabit</text>
    <text x="72" y="259" font-family="Georgia,'Times New Roman',serif" font-size="78"
      font-weight="500" letter-spacing="-2.2" fill="{ACCENT}">Al Mahi</text>
    <path d="M75 281H206" stroke="{ACCENT}" stroke-width="1.6" stroke-linecap="round"/>

    <text x="75" y="316" font-family="'Segoe UI',Arial,sans-serif" font-size="13"
      font-weight="700" letter-spacing="1.4" fill="{PAPER}">APP BUILDER  ·  VISUAL STORYTELLER</text>
    <text x="75" y="352" font-family="'Segoe UI',Arial,sans-serif" font-size="16.5"
      fill="#f3dad7">I learn by making—testing app ideas, creative code,</text>
    <text x="75" y="377" font-family="'Segoe UI',Arial,sans-serif" font-size="16.5"
      fill="#f3dad7">and visual stories, then refining the details.</text>

    <path d="M75 402H566" stroke="#fff1eb" stroke-opacity=".18" stroke-width="1"/>
    <circle cx="82" cy="432" r="4" fill="{GREEN}">
      <animate attributeName="opacity" values=".62;1;.62" dur="3.2s" repeatCount="indefinite"/>
    </circle>
    <text x="96" y="436" font-family="'Segoe UI',Arial,sans-serif" font-size="10.5"
      font-weight="700" letter-spacing="1.25" fill="{PAPER}">OPEN TO OPPORTUNITIES</text>
    <path d="M280 425V442" stroke="#fff1eb" stroke-opacity=".3"/>
    <text x="300" y="436" font-family="'Segoe UI',Arial,sans-serif" font-size="12.5"
      fill="{MUTED}">Khulna, Bangladesh</text>

    <text x="75" y="488" font-family="monospace" font-size="10" letter-spacing="1.05"
      fill="#c39a9f">APPS  ·  CREATIVE CODE  ·  PHOTO / VIDEO</text>
  </g>
</svg>''')
    return "\n".join(out)


def typing():
    """Generate a restrained role cross-fade with an anime-rose accent."""
    role_x = 274
    cycle = 4.4
    fade = 0.38
    duration = cycle * len(ROLES)

    out = []
    a = out.append
    a(f'''<svg xmlns="http://www.w3.org/2000/svg" width="1000" height="84"
  viewBox="0 0 1000 84" role="img" aria-label="Rotating focus areas: {xml(', '.join(ROLES))}">
  <rect x="20" y="12" width="960" height="60" rx="12" fill="#111f24"
    stroke="{BORDER}" stroke-width="1"/>
  <text x="48" y="49" font-family="'Segoe UI',Arial,sans-serif" font-size="10.5"
    font-weight="700" letter-spacing="1.45" fill="#c2afb4">CURRENTLY EXPLORING</text>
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
    font-weight="500" fill="#fff1eb" opacity="{1 if index == 0 else 0}">{xml(role)}
    <animate attributeName="opacity" values="{values}" keyTimes="{key_times}"
      calcMode="linear" dur="{duration:.3f}s" repeatCount="indefinite"/>
  </text>''')

    a('\n</svg>')
    return "".join(out)


def footer():
    """Generate a signature footer with a soft rose motion line."""
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="94"
  viewBox="0 0 1200 94" role="img" aria-label="Sabit Al Mahi — Khulna, Bangladesh">
  <defs>
    <linearGradient id="footerAccent" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0" stop-color="{ACCENT}" stop-opacity="0"/>
      <stop offset=".5" stop-color="{ACCENT}"/>
      <stop offset="1" stop-color="{ACCENT}" stop-opacity="0"/>
    </linearGradient>
  </defs>
  <path d="M48 18H1152" stroke="#31464b" stroke-width="1"/>
  <path d="M48 18H240" stroke="url(#footerAccent)" stroke-width="1.5" stroke-dasharray="192"
    stroke-dashoffset="192">
    <animate attributeName="stroke-dashoffset" values="192;0;192" dur="8s" repeatCount="indefinite"/>
  </path>
  <text x="48" y="54" font-family="'Segoe UI',Arial,sans-serif" font-size="11"
    font-weight="700" letter-spacing="1.6" fill="#f1e8e6">{xml(NAME).upper()}</text>
  <text x="600" y="54" text-anchor="middle" font-family="'Segoe UI',Arial,sans-serif"
    font-size="10" letter-spacing="1.3" fill="#bb9da4">APP BUILDING  ·  CREATIVE WORK</text>
  <text x="1152" y="54" text-anchor="end" font-family="'Segoe UI',Arial,sans-serif"
    font-size="10" letter-spacing="1" fill="#bb9da4">KHULNA, BANGLADESH</text>
  <text x="600" y="79" text-anchor="middle" font-family="'Segoe UI',Arial,sans-serif"
    font-size="10" fill="#967c84">Thank you for visiting.</text>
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
