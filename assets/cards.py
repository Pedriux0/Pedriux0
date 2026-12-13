#!/usr/bin/env python3
"""Builds the README's project and client cards (dark and light) into assets/cards/.

Same look as the portfolio's project cards: a yellow italic number, a bold title,
a status pill, a cyan impact line with its numbers highlighted, a place and meta
line, and tag chips with icons. Plain SVG, no scripts or external files.
Run `python3 assets/cards.py` after editing PROJECTS or CLIENTS.
"""
import json
import re
from pathlib import Path
from xml.sax.saxutils import escape
import base64

HERE = Path(__file__).parent
OUT = HERE / "work"
ICONS = json.loads((HERE / "icons.json").read_text())

SANS = "'Segoe UI', 'Helvetica Neue', Arial, sans-serif"
REDUCED = "@media (prefers-reduced-motion: reduce){ * { animation: none !important; } }"

THEMES = {
    "dark": {
        "panel": "#0D0E15", "line": "#262A3D", "text": "#FFFFFF", "muted": "#B7BCC8",
        "impact": "#00F0FF", "num": "#FCEE0A", "hl_bg": "#FCEE0A", "hl_fg": "#0A0A14",
        "chip": "#161827", "chip_line": "#2C3048",
        "lane": {"Cloud": "#00F0FF", "Full-stack": "#FCEE0A", "Security": "#FF2E9C", "AI": "#B98CFF", "Client": "#FF7A2E"},
        "status": {"Live": "#3FD07A", "In progress": "#FCEE0A", "Public code": "#58A6FF", "Private": "#9AA1B2", "Client": "#FF7A2E"},
    },
    "light": {
        "panel": "#FFFFFF", "line": "#D9DCE6", "text": "#0A0A14", "muted": "#3F4454",
        "impact": "#00737F", "num": "#8A6D00", "hl_bg": "#FCEE0A", "hl_fg": "#0A0A14",
        "chip": "#F3F4F8", "chip_line": "#D9DCE6",
        "lane": {"Cloud": "#00808F", "Full-stack": "#8A6D00", "Security": "#C8126F", "AI": "#6A22D6", "Client": "#B84A0C"},
        "status": {"Live": "#1A7F37", "In progress": "#8A6D00", "Public code": "#0969DA", "Private": "#57606A", "Client": "#B84A0C"},
    },
}

# Facts match the portfolio's project cards.
PROJECTS = [
    dict(slug="cloudguard", title="CloudGuard", status="Public code", roles=["Security", "Cloud"],
         impact="Finds 12 common AWS misconfigurations and can't change a thing in your account",
         meta="2026 · solo build", tags=["Python", "AWS IAM", "CIS Benchmark", "MFA"],
         links=[("Code", "https://github.com/Pedriux0/cloudguard"), ("Demo", "https://github.com/Pedriux0/cloudguard/blob/main/docs/demo.gif")]),
    dict(slug="inventory", title="Inventory & Ordering Portal", status="Live", roles=["Full-stack", "Security"],
         impact="221 tests in a six-job GitHub Actions pipeline, run on every pull request",
         place="Hamilton, ON", meta="Capstone · v2.4.0 live", tags=["React", "Node", "MariaDB", "Cypress"],
         links=[("Live site", "https://inventoryorderingportal.cloud"), ("Code", "https://github.com/Pedriux0/inventory-ordering-portal")]),
    dict(slug="delman", title="Delman", status="Private", pill="Private · phase 5 of 10", roles=["AI", "Security"],
         impact="A private AI assistant on my own hardware, passed 12 of 12 prompt-injection tests",
         meta="Since Nov 2026 · planned in Linear", tags=["TypeScript", "Node", "Ollama", "LangGraph.js"],
         links=[]),
    dict(slug="rolling-die", title="The Rolling Die", status="Public code", roles=["Full-stack"],
         impact="Board game store inventory with a Discord bot that answers from live stock",
         meta="Oct 2026 · college project", tags=["Express", "SQLite", "Discord.js", "socket.io"],
         links=[("Code", "https://github.com/Pedriux0/rolling-die-inventory")]),
    dict(slug="client-hosting", title="Client Hosting, as Code", status="In progress", roles=["Cloud", "Security"],
         impact="Multi-AZ AWS hosting as Terraform, with a database the internet can't reach",
         meta="2026 · code validated, not applied yet", tags=["Terraform", "AWS", "VPC", "Secrets Manager"],
         links=[("Code", "https://github.com/Pedriux0/client-hosting-iac"), ("Decisions", "https://github.com/Pedriux0/client-hosting-iac/blob/main/DECISIONS.md")]),
    dict(slug="daily-bugle", title="Daily Bugle Newsroom", status="Live", roles=["Full-stack", "AI"],
         impact="A live news site that costs $0 per visit: free data sources and a local AI model",
         meta="2026 · personal project", tags=["React", "Express.js", "Ollama", "RSS"],
         links=[("Live site", "https://daily-bugglespiderman.com/"), ("Code", "https://github.com/Pedriux0/daily-bugle-newsroom")]),
    dict(slug="beer-demand", title="Beer Demand Planning", status="Live", pill="Live · in progress", roles=["AI"],
         impact="Forecasts demand per product and turns it into a weekly production plan",
         meta="2026 · solo build", tags=["Python", "pandas", "scikit-learn", "React"],
         links=[("Dashboard", "https://pedriux0.github.io/Beer-Demand-Planning-Mini-Stack/"), ("Code", "https://github.com/Pedriux0/Beer-Demand-Planning-Mini-Stack")]),
    dict(slug="portfolio", title="Developer Portfolio", status="Live", roles=["Full-stack", "Security"],
         impact="Run on my own VPS: enforced CSP, self-hosted fonts and contact form, no trackers",
         meta="2026 · solo build", tags=["React", "Vite", "Tailwind CSS", "Node"],
         links=[("Live site", "https://juanpnaranjo.com")]),
    dict(slug="aiops", title="AIOps Agent", status="Public code", roles=["AI", "Cloud"],
         impact="Anomaly detection with confidence-tiered incident response",
         meta="Prototype", tags=["Python", "FastAPI", "scikit-learn", "Claude API"],
         links=[("Code", "https://github.com/Pedriux0/aiops-agent"), ("Video", "https://youtu.be/aRi1Jj5Dbv0")]),
    dict(slug="flappy-kiro", title="Flappy Kiro", status="Live", roles=["AI"],
         impact="Built in an afternoon to see what an agentic IDE is good at",
         meta="2026 · solo build", tags=["JavaScript", "Canvas", "Kiro"],
         links=[("Play", "https://pedriux0.github.io/flappy-kiro/"), ("Code", "https://github.com/Pedriux0/flappy-kiro")]),
    dict(slug="ai-lab", shot="lab", title="Local AI Lab", status="Private", pill="My own PC · Dec 2026", roles=["AI", "Security"],
         impact="Runs a 35-billion-parameter model on a 16 GB GPU at home, with nothing exposed to the network",
         meta="Personal project · separate from Delman", tags=["Ollama", "ComfyUI", "ROCm", "Linux"],
         links=[], note="Images and clips above were generated on this PC"),
]

CLIENTS = [
    dict(slug="mait", shot="mait", shot_fit="meet", title="MAIT Platform", status="Client", pill="Client · live", roles=["Client"],
         impact="Production SaaS serving real users, with role-based access and Stripe billing",
         meta="Freelance client project", tags=["NestJS", "Next.js", "Stripe", "Docker"],
         links=[("Live site", "https://multilateralliance.com")]),
    dict(slug="burgerfest", shot="burgerfest", title="Hamilton Burger Fest", status="Client", pill="Client · live", roles=["Client"],
         impact="6,430 visitors in 2026, 5.1K new in September; festival traffic passed 3× the hosting quota",
         place="Hamilton, ON", meta="Sep 2026 · Google Analytics 4", tags=["React", "TypeScript", "Supabase"],
         links=[("Live site", "https://www.hamiltonburgerfest.com")]),
    dict(slug="spotless", shot="spotless", title="Spotless Clean Ing", status="Client", pill="Client · live", roles=["Client"],
         impact="First version raised online bookings by 30%; Astro rebuild cut images from 48 MB to under 10 MB",
         place="Hamilton & GTA", meta="Oct 2026 rebuild", tags=["Astro", "Tailwind CSS", "SEO"],
         links=[("Live site", "https://www.spotlessclean.ca")]),
]

W, H = 600, 300
PAD = 30


def tw(text, size, bold=False):
    """Rough text width for the sans stack (no font metrics available to GitHub's renderer)."""
    w = 0.0
    for ch in text:
        if ch in "il.,:;'|!·": w += 0.28
        elif ch in "fjtrI() ": w += 0.33
        elif ch in "mwMW%": w += 0.86
        elif ch.isupper() or ch.isdigit(): w += 0.64
        else: w += 0.55
    return w * size * (1.07 if bold else 1.0)


def wrap(text, size, width):
    lines, cur = [], ""
    for word in text.split(" "):
        test = (cur + " " + word).strip()
        if tw(test, size) <= width or not cur:
            cur = test
        else:
            lines.append(cur); cur = word
    lines.append(cur)
    if len(lines) > 1 and " " not in lines[-1]:  # no one-word last line
        head, _, last = lines[-2].rpartition(" ")
        if head:
            lines[-2], lines[-1] = head, last + " " + lines[-1]
    return lines


# Years (20xx) are dates, not results, so they stay plain; "5.1K" keeps its K
NUM = re.compile(r"((?<![\d.,])\$?(?!20\d\d\b)\d[\d.,]*(?:\s?(?:%|×|MB|GB)|K\b)?)")


def impact_line(text, x, y, size, t):
    """One flowing line. Numbers get a yellow highlight: an identical text layer underneath
    whose number spans carry a fat yellow stroke, so the glyphs on top stay solid."""
    under, over = [], []
    for part in NUM.split(text):
        if not part:
            continue
        if NUM.fullmatch(part):
            under.append(f'\u2005<tspan fill="{t["hl_bg"]}" stroke="{t["hl_bg"]}" stroke-width="14" stroke-linejoin="round">{escape(part)}</tspan>\u2005')
            over.append(f'\u2005<tspan fill="{t["hl_fg"]}">{escape(part)}</tspan>\u2005')
        else:
            under.append(escape(part)); over.append(escape(part))
    if under == over:
        return f'<text class="imp" x="{x}" y="{y}" fill="{t["impact"]}" xml:space="preserve">{"".join(over)}</text>'
    return (f'<text class="imp" x="{x}" y="{y}" fill="transparent" xml:space="preserve" aria-hidden="true">{"".join(under)}</text>'
            f'<text class="imp" x="{x}" y="{y}" fill="{t["impact"]}" xml:space="preserve">{"".join(over)}</text>')


def icon(name, x, y, col, size=16):
    ic = ICONS.get(name)
    if not ic:
        return f'<rect x="{x + 4}" y="{y + 4}" width="{size - 8}" height="{size - 8}" transform="rotate(45 {x + size / 2} {y + size / 2})" fill="{col}"/>'
    s = size / 24
    if ic["mode"] == "fill":
        return f'<path transform="translate({x} {y}) scale({s:.3f})" d="{ic["d"]}" fill="{col}"/>'
    return (f'<path transform="translate({x} {y}) scale({s:.3f})" d="{ic["d"]}" fill="none" stroke="{col}" '
            f'stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>')


BAND = 150


def card(p, n, t, theme):
    from logos import has_logo, logo_tile
    band = BAND if p.get("shot") else 0
    H = 300 + band
    lane = t["lane"][p["roles"][0]]
    stat_col = t["status"][p["status"]]
    parts = []
    # frame with the portfolio's cut corner
    parts.append(f'<path d="M1 1 H{W - 26} L{W - 1} 26 V{H - 1} H1 Z" fill="{t["panel"]}" stroke="{t["line"]}" stroke-width="1.5"/>')
    parts.append(f'<path d="M{W - 26} 1 L{W - 1} 26" stroke="{lane}" stroke-width="2"/>')
    parts.append(f'<rect x="1" y="1" width="5" height="{H - 2}" fill="{lane}"/>')
    if band:
        data = base64.b64encode((HERE / "shots" / f'{p["shot"]}.jpg').read_bytes()).decode()
        fit = "xMidYMid meet" if p.get("shot_fit") == "meet" else "xMidYMid slice"
        parts.append(f'<clipPath id="band"><path d="M6 1 H{W - 26} L{W - 1} 26 V{band} H6 Z"/></clipPath>')
        parts.append(f'<g clip-path="url(#band)"><rect x="6" y="1" width="{W - 7}" height="{band}" fill="#FFFFFF"/>'
                     f'<image x="6" y="1" width="{W - 7}" height="{band - 1}" preserveAspectRatio="{fit}" href="data:image/jpeg;base64,{data}"/>'
                     f'<rect x="6" y="{band - 40}" width="{W - 7}" height="40" fill="url(#fade)"/></g>')
        parts.append(f'<line x1="6" y1="{band}" x2="{W - 1}" y2="{band}" stroke="{lane}" stroke-width="2"/>')
    parts.append(f'<rect class="glint" x="1" y="1" width="140" height="2" fill="url(#g)"/>')
    parts.append(f'<g transform="translate(0 {band})">')
    # role lanes, top right
    rx = W - 40
    for role in reversed(p["roles"]):
        w = tw(role.upper(), 11, True) + 14
        rx -= w
        parts.append(f'<text class="role" x="{rx + 7:.0f}" y="{PAD + 8}" fill="{t["lane"][role]}">{escape(role.upper())}</text>')
        rx -= 4
    # number + title
    parts.append(f'<text class="num" x="{PAD}" y="{PAD + 36}" fill="{t["num"]}">{n:02d}</text>')
    title_size = 27
    while tw(p["title"], title_size, True) > W - PAD - 70 - PAD and title_size > 20:
        title_size -= 1
    parts.append(f'<text class="title" x="{PAD + 44}" y="{PAD + 36}" fill="{t["text"]}" font-size="{title_size}">{escape(p["title"])}</text>')
    # status pill
    label = p.get("pill", p["status"])
    pw = tw(label, 13, True) + 34
    py = PAD + 52
    parts.append(f'<rect x="{PAD + 44}" y="{py}" width="{pw:.0f}" height="24" rx="12" fill="{stat_col}" fill-opacity="0.14" stroke="{stat_col}" stroke-opacity="0.7"/>')
    dot = f'<circle class="pulse" cx="{PAD + 58}" cy="{py + 12}" r="4" fill="{stat_col}"/>' if p["status"] in ("Live", "Client") else f'<circle cx="{PAD + 58}" cy="{py + 12}" r="4" fill="{stat_col}"/>'
    parts.append(dot)
    parts.append(f'<text class="pill" x="{PAD + 68}" y="{py + 17}" fill="{stat_col}">{escape(label)}</text>')
    # impact (max 2 lines)
    lines = wrap(p["impact"], 20, W - 2 * PAD - 20)[:2]
    y = py + 62
    for ln in lines:
        parts.append(impact_line(ln, PAD, y, 20, t))
        y += 28
    # place + meta
    y += 4
    mx = PAD
    if p.get("place"):
        parts.append(f'<path transform="translate({mx} {y - 13}) scale(0.62)" d="M12 22s7-6.2 7-12a7 7 0 0 0-14 0c0 5.8 7 12 7 12z M12 12.5a2.5 2.5 0 1 0 0-5 2.5 2.5 0 0 0 0 5z" fill="none" stroke="{t["muted"]}" stroke-width="2"/>')
        parts.append(f'<text class="meta" x="{mx + 20}" y="{y}" fill="{t["text"]}" font-weight="700">{escape(p["place"])}</text>')
        mx += 20 + tw(p["place"], 15, True) + 12
    parts.append(f'<text class="meta" x="{mx:.0f}" y="{y}" fill="{t["muted"]}">{escape(p["meta"])}</text>')
    # tag chips
    cx, cy = PAD, 300 - PAD - 32
    for tag in p["tags"]:
        has = has_logo(tag)
        w = tw(tag, 14, True) + (48 if has else 28)
        if cx + w > W - PAD:
            break
        parts.append(f'<rect x="{cx}" y="{cy}" width="{w:.0f}" height="32" rx="16" fill="{t["chip"]}" stroke="{t["chip_line"]}"/>')
        if has:
            parts.append(logo_tile(tag, cx + 5, cy + 4, 24))
        parts.append(f'<text class="chip" x="{cx + (36 if has else 14):.0f}" y="{cy + 21}" fill="{t["text"]}">{escape(tag)}</text>')
        cx += w + 8
    parts.append("</g>")
    alt = f'{n:02d} {p["title"]}. {label}. {p["impact"]}. {(p.get("place") + ", ") if p.get("place") else ""}{p["meta"]}. Built with {", ".join(p["tags"])}.'
    return alt, f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" aria-labelledby="t">
  <title id="t">{escape(alt)}</title>
  <defs><linearGradient id="fade" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{t["panel"]}" stop-opacity="0"/><stop offset="1" stop-color="{t["panel"]}" stop-opacity="0.85"/></linearGradient><linearGradient id="g" x1="0" x2="1"><stop offset="0" stop-color="{lane}" stop-opacity="0"/><stop offset="0.5" stop-color="{lane}"/><stop offset="1" stop-color="{lane}" stop-opacity="0"/></linearGradient></defs>
  <style>
    text {{ font-family: {SANS}; }}
    .num {{ font-style: italic; font-weight: 800; font-size: 22px; }}
    .title {{ font-weight: 800; letter-spacing: -0.3px; }}
    .role {{ font-weight: 800; font-size: 11px; letter-spacing: 1.4px; }}
    .pill {{ font-weight: 700; font-size: 13px; }}
    .imp {{ font-weight: 700; font-size: 20px; }}
    .meta {{ font-size: 15px; }}
    .chip {{ font-weight: 600; font-size: 14px; }}
    .glint {{ animation: glint 6s ease-in-out infinite; }}
    @keyframes glint {{ 0% {{ transform: translateX(-140px); }} 60%, 100% {{ transform: translateX({W}px); }} }}
    .pulse {{ animation: pulse 2.4s ease-in-out infinite; }}
    @keyframes pulse {{ 50% {{ opacity: 0.35; }} }}
    {REDUCED}
  </style>
  {''.join(parts)}
</svg>
"""


def main():
    OUT.mkdir(exist_ok=True)
    meta = {}
    for group, items in (("project", PROJECTS), ("client", CLIENTS)):
        for i, p in enumerate(items, 1):
            for theme, t in THEMES.items():
                alt, svg = card(p, i, t, theme)
                (OUT / f"{group}-{p['slug']}-{theme}.svg").write_text(svg, encoding="utf-8")
            meta[f"{group}-{p['slug']}"] = {"alt": alt, "links": p["links"], "group": group}
    (OUT / "cards.json").write_text(json.dumps(meta, indent=1, ensure_ascii=False))
    print("wrote", len(meta) * 2, "cards")


if __name__ == "__main__":
    main()
