#!/usr/bin/env python3
"""Builds the README intro: a status panel, contact buttons and certification badges
(dark and light). Each button and badge is its own image so it can carry its own link.
Run `python3 assets/intro.py` after editing.
"""
import base64
from pathlib import Path
from xml.sax.saxutils import escape

from cards import SANS, REDUCED, ICONS, tw, wrap

OUT = Path(__file__).parent / "intro"

T = {
    "dark": dict(panel="#0D0E15", line="#262A3D", text="#FFFFFF", muted="#B7BCC8", chip="#161827",
                 cyan="#00F0FF", yellow="#FCEE0A", magenta="#FF2E9C", green="#3FD07A", ink="#0A0A14"),
    "light": dict(panel="#FFFFFF", line="#D9DCE6", text="#0A0A14", muted="#3F4454", chip="#F3F4F8",
                  cyan="#00737F", yellow="#8A6D00", magenta="#C8126F", green="#1A7F37", ink="#0A0A14"),
}

G = {  # 24x24 stroke glyphs
    "pin": "M12 22s7-6.2 7-12a7 7 0 0 0-14 0c0 5.8 7 12 7 12z M12 12.5a2.5 2.5 0 1 0 0-5 2.5 2.5 0 0 0 0 5z",
    "cap": "M2 9l10-5 10 5-10 5z M6 11v5c2 2 10 2 12 0v-5 M22 9v6",
    "globe": "M12 3a9 9 0 1 0 0 18 9 9 0 0 0 0-18z M3 12h18 M12 3c3 3.2 3 14.8 0 18 M12 3c-3 3.2-3 14.8 0 18",
    "brief": "M4 8h16v12H4z M9 8V5h6v3 M4 13h16",
    "mail": "M3 6h18v12H3z M3 7l9 6 9-6",
    "cloud": "M7 18h10a4 4 0 0 0 .5-7.97A6 6 0 0 0 6.1 9.6 4.2 4.2 0 0 0 7 18z",
    "arrow": "M7 17L17 7 M9 7h8v8",
    "chat": "M4 5h16v11H9l-5 4z M8 9.5h8 M8 12.5h5",
    "shield": "M12 3l7 3v5c0 4.5-3 8-7 10-4-2-7-5.5-7-10V6z M9 12l2 2 4-4",
    "flag": "M5 21V4 M5 4h11l-2 4 2 4H5",
}


def glyph(name, x, y, col, s=1.0, w=2):
    return (f'<path transform="translate({x} {y}) scale({s})" d="{G[name]}" fill="none" stroke="{col}" '
            f'stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"/>')


def brand(name, x, y, col, s=1.0):
    return f'<path transform="translate({x} {y}) scale({s})" d="{ICONS[name]["d"]}" fill="{col}"/>'


def svg(w, h, title, body, css=""):
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" role="img" aria-labelledby="t">
  <title id="t">{escape(title)}</title>
  <style>
    text {{ font-family: {SANS}; }}
    .pulse {{ animation: pulse 2.4s ease-in-out infinite; }}
    @keyframes pulse {{ 50% {{ opacity: 0.3; }} }}
    .glint {{ animation: glint 7s ease-in-out infinite; }}
    @keyframes glint {{ 0% {{ transform: translateX(-200px); }} 55%, 100% {{ transform: translateX({w + 200}px); }} }}
    {css}
    {REDUCED}
  </style>
  {body}
</svg>
"""


# ------------------------------------------------------------------ panel ----
def panel(t):
    W, H = 1200, 262
    o = [f'<rect x="1" y="1" width="{W - 2}" height="{H - 2}" rx="14" fill="{t["panel"]}" stroke="{t["line"]}" stroke-width="1.5"/>',
         f'<linearGradient id="gl" x1="0" x2="1"><stop offset="0" stop-color="{t["cyan"]}" stop-opacity="0"/><stop offset="0.5" stop-color="{t["cyan"]}"/><stop offset="1" stop-color="{t["cyan"]}" stop-opacity="0"/></linearGradient>',
         f'<clipPath id="pc"><rect x="1" y="1" width="{W - 2}" height="{H - 2}" rx="14"/></clipPath>',
         f'<rect class="glint" clip-path="url(#pc)" x="0" y="1" width="200" height="2" fill="url(#gl)"/>']
    # kicker in three colours
    parts = [("CLOUD & DEVOPS", t["cyan"]), ("FULL-STACK DEVELOPER", t["yellow"]), ("SECURITY-MINDED", t["magenta"])]
    spans = []
    for i, (txt, col) in enumerate(parts):
        if i:
            spans.append(f'<tspan fill="{t["muted"]}">  ·  </tspan>')
        spans.append(f'<tspan fill="{col}">{escape(txt)}</tspan>')
    o.append(f'<text x="{W / 2}" y="50" text-anchor="middle" font-weight="800" font-size="15" letter-spacing="2.4" xml:space="preserve">{"".join(spans)}</text>')
    # tagline
    y = 98
    for ln in ("I build web applications, then build and secure", "the infrastructure they run on, as code."):
        o.append(f'<text x="{W / 2}" y="{y}" text-anchor="middle" font-weight="800" font-size="30" letter-spacing="-0.4" fill="{t["text"]}">{escape(ln)}</text>')
        y += 40
    # status chips, centred as a group
    chips = [("pin", "Toronto, ON", t["text"], False), ("chat", "English: CELPIP level 10", t["text"], False), ("dot", "Open to full-time roles from January 2027", t["green"], True)]
    widths = [tw(c[1], 16, True) + 52 for c in chips]
    total = sum(widths) + 12 * (len(chips) - 1)
    x = (W - total) / 2
    cy = y + 2
    for (g, label, col, hot), w in zip(chips, widths):
        stroke = col if hot else t["line"]
        o.append(f'<rect x="{x:.0f}" y="{cy}" width="{w:.0f}" height="36" rx="18" fill="{col if hot else t["chip"]}" fill-opacity="{0.12 if hot else 1}" stroke="{stroke}"/>')
        if g == "dot":
            o.append(f'<circle class="pulse" cx="{x + 22:.0f}" cy="{cy + 18}" r="5" fill="{col}"/>')
        else:
            o.append(glyph(g, x + 13, cy + 8, t["muted"], 0.82))
        o.append(f'<text x="{x + 38:.0f}" y="{cy + 24}" font-weight="700" font-size="16" fill="{col}">{escape(label)}</text>')
        x += w + 12
    o.append(f'<text x="{W / 2}" y="{cy + 66}" text-anchor="middle" font-size="16" fill="{t["muted"]}">'
             f'Hybrid, on-site or remote  ·  No sponsorship needed (Post-Graduation Work Permit)</text>')
    title = ("Cloud & DevOps · Full-Stack Developer · Security-minded. I build web applications, then build and secure "
             "the infrastructure they run on, as code. Toronto, ON · English: CELPIP level 10 · Open to full-time roles "
             "from January 2027. Hybrid, on-site or remote · No sponsorship needed (Post-Graduation Work Permit).")
    return svg(W, H, title, "".join(o))


# ---------------------------------------------------------------- buttons ----
JN_LOGO = ('<svg x="{x}" y="{y}" width="30" height="30" viewBox="0 0 64 64">'  # the portfolio's own monogram
           '<path d="M10 0h54v54L54 64H0V10z" fill="#070b1c"/>'
           '<path d="M10 1.5h52.5v51.9L53.4 62.5H1.5V10.6z" fill="none" stroke="#35d9ff" stroke-width="2.5" stroke-opacity=".7"/>'
           '<path d="M22 15v25l-4 6h-7" fill="none" stroke="#f3ea3a" stroke-width="6.5" stroke-linecap="square"/>'
           '<path d="M33 46V15l15 31V15" fill="none" stroke="#f3ea3a" stroke-width="6.5" stroke-linecap="square"/>'
           '<path d="M46 56h10" stroke="#ff4d94" stroke-width="3"/></svg>')


def contact_logo(name, x, y):
    if name == "portfolio":
        return JN_LOGO.format(x=x, y=y)
    if name == "linkedin":
        return (f'<g transform="translate({x} {y})"><rect width="30" height="30" rx="5" fill="#0A66C2"/>'
                '<rect x="6" y="12" width="4.2" height="12" fill="#FFFFFF"/><circle cx="8.1" cy="7.6" r="2.5" fill="#FFFFFF"/>'
                '<path d="M13 12h4v1.8c.7-1.3 2.2-2.2 4.2-2.2 3.4 0 4.6 2.1 4.6 5.6V24h-4.2v-6c0-1.6-.4-2.9-2.1-2.9s-2.4 1.3-2.4 3V24H13z" fill="#FFFFFF"/></g>')
    return (f'<rect x="{x}" y="{y}" width="30" height="30" rx="7" fill="#FFFFFF"/>'
            f'<path transform="translate({x + 4} {y + 4}) scale(0.92)" d="{ICONS["protonmail"]["d"]}" fill="#6D4AFF"/>')


BUTTONS = [
    ("portfolio", "globe", "Portfolio", "juanpnaranjo.com", "yellow", True),
    ("linkedin", "brief", "LinkedIn", "Juan Naranjo", "cyan", False),
    ("email", "mail", "Email", "juan@juanpnaranjo.com", "magenta", False),
]


def button(t, b):
    _, g, label, value, colk, solid = b
    W, H = 390, 64
    col = t[colk]
    fg = t["ink"] if solid else col
    fill = f'fill="{col}"' if solid else f'fill="{col}" fill-opacity="0.08"'
    o = [f'<path d="M1 1 H{W - 16} L{W - 1} 16 V{H - 1} H1 Z" {fill} stroke="{col}" stroke-width="2"/>']
    if solid:  # the site's primary button is yellow on both themes
        o[0] = f'<path d="M1 1 H{W - 16} L{W - 1} 16 V{H - 1} H1 Z" fill="#FCEE0A" stroke="#FCEE0A" stroke-width="2"/>'
        fg = "#0A0A14"
    o.append(contact_logo(b[0], 16, 17))
    o.append(f'<text x="56" y="39" font-size="19" fill="{fg}" xml:space="preserve"><tspan font-weight="800">{escape(label)}</tspan>  {escape(value)}</text>')
    o.append(glyph("arrow", W - 44, 21, fg, 0.9))
    return svg(W, H, f"{label}: {value}", "".join(o))


# ------------------------------------------------------------------ certs ----
def _stroke(d, c, w=2.2):
    return f'<path d="{d}" fill="none" stroke="{c}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"/>'


CERT_ICONS = {  # 24x24, drawn here
    "aws": lambda c: _stroke("M7 17h10a4 4 0 0 0 .5-7.97A6 6 0 0 0 6.1 8.6 4.2 4.2 0 0 0 7 17z", c)
                     + _stroke("M8 20.5c2.6 1.4 5.4 1.4 8 0 M14.5 19.6l1.6.9-.6 1.6", c, 1.8),
    "security": lambda c: _stroke("M12 2.5l8 3.2v5.6c0 5-3.4 8.8-8 10.7-4.6-1.9-8-5.7-8-10.7V5.7z", c)
                          + _stroke("M12 8v7 M8.5 11.5h7", c, 2.6),
    "azure": lambda c: f'<path d="M10.5 3h4.2L21 21h-5.2L13 13.4 9.4 21H3z" fill="{c}" fill-opacity="0.85"/>'
                       + _stroke("M9 17h7", "#FFFFFF", 1.6),
    "thm": lambda c: _stroke("M4 18.5V10a8 8 0 0 1 16 0v8.5 M4 18.5h16", c)
                     + _stroke("M8.5 11l2.5 2-2.5 2 M13 15.5h3", c, 2),
}


CERTS = [
    ("aws", "AWS", "#FF9900", "AWS CERTIFIED", "Solutions Architect", "Associate · SAA-C03"),
    ("security", "Sec+", "#E4002B", "COMPTIA", "Security+", "Verified on Credly"),
    ("azure", "AZ", "#0078D4", "MICROSOFT", "Azure Fundamentals", "AZ-900 · verified on Credly"),
    ("thm", "THM", "#E0362F", "TRYHACKME", "Top 4%", "76 rooms · 12 badges"),
]


def cert(t, c, theme):
    _, logo, brand_col, issuer, name, sub = c
    W, H = 290, 96
    o = [f'<rect x="1" y="1" width="{W - 2}" height="{H - 2}" rx="12" fill="{t["panel"]}" stroke="{t["line"]}" stroke-width="1.5"/>',
         f'<rect x="1" y="12" width="4" height="{H - 24}" rx="2" fill="{brand_col}"/>']
    # the real badge (earned and verifiable on Credly) or, for TryHackMe, its real logo
    png = OUT / "src" / f"{c[0]}.png"
    if png.exists():
        data = base64.b64encode(png.read_bytes()).decode()
        o.append(f'<image x="14" y="11" width="74" height="74" href="data:image/png;base64,{data}"/>')
    else:
        o.append(f'<rect x="16" y="14" width="68" height="68" rx="14" fill="#212C42"/>')
        o.append(f'<path transform="translate(29 27) scale(1.75)" d="{ICONS["tryhackme"]["d"]}" fill="#FFFFFF"/>')
    o.append(f'<text x="100" y="34" font-weight="800" font-size="13" letter-spacing="1.4" fill="{t["muted"]}">{escape(issuer)}</text>')
    size = 20
    while tw(name, size, True) > W - 100 - 12 and size > 15:
        size -= 1
    o.append(f'<text x="100" y="59" font-weight="800" font-size="{size}" fill="{t["text"]}">{escape(name)}</text>')
    o.append(f'<text x="100" y="82" font-size="15" fill="{t["muted"]}">{escape(sub)}</text>')
    return svg(W, H, f"{issuer.title()} {name}, {sub}", "".join(o))


# ----------------------------------------------------------------- outro ----
def outro(t):
    W, H = 1200, 270
    o = [f'<path d="M1 1 H{W - 30} L{W - 1} 30 V{H - 1} H1 Z" fill="{t["panel"]}" stroke="{t["line"]}" stroke-width="1.5"/>',
         f'<path d="M{W - 30} 1 L{W - 1} 30" stroke="{t["magenta"]}" stroke-width="2"/>',
         f'<linearGradient id="gl" x1="0" x2="1"><stop offset="0" stop-color="{t["magenta"]}" stop-opacity="0"/><stop offset="0.5" stop-color="{t["magenta"]}"/><stop offset="1" stop-color="{t["magenta"]}" stop-opacity="0"/></linearGradient>',
         f'<clipPath id="pc"><path d="M1 1 H{W - 30} L{W - 1} 30 V{H - 1} H1 Z"/></clipPath>',
         f'<rect class="glint" clip-path="url(#pc)" x="0" y="1" width="200" height="2" fill="url(#gl)"/>',
         JN_LOGO.format(x=W / 2 - 22, y=26).replace('width="30" height="30"', 'width="44" height="44"')]
    parts = [("PRIVACY", t["cyan"]), ("SECURITY", t["magenta"]), ("CRAFT", t["yellow"])]
    spans = []
    for i, (txt, col) in enumerate(parts):
        if i:
            spans.append(f'<tspan fill="{t["muted"]}">  ·  </tspan>')
        spans.append(f'<tspan fill="{col}">{txt}</tspan>')
    o.append(f'<text x="{W / 2}" y="100" text-anchor="middle" font-weight="800" font-size="14" letter-spacing="2.4" xml:space="preserve">{"".join(spans)}</text>')
    hl = (f'<tspan fill="#FCEE0A" stroke="#FCEE0A" stroke-width="16" stroke-linejoin="round">protecting,</tspan>')
    o.append(f'<text x="{W / 2}" y="148" text-anchor="middle" font-weight="800" font-size="32" fill="transparent" xml:space="preserve" aria-hidden="true">'
             f'I believe life, privacy and data deserve\u2005{hl}</text>')
    o.append(f'<text x="{W / 2}" y="148" text-anchor="middle" font-weight="800" font-size="32" letter-spacing="-0.3" fill="{t["text"]}" xml:space="preserve">'
             f'I believe life, privacy and data deserve\u2005<tspan fill="#0A0A14">protecting,</tspan></text>')
    o.append(f'<text x="{W / 2}" y="190" text-anchor="middle" font-weight="800" font-size="32" letter-spacing="-0.3" fill="{t["text"]}">and I build that way.</text>')
    label = "Open to full-time roles from January 2027 · Toronto, ON"
    w = tw(label, 16, True) + 52
    x = (W - w) / 2
    o.append(f'<rect x="{x:.0f}" y="214" width="{w:.0f}" height="36" rx="18" fill="{t["green"]}" fill-opacity="0.12" stroke="{t["green"]}"/>')
    o.append(f'<circle class="pulse" cx="{x + 22:.0f}" cy="232" r="5" fill="{t["green"]}"/>')
    o.append(f'<text x="{x + 38:.0f}" y="238" font-weight="700" font-size="16" fill="{t["green"]}">{escape(label)}</text>')
    return svg(W, H, "I believe life, privacy and data deserve protecting, and I build that way. Open to full-time roles from January 2027, Toronto, ON.", "".join(o))


def waves(t):
    W, H = 1200, 80
    body = (f'<linearGradient id="f" x1="0" x2="1"><stop offset="0" stop-color="{t["magenta"]}"/><stop offset="0.5" stop-color="#7A2EE8"/><stop offset="1" stop-color="{t["cyan"]}"/></linearGradient>'
            f'<path class="w1" d="M-200 40 C 100 6, 300 74, 600 40 S 1100 6, 1400 40 V{H} H-200 Z" fill="url(#f)" opacity="0.35"/>'
            f'<path class="w2" d="M-200 52 C 150 24, 350 84, 650 52 S 1150 24, 1450 52 V{H} H-200 Z" fill="url(#f)" opacity="0.65"/>'
)
    css = (".w1 { animation: drift 9s ease-in-out infinite alternate; } .w2 { animation: drift 13s ease-in-out infinite alternate-reverse; }"
           " @keyframes drift { to { transform: translateX(-120px); } }")
    return svg(W, H, "JN", body, css).replace('role="img" aria-labelledby="t"', 'role="presentation" aria-hidden="true"')


if __name__ == "__main__":
    OUT.mkdir(exist_ok=True)
    for theme, t in T.items():
        (OUT / f"status-{theme}.svg").write_text(panel(t), encoding="utf-8")
        (OUT / f"outro-{theme}.svg").write_text(outro(t), encoding="utf-8")
        (OUT / f"waves-{theme}.svg").write_text(waves(t), encoding="utf-8")
        for b in BUTTONS:
            (OUT / f"contact-{b[0]}-{theme}.svg").write_text(button(t, b), encoding="utf-8")
        for c in CERTS:
            (OUT / f"badge-{c[0]}-{theme}.svg").write_text(cert(t, c, theme), encoding="utf-8")
    print("wrote", len(list(OUT.glob("*.svg"))), "files")
