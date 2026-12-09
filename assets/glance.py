#!/usr/bin/env python3
"""Builds the README's "At a glance" panel (dark and light): four tiles in the card style.
Run `python3 assets/glance.py` after editing TILES.
"""
from pathlib import Path
from xml.sax.saxutils import escape

from cards import SANS, REDUCED, THEMES, tw, wrap

OUT = Path(__file__).parent

GLYPHS = {
    "cloud": "M7 18h10a4 4 0 0 0 .5-7.97A6 6 0 0 0 6.1 9.6 4.2 4.2 0 0 0 7 18z",
    "shield": "M12 3l7 3v5c0 4.5-3 8-7 10-4-2-7-5.5-7-10V6z M9 12l2 2 4-4",
    "alert": "M12 3.5L2.5 20h19z M12 10v4.5 M12 17.2v.3",
    "compass": "M12 3a9 9 0 1 0 0 18 9 9 0 0 0 0-18z M15.5 8.5l-2 5-5 2 2-5z",
}

# Same facts as the README text this replaces.
TILES = [
    dict(lane="Cloud", glyph="cloud", label="CLOUD, DEVOPS & FULL-STACK",
         stat="3", unit="production sites for paying clients",
         body="Freelance, Apr 2025 – Oct 2026. Terraform on AWS, k3s, Docker, React, TypeScript and Node, "
              "and I ran the Linux servers they live on (NGINX, PM2, TLS)."),
    dict(lane="Security", glyph="shield", label="SECURITY",
         stat="Top 4%", unit="on TryHackMe",
         body="CompTIA Security+ and PortSwigger Web Security Academy. 1st place, Terraform challenge, "
              "AWS Student Community Day (Sheridan College)."),
    dict(lane="Client", glyph="alert", label="INCIDENT RESPONSE",
         stat="BlackSuit", unit="ransomware recovery",
         body="IT intern at Sertecpet (Quito) when the company was hit. I spent the rest of the summer "
              "restoring virtual machines, rebuilding backups and getting data back to the people who needed it."),
    dict(lane="Full-stack", glyph="compass", label="HOW I WORK",
         stat="0", unit="secrets in code",
         body="Secrets never live in code, and every project below says plainly what is built "
              "and what is still in progress."),
]

W, TW, TH, GAP = 1200, 588, 250, 24
P = 30


def tile(d, x, y, t, i):
    lane = t["lane"][d["lane"]]
    o = []
    o.append(f'<g transform="translate({x} {y})">')
    o.append(f'<path d="M1 1 H{TW - 22} L{TW - 1} 22 V{TH - 1} H1 Z" fill="{t["panel"]}" stroke="{t["line"]}" stroke-width="1.5"/>')
    o.append(f'<path d="M{TW - 22} 1 L{TW - 1} 22" stroke="{lane}" stroke-width="2"/>')
    o.append(f'<rect x="1" y="1" width="5" height="{TH - 2}" fill="{lane}"/>')
    o.append(f'<rect class="glint" style="animation-delay:{i * 1.5}s" x="1" y="1" width="140" height="2" fill="url(#g{d["lane"].replace("-", "")})"/>')
    o.append(f'<path transform="translate({P} {P - 2}) scale(1.1)" d="{GLYPHS[d["glyph"]]}" fill="none" stroke="{lane}" '
             f'stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>')
    o.append(f'<text class="lab" x="{P + 40}" y="{P + 17}" fill="{lane}">{escape(d["label"])}</text>')
    sy = P + 84
    o.append(f'<text class="stat" x="{P}" y="{sy}" fill="{t["text"]}">{escape(d["stat"])}'
             f'<tspan class="unit" dx="14" fill="{lane}">{escape(d["unit"])}</tspan></text>')
    by = sy + 40
    for ln in wrap(d["body"], 18, TW - 2 * P - 16)[:4]:
        o.append(f'<text class="body" x="{P}" y="{by}" fill="{t["muted"]}">{escape(ln)}</text>')
        by += 26
    o.append("</g>")
    return "".join(o)


def build(theme, t):
    H = 2 * TH + GAP
    grads = "".join(
        f'<linearGradient id="g{k.replace("-", "")}" x1="0" x2="1"><stop offset="0" stop-color="{c}" stop-opacity="0"/>'
        f'<stop offset="0.5" stop-color="{c}"/><stop offset="1" stop-color="{c}" stop-opacity="0"/></linearGradient>'
        for k, c in t["lane"].items())
    tiles = "".join(tile(d, (i % 2) * (TW + GAP), (i // 2) * (TH + GAP), t, i) for i, d in enumerate(TILES))
    alt = " ".join(f'{d["label"].title().replace("Devops", "DevOps")}: {d["stat"]} {d["unit"]}. {d["body"]}' for d in TILES)
    return alt, f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" aria-labelledby="t">
  <title id="t">{escape(alt)}</title>
  <defs>{grads}</defs>
  <style>
    text {{ font-family: {SANS}; }}
    .lab {{ font-weight: 800; font-size: 14px; letter-spacing: 1.6px; }}
    .stat {{ font-weight: 800; font-size: 46px; letter-spacing: -1px; }}
    .unit {{ font-weight: 700; font-size: 20px; letter-spacing: 0; }}
    .body {{ font-size: 18px; }}
    .glint {{ animation: glint 6s ease-in-out infinite; }}
    @keyframes glint {{ 0% {{ transform: translateX(-140px); }} 60%, 100% {{ transform: translateX({TW}px); }} }}
    {REDUCED}
  </style>
  {tiles}
</svg>
"""


if __name__ == "__main__":
    for theme, t in THEMES.items():
        alt, svg = build(theme, t)
        (OUT / f"glance-{theme}.svg").write_text(svg, encoding="utf-8")
    (OUT / "glance-alt.txt").write_text(alt + "\n", encoding="utf-8")
    print("wrote glance-dark.svg, glance-light.svg")
