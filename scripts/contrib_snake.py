#!/usr/bin/env python3
"""Render a contribution snake (daily contribution counts) to contrib.html.

Queries the GitHub GraphQL API for the last year of contribution activity
and draws a continuous 'snake' whose height tracks the daily commit count.
The output is a self-contained HTML file embedding an animated SVG.

Requires GITHUB_TOKEN and GH_USER environment variables (set by the workflow).
"""
import json
import os
import sys
import urllib.request
from datetime import date, timedelta

TOKEN = os.environ.get("GITHUB_TOKEN", "")
USER = os.environ.get("GH_USER", "toilakto")
DAYS = 365
CELL = 11.5          # snake vertical cell height
GAP = 2              # spacing between day segments
MAX_VAL = None       # filled after fetching

NEON = ["#8a3528", "#e07a5f", "#f4887a", "#f0a868", "#ffd9b0", "#fff3ea"]


def fetch():
    today = date.today()
    start = today - timedelta(days=DAYS)
    # GraphQL: contribution count per day via contributionCalendar
    query = """
      query($user: String!) {
        user(login: $user) {
          contributionCalendar {
            weeks {
              contributionDays {
                contributionCount
                date
              }
            }
          }
        }
      }
    """
    req = urllib.request.Request(
        "https://api.github.com/graphql",
        data=json.dumps({"query": query, "variables": {"user": USER}}).encode(),
        headers={"Authorization": f"bearer {TOKEN}",
                 "Content-Type": "application/json",
                 "User-Agent": "contrib-snake-action"},
        method="POST",
    )
    with urllib.request.urlopen(req, timeout=60) as resp:
        data = json.load(resp)
    days = {}
    for week in data["data"]["user"]["contributionCalendar"]["weeks"]:
        for d in week["contributionDays"]:
            days[d["date"]] = d["contributionCount"]
    # Fill any missing days with 0 across the window
    out = []
    d = start
    while d <= today:
        out.append(days.get(d.isoformat(), 0))
        d += timedelta(days=1)
    return out


def color_for(v, mx):
    if v == 0:
        return "#3a120c"
    t = (v / mx) ** 0.6 if mx else 0
    idx = min(int(t * (len(NEON) - 1)), len(NEON) - 2)
    t2 = (t * (len(NEON) - 1)) - idx
    c1 = tuple(int(NEON[idx][i:i + 2], 16) for i in (1, 3, 5))
    c2 = tuple(int(NEON[idx + 1][i:i + 2], 16) for i in (1, 3, 5))
    return "#{:02x}{:02x}{:02x}".format(
        *(round(c1[i] + (c2[i] - c1[i]) * t2) for i in range(3)))


def build_svg(vals):
    mx = max(vals) or 1
    n = len(vals)
    width = n * (CELL * 0.62) + 40
    height = CELL * mx + 60
    pts = []
    for i, v in enumerate(vals):
        h = max(v, 1) * CELL
        x = 20 + i * (CELL * 0.62)
        y = height - 30 - h
        pts.append((x, y, v))
    path = "M{:.1f} {:.1f}".format(pts[0][0], height - 30)
    for x, y, v in pts:
        if v > 0:
            path += f" L{x:.1f} {y:.1f}"
        else:
            path += f" L{x:.1f} {height - 30}"
    # build rounded segments (each day a bar) for a clean snake look
    bars = []
    for i, (x, y, v) in enumerate(pts):
        w = CELL * 0.56
        bars.append(f'<rect x="{x - w/2:.1f}" y="{y:.1f}" width="{w:.1f}" '
                    f'height="{max(v * CELL, 2):.1f}" rx="2" fill="{color_for(v, mx)}">'
                    f'<animate attributeName="height" values="2;{v * CELL:.1f};2" '
                    f'dur="1.6s" begin="{i * 0.012:.2f}s" repeatCount="indefinite"/></rect>')
    total = sum(vals)
    return (
        f'<svg width="{width:.0f}" height="{height:.0f}" '
        f'viewBox="0 0 {width:.0f} {height:.0f}" '
        f'xmlns="http://www.w3.org/2000/svg">'
        f'<defs><filter id="glow" x="-30%" y="-30%" width="160%" height="160%">'
        f'<feGaussianBlur stdDeviation="2.4" result="b"/>'
        f'<feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter></defs>'
        f'<rect width="100%" height="100%" fill="#3a120c"/>'
        f'<text x="20" y="24" font-family="\'Segoe UI\',Arial,sans-serif" font-size="14" '
        f'font-weight="700" fill="#ffd9b0">{USER}</text>'
        f'<text x="{width - 20:.0f}" y="24" text-anchor="end" font-family="monospace" '
        f'font-size="12" fill="#fff3ea">{total} contributions in {n} days</text>'
        + "".join(bars) + "</svg>"
    )


def main():
    if not TOKEN:
        print("GITHUB_TOKEN missing", file=sys.stderr)
        sys.exit(1)
    vals = fetch()
    svg = build_svg(vals)
    html = ("<!DOCTYPE html><html><head><meta charset='utf-8'>"
            "<style>body{margin:0;background:#1a100c}svg{display:block}"
            "max-width:100%;height:auto}</style></head><body>"
            + svg + "</body></html>")
    with open("contrib.html", "w", encoding="utf-8") as f:
        f.write(html)
    print(f"contrib.html written ({len(vals)} days, {sum(vals)} contributions)")


if __name__ == "__main__":
    main()
