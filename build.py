#!/usr/bin/env python3
"""Generate a clean, product-inspired UI/UX profile identity.

Edit the CONFIG section and run `python3 build.py` to regenerate the lightweight
SVG assets used by the profile README.
"""
from html import escape
from pathlib import Path

ROOT = Path(__file__).resolve().parent
ASSETS = ROOT / "assets"

# ----------------------------- CONFIG ---------------------------------------
NAME = "Sabit Al Mahi"
CITY = "Khulna, Bangladesh"
FOCUS = [
    ("BUILD", "App ideas", "#6f5cff"),
    ("EXPERIMENT", "Creative code", "#18a88c"),
    ("TELL STORIES", "Photo / video", "#f08b72"),
]

# Calm canvas, ink typography, and one vivid product accent.
CANVAS = "#f4f5fb"
PANEL = "#ffffff"
INK = "#171a32"
MUTED = "#747990"
ACCENT = "#6f5cff"
ACCENT_DARK = "#5742e8"
ACCENT_SOFT = "#efedff"
TEAL = "#18a88c"
CORAL = "#f08b72"
BORDER = "#e5e7f0"
W, H = 1200, 560
# ---------------------------------------------------------------------------


def xml(value):
    """Escape text before inserting it into SVG/XML."""
    return escape(str(value), quote=True)


def hero():
    """Build the main hero as a polished product-interface composition."""
    a = []
    add = a.append
    add(f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}"
  viewBox="0 0 {W} {H}" role="img" aria-labelledby="title desc">
  <title id="title">{xml(NAME)} — app builder and creative maker</title>
  <desc id="desc">A light, product-inspired profile card introducing Sabit Al Mahi,
  an app builder and creative maker in Khulna, Bangladesh. A small interface mockup
  illustrates a thoughtful build, experiment, and refine workflow.</desc>
  <defs>
    <linearGradient id="canvas" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0" stop-color="#f7f8fd"/>
      <stop offset=".58" stop-color="{CANVAS}"/>
      <stop offset="1" stop-color="#eeedff"/>
    </linearGradient>
    <linearGradient id="accent" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0" stop-color="{ACCENT}"/>
      <stop offset="1" stop-color="#9b8cff"/>
    </linearGradient>
    <linearGradient id="softCard" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0" stop-color="#f4f2ff"/>
      <stop offset="1" stop-color="#f0fbf8"/>
    </linearGradient>
    <pattern id="grid" width="32" height="32" patternUnits="userSpaceOnUse">
      <path d="M32 0H0V32" fill="none" stroke="#8088ad" stroke-opacity=".075" stroke-width="1"/>
    </pattern>
    <filter id="cardShadow" x="-20%" y="-20%" width="140%" height="150%">
      <feDropShadow dx="0" dy="16" stdDeviation="18" flood-color="#35345d" flood-opacity=".11"/>
    </filter>
    <filter id="floatShadow" x="-30%" y="-30%" width="160%" height="170%">
      <feDropShadow dx="0" dy="8" stdDeviation="8" flood-color="#35345d" flood-opacity=".12"/>
    </filter>
    <clipPath id="frame"><rect width="{W}" height="{H}" rx="26"/></clipPath>
    <clipPath id="mockupClip"><rect x="680" y="126" width="462" height="342" rx="20"/></clipPath>
  </defs>

  <g clip-path="url(#frame)">
    <rect width="{W}" height="{H}" fill="url(#canvas)"/>
    <rect width="{W}" height="{H}" fill="url(#grid)" opacity=".55"/>
    <circle cx="1042" cy="275" r="255" fill="#e6e2ff" opacity=".72"/>
    <circle cx="1110" cy="82" r="14" fill="{CORAL}" opacity=".82"/>
    <circle cx="646" cy="492" r="7" fill="{TEAL}" opacity=".72"/>

    <!-- Main profile card -->
    <rect x="24" y="24" width="1152" height="512" rx="28" fill="{PANEL}"
      stroke="#ffffff" stroke-width="1" filter="url(#cardShadow)"/>

    <!-- Navigation / identity row -->
    <rect x="56" y="50" width="40" height="40" rx="13" fill="url(#accent)"/>
    <text x="76" y="76" text-anchor="middle" font-family="'Segoe UI',Arial,sans-serif"
      font-size="15" font-weight="750" fill="#ffffff">SM</text>
    <text x="110" y="67" font-family="'Segoe UI',Arial,sans-serif" font-size="11"
      font-weight="750" letter-spacing="1.1" fill="{INK}">{xml(NAME.upper())}</text>
    <text x="110" y="83" font-family="'Segoe UI',Arial,sans-serif" font-size="9.5"
      letter-spacing=".8" fill="{MUTED}">APP BUILDER  ·  CREATIVE PRACTICE</text>

    <text x="684" y="74" font-family="'Segoe UI',Arial,sans-serif" font-size="10"
      font-weight="650" letter-spacing="1.05" fill="{MUTED}">ABOUT</text>
    <text x="758" y="74" font-family="'Segoe UI',Arial,sans-serif" font-size="10"
      font-weight="650" letter-spacing="1.05" fill="{MUTED}">WHAT I ENJOY</text>
    <text x="871" y="74" font-family="'Segoe UI',Arial,sans-serif" font-size="10"
      font-weight="650" letter-spacing="1.05" fill="{MUTED}">LET'S CONNECT</text>
    <rect x="1016" y="55" width="128" height="31" rx="15.5" fill="#f0fbf6"/>
    <circle cx="1033" cy="70.5" r="4" fill="{TEAL}"/>
    <text x="1044" y="74" font-family="'Segoe UI',Arial,sans-serif" font-size="9"
      font-weight="700" letter-spacing=".55" fill="#277763">OPEN TO IDEAS</text>
    <path d="M56 108H1144" stroke="{BORDER}" stroke-width="1"/>

    <!-- Personal introduction -->
    <rect x="64" y="140" width="193" height="27" rx="13.5" fill="{ACCENT_SOFT}"/>
    <circle cx="80" cy="153.5" r="4" fill="{ACCENT}"/>
    <text x="92" y="157" font-family="'Segoe UI',Arial,sans-serif" font-size="9.5"
      font-weight="750" letter-spacing="1.15" fill="{ACCENT_DARK}">APP BUILDER  /  {xml(CITY.upper())}</text>

    <text x="64" y="235" font-family="'Segoe UI',Arial,sans-serif" font-size="57"
      font-weight="760" letter-spacing="-2.6" fill="{INK}">{xml(NAME)}</text>
    <text x="67" y="280" font-family="'Segoe UI',Arial,sans-serif" font-size="23"
      font-weight="550" letter-spacing="-.45" fill="#4e526b">I make ideas feel useful.</text>
    <path d="M67 293H227" stroke="url(#accent)" stroke-width="3" stroke-linecap="round"/>

    <text x="67" y="328" font-family="'Segoe UI',Arial,sans-serif" font-size="14.5"
      fill="#686d83">I learn by making—testing app ideas, creative code,</text>
    <text x="67" y="351" font-family="'Segoe UI',Arial,sans-serif" font-size="14.5"
      fill="#686d83">and visual stories, then refining the details.</text>

    <a href="https://github.com/toilakto?tab=repositories">
      <rect x="67" y="382" width="166" height="43" rx="13" fill="url(#accent)"/>
      <text x="84" y="409" font-family="'Segoe UI',Arial,sans-serif" font-size="12"
        font-weight="700" fill="#ffffff">EXPLORE MY WORK</text>
      <path d="M211 397l7 6-7 6M218 403h-12" fill="none" stroke="#ffffff"
        stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"/>
    </a>
    <a href="https://github.com/toilakto">
      <rect x="245" y="382" width="112" height="43" rx="13" fill="#ffffff"
        stroke="{BORDER}" stroke-width="1"/>
      <text x="301" y="409" text-anchor="middle" font-family="'Segoe UI',Arial,sans-serif"
        font-size="11.5" font-weight="650" fill="{INK}">GITHUB PROFILE</text>
    </a>

    <circle cx="73" cy="466" r="4" fill="{TEAL}"/>
    <text x="86" y="470" font-family="'Segoe UI',Arial,sans-serif" font-size="10"
      font-weight="700" letter-spacing=".75" fill="#435d57">OPEN TO OPPORTUNITIES</text>
    <path d="M268 458V476" stroke="{BORDER}"/>
    <text x="286" y="470" font-family="'Segoe UI',Arial,sans-serif" font-size="11"
      fill="{MUTED}">{xml(CITY)}</text>

    <!-- A compact, clearly illustrative interface mockup -->
    <rect x="654" y="110" width="514" height="383" rx="28" fill="#f1efff"/>
    <rect x="680" y="126" width="462" height="342" rx="20" fill="#ffffff"
      stroke="#e7e5f1" stroke-width="1" filter="url(#floatShadow)"/>
    <g clip-path="url(#mockupClip)">
      <rect x="680" y="126" width="462" height="42" fill="#ffffff"/>
      <circle cx="700" cy="147" r="4" fill="#ff9b91"/>
      <circle cx="714" cy="147" r="4" fill="#ffce76"/>
      <circle cx="728" cy="147" r="4" fill="#65c9a8"/>
      <text x="753" y="151" font-family="'Segoe UI',Arial,sans-serif" font-size="9.5"
        font-weight="650" letter-spacing=".45" fill="#85899d">STUDIO  /  IDEAS</text>
      <rect x="1014" y="137" width="105" height="21" rx="10.5" fill="#f6f6fa"/>
      <circle cx="1027" cy="147.5" r="3" fill="{TEAL}"/>
      <text x="1036" y="151" font-family="'Segoe UI',Arial,sans-serif" font-size="8"
        font-weight="650" fill="#747990">SAVED LOCALLY</text>
      <path d="M680 168H1142" stroke="#ececf2"/>

      <!-- Sidebar -->
      <rect x="680" y="168" width="102" height="300" fill="#fafaff"/>
      <path d="M782 168V468" stroke="#ececf2"/>
      <rect x="696" y="184" width="68" height="25" rx="8" fill="{ACCENT_SOFT}"/>
      <rect x="704" y="192" width="9" height="9" rx="2.5" fill="{ACCENT}"/>
      <text x="720" y="201" font-family="'Segoe UI',Arial,sans-serif" font-size="8.5"
        font-weight="700" fill="{ACCENT_DARK}">OVERVIEW</text>
      <rect x="704" y="224" width="9" height="9" rx="2.5" fill="#c8cada"/>
      <text x="720" y="232" font-family="'Segoe UI',Arial,sans-serif" font-size="8.5"
        font-weight="600" fill="#85899c">PROJECTS</text>
      <rect x="704" y="255" width="9" height="9" rx="2.5" fill="#c8cada"/>
      <text x="720" y="263" font-family="'Segoe UI',Arial,sans-serif" font-size="8.5"
        font-weight="600" fill="#85899c">NOTES</text>
      <rect x="696" y="425" width="68" height="27" rx="8" fill="#ffffff"/>
      <circle cx="708" cy="438.5" r="8" fill="#e8e5ff"/>
      <text x="708" y="442" text-anchor="middle" font-family="'Segoe UI',Arial,sans-serif"
        font-size="7" font-weight="750" fill="{ACCENT_DARK}">S</text>
      <text x="720" y="442" font-family="'Segoe UI',Arial,sans-serif" font-size="7.6"
        font-weight="650" fill="#686d83">SABIT</text>

      <!-- Main workspace -->
      <text x="805" y="193" font-family="'Segoe UI',Arial,sans-serif" font-size="8.5"
        font-weight="750" letter-spacing="1" fill="{ACCENT}">A SMALL IDEA, WELL MADE</text>
      <text x="805" y="220" font-family="'Segoe UI',Arial,sans-serif" font-size="18"
        font-weight="730" letter-spacing="-.45" fill="{INK}">Make space to explore.</text>
      <text x="805" y="238" font-family="'Segoe UI',Arial,sans-serif" font-size="9"
        fill="#85899d">A little room to sketch, build, and refine.</text>

      <rect x="805" y="253" width="317" height="93" rx="13" fill="url(#softCard)"/>
      <rect x="820" y="267" width="37" height="37" rx="11" fill="#e4e0ff"/>
      <path d="M832 285l5-5 6 6 5-8" fill="none" stroke="{ACCENT}"
        stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
      <text x="869" y="276" font-family="'Segoe UI',Arial,sans-serif" font-size="8"
        font-weight="700" letter-spacing=".6" fill="#85899d">THE WORKFLOW</text>
      <text x="869" y="294" font-family="'Segoe UI',Arial,sans-serif" font-size="12"
        font-weight="700" fill="{INK}">Make → test → refine</text>
      <text x="869" y="311" font-family="'Segoe UI',Arial,sans-serif" font-size="8.5"
        fill="#777c92">Keep the useful parts. Improve the rest.</text>
      <rect x="820" y="325" width="283" height="4" rx="2" fill="#e3e2ed"/>
      <rect x="820" y="325" width="171" height="4" rx="2" fill="url(#accent)"/>

      <rect x="805" y="358" width="151" height="82" rx="12" fill="#fbfaff"
        stroke="#eeedf6"/>
      <circle cx="823" cy="378" r="7" fill="#e8e5ff"/>
      <path d="M820 378h6M823 375v6" stroke="{ACCENT}" stroke-width="1.4" stroke-linecap="round"/>
      <text x="837" y="381" font-family="'Segoe UI',Arial,sans-serif" font-size="8"
        font-weight="700" letter-spacing=".4" fill="#85899d">BUILD</text>
      <text x="820" y="404" font-family="'Segoe UI',Arial,sans-serif" font-size="10"
        font-weight="700" fill="{INK}">Try the idea</text>
      <text x="820" y="420" font-family="'Segoe UI',Arial,sans-serif" font-size="8"
        fill="#85899d">Small steps, clear purpose.</text>

      <rect x="971" y="358" width="151" height="82" rx="12" fill="#f8fcfb"
        stroke="#e7f1ee"/>
      <circle cx="989" cy="378" r="7" fill="#def5ed"/>
      <path d="M986 378l2 2 4-4" fill="none" stroke="{TEAL}"
        stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>
      <text x="1003" y="381" font-family="'Segoe UI',Arial,sans-serif" font-size="8"
        font-weight="700" letter-spacing=".4" fill="#7f9290">REFINE</text>
      <text x="986" y="404" font-family="'Segoe UI',Arial,sans-serif" font-size="10"
        font-weight="700" fill="{INK}">Tune the details</text>
      <text x="986" y="420" font-family="'Segoe UI',Arial,sans-serif" font-size="8"
        fill="#85899d">Clarity over clutter.</text>
    </g>

    <rect x="899" y="468" width="243" height="30" rx="15" fill="#ffffff"
      stroke="#eeedf6" filter="url(#floatShadow)"/>
    <circle cx="917" cy="483" r="4" fill="{CORAL}"/>
    <text x="929" y="487" font-family="'Segoe UI',Arial,sans-serif" font-size="8.5"
      font-weight="700" letter-spacing=".65" fill="#656a82">ILLUSTRATIVE INTERFACE STUDY</text>
  </g>
</svg>''')
    return "\n".join(a)


def focus_strip():
    """Generate a static, scannable strip of interests."""
    pieces = []
    add = pieces.append
    add('''<svg xmlns="http://www.w3.org/2000/svg" width="1000" height="106"
  viewBox="0 0 1000 106" role="img" aria-label="Focus areas: app ideas, creative code, and photo or video stories.">
  <defs>
    <filter id="stripShadow" x="-10%" y="-30%" width="120%" height="160%">
      <feDropShadow dx="0" dy="8" stdDeviation="10" flood-color="#35345d" flood-opacity=".07"/>
    </filter>
  </defs>
  <rect x="20" y="12" width="960" height="82" rx="18" fill="#ffffff"
    stroke="#e8e9f1" filter="url(#stripShadow)"/>
  <text x="48" y="45" font-family="'Segoe UI',Arial,sans-serif" font-size="9"
    font-weight="750" letter-spacing="1.1" fill="#85899d">HOW I LIKE TO WORK</text>
  <text x="48" y="68" font-family="'Segoe UI',Arial,sans-serif" font-size="15"
    font-weight="700" fill="#171a32">Make → refine</text>
  <path d="M250 29V77" stroke="#e5e7f0"/>''')
    starts = (282, 505, 728)
    for (label, detail, color), x in zip(FOCUS, starts):
        add(f'''\n  <circle cx="{x + 14}" cy="52" r="14" fill="{color}" fill-opacity=".12"/>
  <circle cx="{x + 14}" cy="52" r="5" fill="{color}"/>
  <text x="{x + 39}" y="47" font-family="'Segoe UI',Arial,sans-serif" font-size="8.5"
    font-weight="750" letter-spacing=".9" fill="#85899d">{xml(label)}</text>
  <text x="{x + 39}" y="66" font-family="'Segoe UI',Arial,sans-serif" font-size="12.5"
    font-weight="650" fill="#343850">{xml(detail)}</text>''')
    add('\n</svg>')
    return "".join(pieces)


def footer():
    """Generate a quiet signature footer in the same visual system."""
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="100"
  viewBox="0 0 1200 100" role="img" aria-label="{xml(NAME)} — {xml(CITY)}">
  <rect x="24" y="5" width="1152" height="90" rx="20" fill="{PANEL}"
    stroke="{BORDER}" stroke-width="1"/>
  <path d="M44 22H1156" stroke="{BORDER}" stroke-width="1"/>
  <rect x="44" y="38" width="28" height="28" rx="9" fill="{ACCENT_SOFT}"/>
  <path d="M52 52l5 5 8-10" fill="none" stroke="{ACCENT}"
    stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <text x="84" y="56" font-family="'Segoe UI',Arial,sans-serif" font-size="10.5"
    font-weight="750" letter-spacing="1" fill="{INK}">{xml(NAME.upper())}</text>
  <text x="600" y="56" text-anchor="middle" font-family="'Segoe UI',Arial,sans-serif"
    font-size="10" letter-spacing=".55" fill="{MUTED}">BUILT WITH CURIOSITY  ·  {xml(CITY.upper())}</text>
  <text x="1156" y="56" text-anchor="end" font-family="'Segoe UI',Arial,sans-serif"
    font-size="11" font-weight="600" fill="{ACCENT}">Thanks for stopping by.</text>
</svg>'''


def main():
    ASSETS.mkdir(parents=True, exist_ok=True)
    generated = {
        "hero.svg": hero(),
        "typing.svg": focus_strip(),
        "footer.svg": footer(),
    }
    for filename, contents in generated.items():
        path = ASSETS / filename
        path.write_text(contents, encoding="utf-8")
        print(f"wrote {path.relative_to(ROOT)} ({len(contents):,} bytes)")


if __name__ == "__main__":
    main()
