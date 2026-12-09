#!/usr/bin/env python3
"""Builds the README's featured BEE panel (dark and light) in a honeycomb design.

The bee is the BEE logo (© 2026 Juan Pablo Naranjo): its body is a battery.
Facts match the portfolio's BEE card and résumé entry. Run `python3 assets/bee.py`.
"""
import math
from pathlib import Path
from xml.sax.saxutils import escape

from cards import SANS, ICONS, tw, wrap

OUT = Path(__file__).parent

T = {
    "dark": dict(bg="#110E07", panel="#17130A", line="#3A3220", text="#FFF4D6", muted="#CFC4A8",
                 honey="#F5B31A", honey_text="#F5B31A", ink="#17140F", cell="#F5B31A", grey="#6B6656",
                 red="#FF5A4E", comb_op="0.07", node="#221C0F"),
    "light": dict(bg="#FFF8E6", panel="#FFFDF6", line="#E6D6A8", text="#17140F", muted="#4A4334",
                  honey="#F5B31A", honey_text="#8A5A00", ink="#17140F", cell="#F5B31A", grey="#B9B09A",
                  red="#C62828", comb_op="0.14", node="#FFF4D6"),
}

W, H = 1200, 800


def hexagon(cx, cy, r, flat=False):
    off = 0 if flat else -90
    pts = [(cx + r * math.cos(math.radians(off + 60 * k)), cy + r * math.sin(math.radians(off + 60 * k))) for k in range(6)]
    return "M" + " L".join(f"{x:.1f} {y:.1f}" for x, y in pts) + " Z"


def bee(t, wings=True, cls=""):
    """The BEE logo in its own 62x62 space, centred near (31, 33)."""
    wing = (f'<g class="wings" fill="#CFE6F7" stroke="{t["ink"]}" stroke-width="2.4">'
            '<ellipse cx="27" cy="19" rx="7.5" ry="5.2" transform="rotate(-32 27 19)"/>'
            '<ellipse cx="40" cy="18" rx="7" ry="5" transform="rotate(28 40 18)"/></g>') if wings else ""
    return (f'<g class="{cls}">{wing}'
            '<rect x="18" y="27" width="34" height="21" rx="8" fill="#F5B31A"/>'
            f'<g clip-path="url(#beebody)" fill="{t["ink"]}"><rect x="27.5" y="25" width="5" height="25"/><rect x="37.5" y="25" width="5" height="25"/></g>'
            f'<rect x="18" y="27" width="34" height="21" rx="8" fill="none" stroke="{t["ink"]}" stroke-width="2.5"/>'
            f'<g fill="{t["ink"]}"><rect x="51.5" y="33" width="6" height="9" rx="2"/><circle cx="13" cy="37.5" r="7.2"/>'
            '<circle cx="4.8" cy="23" r="1.9"/><circle cx="13.2" cy="21.6" r="1.9"/></g>'
            '<circle cx="10.6" cy="35.6" r="1.8" fill="#F5B31A"/>'
            f'<g fill="none" stroke="{t["ink"]}" stroke-width="2.2" stroke-linecap="round"><path d="M11 31 Q8 25 4.8 23"/><path d="M15 30.8 Q15.4 25 13.2 21.6"/></g>'
            '</g>')


def glyph(d, x, y, col, s=0.75):
    return (f'<path transform="translate({x} {y}) scale({s})" d="{d}" fill="none" stroke="{col}" stroke-width="2.2" '
            f'stroke-linecap="round" stroke-linejoin="round"/>')


LOCK = "M6 11h12v10H6z M8.5 11V8a3.5 3.5 0 0 1 7 0v3"


def chip(x, y, label, t, icon=None, brand=None, col=None, h=36):
    col = col or t["text"]
    w = tw(label, 16, True) + (50 if (icon or brand) else 28)
    o = [f'<rect x="{x}" y="{y}" width="{w:.0f}" height="{h}" rx="{h / 2}" fill="{t["node"]}" stroke="{t["line"]}" stroke-width="1.5"/>']
    tx = x + 16
    if icon:
        o.append(glyph(icon, x + 13, y + 9, t["honey_text"]))
        tx = x + 40
    if brand:
        o.append(f'<path transform="translate({x + 14} {y + 10}) scale(0.67)" d="{ICONS[brand]["d"]}" fill="#673DE6"/>')
        tx = x + 40
    o.append(f'<text x="{tx}" y="{y + 24}" font-weight="700" font-size="16" fill="{col}">{escape(label)}</text>')
    return "".join(o), w


def node(cx, cy, label, t, w=136, hot=False):
    h = 46
    fill = t["honey"] if hot else t["node"]
    col = t["ink"] if hot else t["text"]
    return (f'<rect x="{cx - w / 2:.0f}" y="{cy - h / 2}" width="{w}" height="{h}" rx="12" fill="{fill}" stroke="{t["honey"]}" stroke-width="1.8"/>'
            f'<text x="{cx}" y="{cy + 6}" text-anchor="middle" font-weight="700" font-size="16" fill="{col}">{escape(label)}</text>')


def build(theme, t):
    o = []
    # --- frame + honeycomb
    o.append(f'<rect x="1" y="1" width="{W - 2}" height="{H - 2}" rx="18" fill="{t["bg"]}" stroke="{t["line"]}" stroke-width="1.5"/>')
    o.append(f'<rect x="1" y="1" width="{W - 2}" height="{H - 2}" rx="18" fill="url(#comb)" opacity="{t["comb_op"]}"/>')
    o.append(f'<rect x="1" y="1" width="{W - 2}" height="10" rx="5" fill="url(#stripes)" clip-path="url(#frame)"/>')

    # --- hero: bee in a honeycomb cell
    o.append(f'<path d="{hexagon(160, 175, 118)}" fill="#FFF4D6" stroke="{t["honey"]}" stroke-width="5"/>')
    o.append(f'<path d="{hexagon(160, 175, 132)}" fill="none" stroke="{t["honey"]}" stroke-width="1.5" stroke-dasharray="4 7" class="spin"/>')
    o.append(f'<g transform="translate(160 178) scale(3.3) translate(-31 -33)"><g class="bob">{bee(t)}</g></g>')

    # --- title block
    x0 = 320
    o.append(f'<text x="{x0}" y="66" font-weight="800" font-size="15" letter-spacing="3" fill="{t["honey_text"]}">FEATURED PROJECT</text>')
    o.append(f'<text x="{x0}" y="132" font-weight="900" font-size="72" letter-spacing="-1" fill="{t["text"]}">BEE'
             f'<tspan dx="18" font-size="28" font-weight="700" letter-spacing="0" fill="{t["honey_text"]}">Battery Estimated Expectation</tspan></text>')
    y = 176
    for ln in wrap("A free iPhone web app that predicts what time your battery will run low and alerts the people who would worry at 10%.", 21, W - x0 - 60):
        o.append(f'<text x="{x0}" y="{y}" font-size="21" fill="{t["text"]}">{escape(ln)}</text>')
        y += 30
    # progress honeycomb: 9 phases, 6 done
    py = y + 22
    for i in range(9):
        cx = x0 + 15 + i * 27
        done = i < 6
        cls = ' class="nextcell"' if i == 6 else ""
        o.append(f'<path{cls} d="{hexagon(cx, py, 14)}" fill="{t["cell"] if done else "none"}" stroke="{t["honey"]}" stroke-width="2"/>')
    o.append(f'<text x="{x0 + 9 * 27 + 14}" y="{py + 6}" font-weight="800" font-size="17" fill="{t["text"]}">6 of 9 phases done</text>')
    cx = x0 + 9 * 27 + 14 + tw("6 of 9 phases done", 17, True) + 18
    c, w = chip(cx, py - 18, "Private code", t, icon=LOCK)
    o.append(c)
    c, w2 = chip(cx + w + 10, py - 18, "Hostinger VPS", t, brand="Hostinger VPS")
    o.append(c)
    o.append(f'<text x="{x0}" y="{py + 50}" font-size="17" fill="{t["muted"]}">Since November 2026 · built with one contributor · planned in Linear</text>')

    # --- accuracy panel
    ay = 340
    o.append(f'<rect x="30" y="{ay}" width="400" height="290" rx="16" fill="{t["panel"]}" stroke="{t["line"]}" stroke-width="1.5"/>')
    o.append(f'<text x="54" y="{ay + 40}" font-weight="800" font-size="13" letter-spacing="2" fill="{t["honey_text"]}">AVERAGE FORECAST ERROR</text>')
    o.append(f'<text x="54" y="{ay + 62}" font-size="15" fill="{t["muted"]}">Simulation over eight hours</text>')
    maxw = 230
    for i, (label, mins, col) in enumerate([("BEE", 48, t["honey"]), ("Straight-line estimate", 179, t["grey"])]):
        by = ay + 100 + i * 70
        bw = maxw * mins / 179
        o.append(f'<text x="54" y="{by}" font-weight="700" font-size="16" fill="{t["text"]}">{escape(label)}</text>')
        o.append(f'<rect x="54" y="{by + 10}" width="{bw:.0f}" height="22" rx="6" fill="{col}"/>')
        if i == 0:
            o.append(f'<rect x="54" y="{by + 10}" width="{bw:.0f}" height="22" rx="6" fill="url(#stripes)" opacity="0.35"/>')
        o.append(f'<text x="{54 + bw + 10:.0f}" y="{by + 28}" font-weight="900" font-size="22" fill="{t["text"]}">{mins} min</text>')
    # 10% battery
    by = ay + 240
    o.append(f'<rect x="54" y="{by - 18}" width="64" height="30" rx="6" fill="none" stroke="{t["text"]}" stroke-width="2.5"/>')
    o.append(f'<rect x="118" y="{by - 8}" width="5" height="10" rx="2" fill="{t["text"]}"/>')
    o.append(f'<rect class="blink" x="58" y="{by - 14}" width="8" height="22" rx="2" fill="{t["red"]}"/>')
    o.append(f'<text x="134" y="{by + 4}" font-size="16" fill="{t["text"]}"><tspan font-weight="900" fill="{t["red"]}">10%</tspan> alerts the people who would worry</text>')

    # --- flow diagram
    fx, fy, fw, fh = 450, 340, 720, 290
    o.append(f'<rect x="{fx}" y="{fy}" width="{fw}" height="{fh}" rx="16" fill="{t["panel"]}" stroke="{t["line"]}" stroke-width="1.5"/>')
    o.append(f'<text x="{fx + 24}" y="{fy + 40}" font-weight="800" font-size="13" letter-spacing="2" fill="{t["honey_text"]}">HOW IT RUNS</text>')
    vx, vy, vw, vh = fx + 190, fy + 62, 510, 150
    o.append(f'<rect x="{vx}" y="{vy}" width="{vw}" height="{vh}" rx="14" fill="none" stroke="{t["honey"]}" stroke-width="2" stroke-dasharray="7 6"/>')
    o.append(f'<path transform="translate({vx + 16} {vy + 12}) scale(0.6)" d="{ICONS["Hostinger VPS"]["d"]}" fill="#673DE6"/>')
    o.append(f'<text x="{vx + 38}" y="{vy + 25}" font-weight="800" font-size="13" letter-spacing="1.5" fill="{t["muted"]}">HOSTINGER VPS · SINGLE-NODE K3S</text>')
    r1, r2 = vy + 68, vy + 122
    nodes = {
        "phone": (fx + 95, r1, "iPhone Shortcut", 150), "weather": (fx + 95, r2, "GeoMet weather", 150),
        "gw": (vx + 82, r1, "Gateway", 130), "api": (vx + 250, r1, "Node API", 130), "db": (vx + 420, r1, "MySQL", 120),
        "worker": (vx + 250, r2, "Forecast worker", 150), "alert": (vx + 420, r2, "10% alert", 120),
    }
    edges = [("phone", "gw"), ("gw", "api"), ("api", "db"), ("weather", "worker"), ("worker", "alert")]
    for a, b in edges:
        ax, ay2, _, aw = nodes[a]
        bx, by2, _, bw2 = nodes[b]
        o.append(f'<line x1="{ax + aw / 2:.0f}" y1="{ay2}" x2="{bx - bw2 / 2 - 6:.0f}" y2="{by2}" stroke="{t["honey"]}" stroke-width="2" marker-end="url(#arr)"/>')
    wx, wy = nodes["worker"][0], nodes["worker"][1]
    for k, (cx, cy, label, w) in nodes.items():
        o.append(node(cx, cy, label, t, w, hot=(k == "alert")))
    # flying bee along the request path
    path = f'M{fx + 172} {r1 - 2} L{vx + 82} {r1 - 2} L{vx + 250} {r1 - 2} L{vx + 420} {r1 - 2}'
    o.append(f'<g class="flyer"><g transform="scale(0.75) translate(-31 -33)">{bee(t, cls="flap")}</g>'
             f'<animateMotion dur="7s" repeatCount="indefinite" path="{path}" keyTimes="0;0.3;0.6;1" keyPoints="0;0.33;0.66;1" calcMode="linear"/></g>')
    # tools under the box
    tx = fx + 24
    for label, icon in (("Terraform: DNS + add-ons", None), ("CI: scan + digest-pin images", None), ("WireGuard", LOCK)):
        c, w = chip(tx, fy + fh - 58, label, t, icon=icon, h=34)
        o.append(c)
        tx += w + 8

    # --- security by design
    sy = 662
    o.append(f'<text x="30" y="{sy}" font-weight="800" font-size="13" letter-spacing="2" fill="{t["honey_text"]}">SECURITY BY DESIGN</text>')
    items = ["No passwords", "No location data", "Tokens stored only as hashes", "Raw readings deleted after 30 days",
             "Private behind WireGuard", "First image scan caught a critical CVE"]
    cx, cy = 30, sy + 18
    for it in items:
        w = tw(it, 16, True) + 52
        if cx + w > W - 30:
            cx, cy = 30, cy + 48
        o.append(f'<rect x="{cx}" y="{cy}" width="{w:.0f}" height="38" rx="19" fill="{t["node"]}" stroke="{t["line"]}" stroke-width="1.5"/>')
        o.append(f'<path d="{hexagon(cx + 21, cy + 19, 9)}" fill="{t["honey"]}"/>')
        o.append(f'<path d="M{cx + 17} {cy + 19} l3 3 5 -6" fill="none" stroke="{t["ink"]}" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>')
        o.append(f'<text x="{cx + 38}" y="{cy + 25}" font-weight="700" font-size="16" fill="{t["text"]}">{escape(it)}</text>')
        cx += w + 10

    alt = ("Featured project: BEE, Battery Estimated Expectation. A free iPhone web app that predicts what time your battery "
           "will run low and alerts the people who would worry at 10%. In progress: 6 of 9 phases done. Private code. "
           "Hosted on a Hostinger VPS, single-node k3s. Since November 2026, built with one contributor, planned in Linear. "
           "In an eight-hour simulation its average forecast error was 48 minutes, against 179 for a straight-line estimate. "
           "An iOS Shortcut sends readings through a gateway to a Node API and MySQL; a forecast worker uses Environment Canada "
           "GeoMet weather and sends the 10% alert. Terraform manages DNS and cluster add-ons, CI scans and digest-pins every image, "
           "WireGuard keeps the app private. Security by design: no passwords, no location data, tokens stored only as hashes, "
           "raw readings deleted after 30 days, private behind WireGuard, and the first image scan caught a critical CVE.")
    comb = "".join(f'<path d="{hexagon(cx, cy, 26, flat=True)}"/>' for cx, cy in ((26, 22.5), (65, 45), (65, 0), (104, 22.5), (26, 67.5), (104, 67.5)))
    defs = f"""<defs>
    <clipPath id="beebody"><rect x="18" y="27" width="34" height="21" rx="8"/></clipPath>
    <clipPath id="frame"><rect x="1" y="1" width="{W - 2}" height="{H - 2}" rx="18"/></clipPath>
    <pattern id="comb" width="78" height="90" patternUnits="userSpaceOnUse"><g fill="none" stroke="{t["honey"]}" stroke-width="2">{comb}</g></pattern>
    <pattern id="stripes" width="28" height="28" patternUnits="userSpaceOnUse" patternTransform="rotate(45)"><rect width="14" height="28" fill="{t["ink"]}"/><rect x="14" width="14" height="28" fill="{t["honey"]}"/></pattern>
    <marker id="arr" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="{t["honey"]}"/></marker>
  </defs>"""
    css = f"""
    text {{ font-family: {SANS}; }}
    .bob {{ animation: bob 3.2s ease-in-out infinite; }}
    @keyframes bob {{ 50% {{ transform: translateY(-2.5px) rotate(-3deg); }} }}
    .wings, .flap .wings {{ transform-box: fill-box; transform-origin: 50% 100%; animation: flap 0.18s ease-in-out infinite alternate; }}
    @keyframes flap {{ to {{ transform: scaleY(0.55); }} }}
    .spin {{ transform-box: fill-box; transform-origin: center; animation: spin 40s linear infinite; }}
    @keyframes spin {{ to {{ transform: rotate(360deg); }} }}
    .nextcell {{ animation: fill 2.2s ease-in-out infinite; }}
    @keyframes fill {{ 50% {{ fill: {t["honey"]}; fill-opacity: 0.45; }} }}
    .grow {{ transform-box: fill-box; transform-origin: left; animation: grow 1.4s cubic-bezier(.2,.8,.2,1) both; }}
    @keyframes grow {{ from {{ transform: scaleX(0); }} }}
    .blink {{ animation: blink 1.6s steps(2) infinite; }}
    @keyframes blink {{ 50% {{ opacity: 0.25; }} }}
    @media (prefers-reduced-motion: reduce) {{ * {{ animation: none !important; }} .flyer {{ display: none; }} }}"""
    return alt, f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" aria-labelledby="t">
  <title id="t">{escape(alt)}</title>
  {defs}
  <style>{css}
  </style>
  {"".join(o)}
</svg>
"""


if __name__ == "__main__":
    for theme, t in T.items():
        alt, s = build(theme, t)
        (OUT / f"bee-{theme}.svg").write_text(s, encoding="utf-8")
    (OUT / "bee-alt.txt").write_text(alt + "\n", encoding="utf-8")
    print("wrote bee-dark.svg, bee-light.svg")
