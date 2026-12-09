#!/usr/bin/env python3
"""Builds the profile README's SVG art (dark and light versions) into this folder.

No dependencies: run `python3 assets/build.py` from the repo root after editing.
Everything is plain SVG with CSS animation inside the file, so it works on GitHub
(no JavaScript, no external fonts or images) and stops moving for people who ask
their system for reduced motion. Colours are the portfolio's Night Signal palette.
"""
import json, os
import math
from pathlib import Path
from xml.sax.saxutils import escape

OUT = Path(__file__).parent

THEMES = {
    "dark": {
        "bg": "#0A0A14", "panel": "#0D0E15", "line": "#1E2030",
        "text": "#FFFFFF", "muted": "#B7BCC8", "accent": "#FCEE0A",
        "cyan": "#00F0FF", "violet": "#7A2EE8", "magenta": "#FF2E9C", "yellow": "#FCEE0A",
    },
    "light": {
        "bg": "#F5F6FB", "panel": "#FFFFFF", "line": "#D9DCE6",
        "text": "#0A0A14", "muted": "#3F4454", "accent": "#C8126F",
        "cyan": "#00808F", "violet": "#6A22D6", "magenta": "#C8126F", "yellow": "#8A6D00",
    },
}

SANS = "'Segoe UI', 'Helvetica Neue', Arial, sans-serif"
MONO = "ui-monospace, SFMono-Regular, Menlo, Consolas, 'Liberation Mono', monospace"
REDUCED = "@media (prefers-reduced-motion: reduce){ * { animation: none !important; } }"


def write(name, svg):
    (OUT / name).write_text(svg.strip() + "\n", encoding="utf-8")
    print("wrote", name)


# ---------------------------------------------------------------- header ----
def header(t, theme):
    W, H = 1200, 300
    cx, cy = 930, 150
    rings = []
    # Rings of dots, squashed into a tunnel and spinning alternately, like the site's vortex
    for i in range(9):
        r = 22 + i * 15
        n = 10 + i * 4
        col = t["cyan"] if i < 3 else t["violet"] if i < 6 else t["magenta"]
        size = 1.6 + i * 0.28
        op = 0.95 - i * 0.07
        dots = "".join(
            f'<circle cx="{cx + r * math.cos(2 * math.pi * k / n):.1f}" cy="{cy + r * math.sin(2 * math.pi * k / n):.1f}" r="{size:.2f}"/>'
            for k in range(n)
        )
        dur = 14 + i * 5
        direction = "normal" if i % 2 == 0 else "reverse"
        rings.append(
            f'<g class="ring" style="animation-duration:{dur}s;animation-direction:{direction}" fill="{col}" opacity="{op:.2f}">{dots}</g>'
        )
    glow_op = "0.35" if theme == "dark" else "0.18"
    return f"""
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" aria-labelledby="t d">
  <title id="t">Juan Naranjo</title>
  <desc id="d">Cloud, full-stack and security developer in Toronto, open to full-time roles from January 2027.</desc>
  <defs>
    <radialGradient id="core" cx="0.5" cy="0.5" r="0.5">
      <stop offset="0" stop-color="{t['cyan']}" stop-opacity="{glow_op}"/>
      <stop offset="0.5" stop-color="{t['violet']}" stop-opacity="0.18"/>
      <stop offset="1" stop-color="{t['violet']}" stop-opacity="0"/>
    </radialGradient>
    <linearGradient id="bar" x1="0" x2="1">
      <stop offset="0" stop-color="{t['cyan']}"/><stop offset="1" stop-color="{t['magenta']}"/>
    </linearGradient>
    <linearGradient id="scan" x1="0" x2="0" y1="0" y2="1">
      <stop offset="0" stop-color="{t['cyan']}" stop-opacity="0"/>
      <stop offset="0.5" stop-color="{t['cyan']}" stop-opacity="0.12"/>
      <stop offset="1" stop-color="{t['cyan']}" stop-opacity="0"/>
    </linearGradient>
    <clipPath id="frame"><rect width="{W}" height="{H}" rx="18"/></clipPath>
    <clipPath id="barclip"><rect x="0" y="214" width="300" height="13"/></clipPath>
  </defs>
  <style>
    .ring {{ transform-origin: {cx}px {cy}px; animation: spin linear infinite; }}
    @keyframes spin {{ to {{ transform: rotate(360deg); }} }}
    .breathe {{ transform-origin: {cx}px {cy}px; animation: breathe 6s ease-in-out infinite; }}
    @keyframes breathe {{ 50% {{ transform: scale(1.06); }} }}
    .scan {{ animation: scan 7s linear infinite; }}
    @keyframes scan {{ from {{ transform: translateY(-80px); }} to {{ transform: translateY({H}px); }} }}
    .glint {{ animation: glint 4.5s ease-in-out infinite; }}
    @keyframes glint {{ 0% {{ transform: translateX(-60px); }} 60%,100% {{ transform: translateX(330px); }} }}
    .name {{ font-family: {SANS}; font-style: italic; font-weight: 800; letter-spacing: -1px; }}
    .sub {{ font-family: {SANS}; font-weight: 500; }}
    {REDUCED}
  </style>
  <g clip-path="url(#frame)">
    <rect width="{W}" height="{H}" fill="{t['bg']}"/>
    <rect x="0" y="0" width="{W}" height="80" fill="url(#scan)" class="scan"/>
    <circle cx="{cx}" cy="{cy}" r="150" fill="url(#core)"/>
    <g transform="translate({cx} {cy}) scale(1 0.62) translate({-cx} {-cy})">
      <g class="breathe">{''.join(rings)}</g>
    </g>
    <g transform="translate(64 0)">
      <text class="name" x="0" y="122" font-size="78" fill="{t['text']}">JUAN</text>
      <text class="name" x="0" y="200" font-size="78" fill="{t['accent']}">NARANJO</text>
      <g clip-path="url(#barclip)">
        <rect x="0" y="218" width="300" height="5" fill="url(#bar)"/>
        <rect x="0" y="216" width="40" height="9" fill="#FFFFFF" opacity="0.55" class="glint"/>
      </g>
      <text class="sub" x="0" y="262" font-size="22" fill="{t['muted']}">Cloud · Full-stack · Security  ·  Toronto, open January 2027</text>
    </g>
    <rect x="0.5" y="0.5" width="{W - 1}" height="{H - 1}" rx="18" fill="none" stroke="{t['line']}"/>
  </g>
</svg>"""


# ---------------------------------------------------------------- typing ----
PHRASES = [
    ("cyan", "Cloud & DevOps: Terraform on AWS, k3s, Docker, GitHub Actions"),
    ("yellow", "Full-stack: React, TypeScript, Node, MySQL, Python"),
    ("magenta", "Security: Security+, TryHackMe top 4%, ransomware recovery"),
]


def typing(t, theme):
    W, H = 1200, 56
    fs = 22
    cw = fs * 0.6  # monospace advance, close enough across fonts: the cover is wider than the text
    T = 15.0  # seconds for the full cycle
    win = 100 / len(PHRASES)
    css, groups = [], []
    for i, (key, text) in enumerate(PHRASES):
        a, b = i * win, (i + 1) * win
        L = len(text) * cw + 30
        n = len(text)
        typed, hold = a + win * 0.42, b - win * 0.14
        vis = (
            f"@keyframes v{i} {{ 0% {{ opacity: {1 if i == 0 else 0}; }} "
            + (f"{a:.2f}% {{ opacity: 0; }} {a + 0.01:.2f}% {{ opacity: 1; }} " if i else "")
            + f"{b - 0.01:.2f}% {{ opacity: 1; }} {b:.2f}% {{ opacity: 0; }} 100% {{ opacity: 0; }} }}"
        )
        mov = (
            f"@keyframes m{i} {{ 0%, {a:.2f}% {{ transform: translateX(0); animation-timing-function: steps({n}, end); }} "
            f"{typed:.2f}% {{ transform: translateX({L:.0f}px); }} "
            f"{hold:.2f}% {{ transform: translateX({L:.0f}px); animation-timing-function: steps({max(1, n // 3)}, end); }} "
            f"{b:.2f}%, 100% {{ transform: translateX(0); }} }}"
        )
        css += [vis, mov, f".p{i} {{ animation: v{i} {T}s linear infinite; }} .c{i} {{ animation: m{i} {T}s linear infinite; }}"]
        groups.append(
            f'<g class="p{i}"><text x="58" y="36" fill="{t[key]}">{escape(text)}</text>'
            f'<g class="c{i}"><rect x="56" y="8" width="{W}" height="40" fill="{t["bg"]}"/>'
            f'<rect x="57" y="14" width="11" height="26" fill="{t[key]}" class="caret"/></g></g>'
        )
    return f"""
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" aria-labelledby="t">
  <title id="t">{escape(' / '.join(p for _, p in PHRASES))}</title>
  <style>
    text {{ font-family: {MONO}; font-size: {fs}px; font-weight: 600; }}
    .caret {{ animation: blink 1s steps(1) infinite; }}
    @keyframes blink {{ 50% {{ opacity: 0; }} }}
    {' '.join(css)}
    @media (prefers-reduced-motion: reduce) {{ * {{ animation: none !important; }} .p1, .p2 {{ opacity: 0; }} .c0 {{ transform: translateX({W}px); }} }}
  </style>
  <rect width="{W}" height="{H}" rx="10" fill="{t['bg']}"/>
  <text x="26" y="36" fill="{t['muted']}">&gt;</text>
  {''.join(groups)}
  <rect x="0.5" y="0.5" width="{W - 1}" height="{H - 1}" rx="10" fill="none" stroke="{t['line']}"/>
</svg>"""


# --------------------------------------------------------------- divider ----
def divider(t, theme):
    W, H = 1200, 16
    return f"""
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="presentation" aria-hidden="true">
  <defs>
    <linearGradient id="g" x1="0" x2="1">
      <stop offset="0" stop-color="{t['cyan']}" stop-opacity="0"/>
      <stop offset="0.2" stop-color="{t['cyan']}"/>
      <stop offset="0.5" stop-color="{t['violet']}"/>
      <stop offset="0.8" stop-color="{t['magenta']}"/>
      <stop offset="1" stop-color="{t['magenta']}" stop-opacity="0"/>
    </linearGradient>
    <linearGradient id="p" x1="0" x2="1">
      <stop offset="0" stop-color="#FFFFFF" stop-opacity="0"/>
      <stop offset="0.5" stop-color="#FFFFFF" stop-opacity="0.9"/>
      <stop offset="1" stop-color="#FFFFFF" stop-opacity="0"/>
    </linearGradient>
  </defs>
  <style>
    .pk {{ animation: run 5s ease-in-out infinite; }}
    @keyframes run {{ 0% {{ transform: translateX(-140px); }} 70%, 100% {{ transform: translateX({W}px); }} }}
    {REDUCED}
  </style>
  <rect x="0" y="7" width="{W}" height="2" fill="url(#g)"/>
  <rect x="0" y="6" width="120" height="4" rx="2" fill="url(#p)" class="pk" opacity="{0.9 if theme == 'dark' else 0.5}"/>
  <rect x="{W / 2 - 5}" y="3" width="10" height="10" fill="{t['bg']}" stroke="{t['yellow']}" stroke-width="2" transform="rotate(45 {W / 2} 8)"/>
</svg>"""


# ------------------------------------------------------------------ tech ----
TECH = [
    ("cyan", "CLOUD & INFRASTRUCTURE", ["AWS", "Terraform", "Docker", "Kubernetes (k3s)", "Hostinger VPS", "Linux", "NGINX", "GitHub Actions"]),
    ("yellow", "LANGUAGES & FRAMEWORKS", ["TypeScript", "JavaScript", "Python", "React", "Node", "Express", "SQL (MySQL)"]),
    ("magenta", "SECURITY", ["IAM least privilege", "Secrets management", "CIS benchmarks", "Web security testing", "TLS & hardening"]),
]


ICONS = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "icons.json")))
# Brand logos: Simple Icons (CC0). Security and AWS glyphs are drawn here.


def icon(item, col):
    from logos import has_logo, logo_tile
    if has_logo(item):
        return logo_tile(item, 9, 5, 24)
    ic = ICONS.get(item)
    if not ic:
        return ""
    if ic["mode"] == "fill":
        return f'<path transform="translate(14 8) scale(0.75)" d="{ic["d"]}" fill="{col}"/>'
    return (f'<path transform="translate(14 8) scale(0.75)" d="{ic["d"]}" fill="none" stroke="{col}" '
            f'stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>')


def tech(t, theme):
    W = 1200
    fs, cw, ph, gap = 15, 9.0, 34, 10
    y, rows = 18, []
    for key, label, items in TECH:
        col = t[key]
        rows.append(f'<text class="lab" x="24" y="{y + 12}" fill="{col}">{escape(label)}</text>')
        y += 26
        x = 24
        for item in items:
            ico = icon(item, col)
            w = len(item) * cw + 30 + (26 if ico else 0)
            if x + w > W - 24:
                x, y = 24, y + ph + gap
            fill_op = "0.12" if theme == "dark" else "0.08"
            rows.append(
                f'<g transform="translate({x:.0f} {y})">'
                f'<path d="M0 0 H{w - 8:.0f} L{w:.0f} 8 V{ph} H0 Z" fill="{col}" fill-opacity="{fill_op}" stroke="{col}" stroke-opacity="0.55"/>'
                f'<rect x="0" y="0" width="3" height="{ph}" fill="{col}"/>'
                f'{ico}<text class="chip" x="{42 if ico else 16}" y="{ph / 2 + 5:.0f}" fill="{t["text"]}">{escape(item)}</text></g>'
            )
            x += w + gap
        y += ph + 22
    H = y
    alt = "; ".join(f"{label.title()}: {', '.join(items)}" for _, label, items in TECH)
    return f"""
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" aria-labelledby="t">
  <title id="t">{escape(alt)}</title>
  <style>
    .lab {{ font-family: {SANS}; font-style: italic; font-weight: 800; font-size: 14px; letter-spacing: 1.5px; }}
    .chip {{ font-family: {MONO}; font-size: {fs}px; font-weight: 600; }}
  </style>
  <rect width="{W}" height="{H}" rx="14" fill="{t['panel']}"/>
  <rect x="0.5" y="0.5" width="{W - 1}" height="{H - 1}" rx="14" fill="none" stroke="{t['line']}"/>
  {''.join(rows)}
</svg>"""


# ---------------------------------------------------------------- footer ----
def footer(t, theme):
    W, H = 1200, 90
    return f"""
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="presentation" aria-hidden="true">
  <defs>
    <linearGradient id="f" x1="0" x2="1">
      <stop offset="0" stop-color="{t['magenta']}"/><stop offset="0.5" stop-color="{t['violet']}"/><stop offset="1" stop-color="{t['cyan']}"/>
    </linearGradient>
  </defs>
  <style>
    .w1 {{ animation: drift 9s ease-in-out infinite alternate; }}
    .w2 {{ animation: drift 13s ease-in-out infinite alternate-reverse; }}
    @keyframes drift {{ to {{ transform: translateX(-120px); }} }}
    {REDUCED}
  </style>
  <path class="w1" d="M-200 50 C 100 10, 300 90, 600 50 S 1100 10, 1400 50 V{H} H-200 Z" fill="url(#f)" opacity="0.35"/>
  <path class="w2" d="M-200 62 C 150 30, 350 100, 650 62 S 1150 30, 1450 62 V{H} H-200 Z" fill="url(#f)" opacity="0.6"/>
</svg>"""


for theme, t in THEMES.items():
    write(f"header-{theme}.svg", header(t, theme))
    write(f"typing-{theme}.svg", typing(t, theme))
    write(f"divider-{theme}.svg", divider(t, theme))
    write(f"stack-{theme}.svg", tech(t, theme))
    # footer art now lives in intro.py (outro + waves)
