#!/usr/bin/env python3
"""Builds the animated SVGs used in the profile README.

    python3 assets/build.py

Writes header-dark.svg, header-light.svg, stats-dark.svg and stats-light.svg
next to this file. App icons are read from assets/icons and embedded, because
an SVG shown through <img> can't load other files.
"""
import base64
import math
from pathlib import Path

HERE = Path(__file__).parent

THEMES = {
    "dark": dict(bg="#0b0d12", surface="#12151c", line="#232835", text="#eceef3",
                 muted="#a1a7b3", accent="#6ea8ff", accent2="#a78bfa", glow=0.30, grid=0.10),
    "light": dict(bg="#ffffff", surface="#ffffff", line="#e4e4de", text="#15171c",
                  muted="#5d626d", accent="#2563eb", accent2="#7c3aed", glow=0.16, grid=0.12),
}

FONT = "-apple-system, BlinkMacSystemFont, 'Segoe UI', 'Helvetica Neue', Helvetica, Arial, sans-serif"

PHRASES = [
    "I build mobile apps and ship them.",
    "Flutter · Swift · Kotlin · Node.js · Go",
    "Four apps on the App Store, built alone",
    "6+ years · Denizli, Turkey",
]

APPS = ["sporsepeti", "onyra", "bakeworth", "habitfold", "dhikr-lock"]
WORK = ["Remote", "Hybrid", "On-site"]
CX, CY = 1005, 172


def icon_uri(name):
    data = (HERE / "icons" / f"{name}.png").read_bytes()
    return "data:image/png;base64," + base64.b64encode(data).decode()


def header(t):
    cycle = 3 * len(PHRASES)
    share = 100 / len(PHRASES)
    phrase_css = f"""
    .ph {{ opacity: 0; animation: ph {cycle}s ease-in-out infinite both; }}
    @keyframes ph {{
      0% {{ opacity: 0; transform: translateY(12px); }}
      {share * .12:.2f}% {{ opacity: 1; transform: translateY(0); }}
      {share * .82:.2f}% {{ opacity: 1; transform: translateY(0); }}
      {share * .97:.2f}% {{ opacity: 0; transform: translateY(-12px); }}
      100% {{ opacity: 0; transform: translateY(-12px); }}
    }}"""
    phrases = "\n".join(
        f'<text class="ph{" first" if i == 0 else ""}" style="animation-delay:{i * 3}s" x="94" y="252" '
        f'font-size="24" fill="{t["muted"]}">{p}</text>'
        for i, p in enumerate(PHRASES)
    )

    # Five app icons on a pentagon around the rings, each bobbing on its own beat.
    size, radius = 90, 106
    spots = []
    for i in range(len(APPS)):
        a = math.radians(-90 + i * 360 / len(APPS))
        spots.append((round(CX + radius * math.cos(a) - size / 2), round(CY + radius * math.sin(a) - size / 2), (-5, 4, -3, 5, -4)[i]))
    icons = []
    for i, (name, (x, y, rot)) in enumerate(zip(APPS, spots)):
        h = size / 2
        icons.append(f"""
      <g class="bob" style="animation-delay:{-i * 1.1}s">
        <g transform="rotate({rot} {x + h} {y + h})">
          <rect x="{x + 2}" y="{y + 7}" width="{size}" height="{size}" rx="21" fill="#000" opacity=".18" filter="url(#soft)"/>
          <image href="{icon_uri(name)}" x="{x}" y="{y}" width="{size}" height="{size}" clip-path="url(#r{i})"/>
          <rect x="{x}" y="{y}" width="{size}" height="{size}" rx="21" fill="none" stroke="{t['line']}" stroke-opacity=".6"/>
        </g>
      </g>""")
    clips = "".join(
        f'<clipPath id="r{i}"><rect x="{x}" y="{y}" width="{size}" height="{size}" rx="21"/></clipPath>'
        for i, (x, y, _) in enumerate(spots)
    )
    chips = "".join(
        f'<rect x="{64 + i * 124}" y="274" width="112" height="40" rx="8" fill="{t["text"]}" fill-opacity=".04" stroke="{t["line"]}"/>'
        f'<text x="{120 + i * 124}" y="300" text-anchor="middle" font-size="18.5" font-weight="600" fill="{t["text"]}" fill-opacity=".8">{w}</text>'
        for i, w in enumerate(WORK)
    )

    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="340" viewBox="0 0 1200 340" font-family="{FONT}">
  <title>Emirhan Selim Uzun · Senior Flutter Developer</title>
  <defs>
    <radialGradient id="g1"><stop offset="0" stop-color="{t['accent']}" stop-opacity="{t['glow']}"/><stop offset="1" stop-color="{t['accent']}" stop-opacity="0"/></radialGradient>
    <radialGradient id="g2"><stop offset="0" stop-color="{t['accent2']}" stop-opacity="{t['glow']}"/><stop offset="1" stop-color="{t['accent2']}" stop-opacity="0"/></radialGradient>
    <linearGradient id="title" x1="0" x2="1"><stop offset="0" stop-color="{t['accent']}"/><stop offset="1" stop-color="{t['accent2']}"/></linearGradient>
    <linearGradient id="btn" x1="0" x2="1"><stop offset="0" stop-color="#2563eb"/><stop offset="1" stop-color="#7c3aed"/></linearGradient>
    <linearGradient id="fade" x1="0" x2="1"><stop offset=".35" stop-color="#fff" stop-opacity="0"/><stop offset="1" stop-color="#fff" stop-opacity="1"/></linearGradient>
    <pattern id="dots" width="22" height="22" patternUnits="userSpaceOnUse"><circle cx="2" cy="2" r="1.3" fill="{t['text']}" opacity="{t['grid']}"/></pattern>
    <mask id="gridmask"><rect width="1200" height="340" fill="url(#fade)"/></mask>
    <clipPath id="card"><rect x="1" y="1" width="1198" height="338" rx="26"/></clipPath>
    <filter id="soft" x="-30%" y="-30%" width="160%" height="160%"><feGaussianBlur stdDeviation="8"/></filter>
    {clips}
  </defs>
  <style>
    .up {{ animation: up .9s cubic-bezier(.2,.7,.2,1) both; }}
    @keyframes up {{ from {{ opacity: 0; transform: translateY(18px); }} to {{ opacity: 1; transform: none; }} }}
    .drift1 {{ animation: d1 16s ease-in-out infinite alternate; }}
    .drift2 {{ animation: d2 19s ease-in-out infinite alternate; }}
    @keyframes d1 {{ to {{ transform: translate(120px, 40px); }} }}
    @keyframes d2 {{ to {{ transform: translate(-140px, -30px); }} }}
    .bob {{ animation: bob 5.6s ease-in-out infinite; }}
    @keyframes bob {{ 0%, 100% {{ transform: translateY(0); }} 50% {{ transform: translateY(-9px); }} }}
    .spin {{ transform-origin: {CX}px {CY}px; animation: spin 40s linear infinite; }}
    .spin2 {{ transform-origin: {CX}px {CY}px; animation: spin 26s linear infinite reverse; }}
    @keyframes spin {{ to {{ transform: rotate(360deg); }} }}
    .pulse {{ transform-origin: 84px 59px; animation: pulse 2.2s ease-out infinite; }}
    @keyframes pulse {{ from {{ opacity: .55; transform: scale(1); }} to {{ opacity: 0; transform: scale(2.8); }} }}
    .nudge {{ animation: nudge 1.6s ease-in-out infinite; }}
    @keyframes nudge {{ 0%, 100% {{ transform: translateX(0); }} 50% {{ transform: translateX(6px); }} }}
    .shine {{ animation: shine 3.2s ease-in-out infinite; }}
    @keyframes shine {{ 0%, 70%, 100% {{ fill-opacity: 0; }} 80% {{ fill-opacity: .18; }} }}
    {phrase_css}
    @media (prefers-reduced-motion: reduce) {{
      .drift1, .drift2, .bob, .spin, .spin2, .pulse, .nudge, .shine {{ animation: none; }}
      .ph {{ animation: none; opacity: 0; }} .ph.first {{ opacity: 1; }}
    }}
  </style>

  <g clip-path="url(#card)">
    <rect width="1200" height="340" fill="{t['bg']}"/>
    <circle class="drift1" cx="230" cy="40" r="340" fill="url(#g1)"/>
    <circle class="drift2" cx="1010" cy="320" r="360" fill="url(#g2)"/>
    <rect width="1200" height="340" fill="url(#dots)" mask="url(#gridmask)"/>

    <g class="spin" fill="none" stroke="{t['accent']}" stroke-opacity=".35">
      <circle cx="{CX}" cy="{CY}" r="162" stroke-dasharray="2 10" stroke-width="2" stroke-linecap="round"/>
      <circle cx="{CX + 162}" cy="{CY}" r="5" fill="{t['accent']}" fill-opacity=".9" stroke="none"/>
    </g>
    <g class="spin2" fill="none" stroke="{t['accent2']}" stroke-opacity=".25">
      <circle cx="{CX}" cy="{CY}" r="58" stroke-dasharray="1 7" stroke-width="2" stroke-linecap="round"/>
      <circle cx="{CX}" cy="{CY - 58}" r="4" fill="{t['accent2']}" fill-opacity=".9" stroke="none"/>
    </g>
    {''.join(icons)}

    <g class="up" style="animation-delay:.05s">
      <rect x="64" y="40" width="200" height="38" rx="8" fill="{t['accent']}" fill-opacity=".10" stroke="{t['accent']}" stroke-opacity=".35"/>
      <circle class="pulse" cx="84" cy="59" r="5" fill="#22c55e"/>
      <circle cx="84" cy="59" r="5.5" fill="#22c55e"/>
      <text x="99" y="65" font-size="17" font-weight="600" fill="{t['accent']}">Open to new roles</text>
    </g>
    <text class="up" style="animation-delay:.18s" x="61" y="146" font-size="60" font-weight="800" letter-spacing="-1.6" fill="{t['text']}">Emirhan Selim Uzun</text>
    <text class="up" style="animation-delay:.32s" x="64" y="198" font-size="35" font-weight="700" letter-spacing="-.6" fill="url(#title)">Senior Flutter Developer</text>
    <g class="up" style="animation-delay:.5s">
      <text x="64" y="252" font-size="24" font-weight="700" fill="{t['accent']}">›</text>
      {phrases}
    </g>
    <g class="up" style="animation-delay:.65s">{chips}</g>
    <g class="up" style="animation-delay:.8s">
      <rect x="448" y="274" width="212" height="40" rx="8" fill="url(#btn)"/>
      <rect x="448" y="274" width="212" height="40" rx="8" fill="#fff" fill-opacity="0" class="shine"/>
      <text x="468" y="300" font-size="18.5" font-weight="700" fill="#fff">View portfolio</text>
      <g class="nudge"><path d="M611 294h22m-8-8 8 8-8 8" fill="none" stroke="#fff" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round"/></g>
    </g>
  </g>
  <rect x="1" y="1" width="1198" height="338" rx="26" fill="none" stroke="{t['line']}"/>
</svg>
"""


STATS = [
    ("6+", "years building mobile apps"),
    ("478", "merged PRs at Sporsepeti"),
    ("4", "apps on the App Store"),
    ("34", "languages in a single app"),
]


def stats(t):
    w, gap, x0 = 285, 20, 0
    tiles = []
    for i, (num, label) in enumerate(STATS):
        x = x0 + i * (w + gap)
        cx = x + w / 2
        tiles.append(f"""
    <g class="up" style="animation-delay:{.12 * i + .1:.2f}s">
      <rect x="{x + .5}" y=".5" width="{w - 1}" height="139" rx="20" fill="{t['surface']}" stroke="{t['line']}"/>
      <text x="{cx}" y="72" text-anchor="middle" font-size="50" font-weight="800" letter-spacing="-1" fill="url(#num)">{num}</text>
      <text x="{cx}" y="110" text-anchor="middle" font-size="19" fill="{t['muted']}">{label}</text>
    </g>""")
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="140" viewBox="0 0 1200 140" font-family="{FONT}">
  <title>6+ years · 478 merged PRs at Sporsepeti · 4 apps on the App Store · 34 languages in a single app</title>
  <defs><linearGradient id="num" x1="0" x2="1"><stop offset="0" stop-color="{t['accent']}"/><stop offset="1" stop-color="{t['accent2']}"/></linearGradient></defs>
  <style>
    .up {{ animation: up .8s cubic-bezier(.2,.7,.2,1) both; }}
    @keyframes up {{ from {{ opacity: 0; transform: translateY(14px); }} to {{ opacity: 1; transform: none; }} }}
    @media (prefers-reduced-motion: reduce) {{ .up {{ animation: none; }} }}
  </style>{''.join(tiles)}
</svg>
"""


for name, t in THEMES.items():
    (HERE / f"header-{name}.svg").write_text(header(t))
    (HERE / f"stats-{name}.svg").write_text(stats(t))
print("ok")
