"""Real, full-colour tech logos for the README art.

Logo files in assets/logos/ are the ones the portfolio uses; anything else comes from
Simple Icons (CC0) drawn in the brand's own colour. Each logo sits on a small white
tile so dark marks (Express, Ollama) stay visible on dark cards.
"""
import base64
import json
from pathlib import Path

HERE = Path(__file__).parent
ICONS = json.loads((HERE / "icons.json").read_text())
BRAND = json.loads((HERE / "logos" / "brand-colors.json").read_text())

FILES = {
    "AWS": "aws", "Terraform": "terraform", "Docker": "docker", "Linux": "linux",
    "TypeScript": "typescript", "JavaScript": "javascript", "Python": "python", "React": "react",
    "Node": "node-js", "Express": "express-js", "Express.js": "express-js", "SQL (MySQL)": "mysql", "MySQL": "mysql",
    "Astro": "astro", "Cypress": "cypress", "FastAPI": "fastapi", "NestJS": "nestjs", "Next.js": "next-js",
    "Stripe": "stripe", "Supabase": "supabase", "SQLite": "sqlite", "Tailwind CSS": "tailwind-css",
    "Vite": "vite", "scikit-learn": "scikit-learn", "Claude API": "claude-api",
}

_cache = {}


def _data_uri(name):
    if name not in _cache:
        raw = (HERE / "logos" / f"{name}.svg").read_bytes()
        _cache[name] = "data:image/svg+xml;base64," + base64.b64encode(raw).decode()
    return _cache[name]


def has_logo(tag):
    return tag in FILES or tag in BRAND


def logo_tile(tag, x, y, size=24):
    """A white rounded tile with the real logo inside, or '' when there is none."""
    if not has_logo(tag):
        return ""
    pad = size * 0.14
    inner = size - 2 * pad
    out = [f'<rect x="{x}" y="{y}" width="{size}" height="{size}" rx="{size * 0.24:.1f}" fill="#FFFFFF" stroke="#00000014"/>']
    if tag in FILES:
        out.append(f'<image x="{x + pad:.1f}" y="{y + pad:.1f}" width="{inner:.1f}" height="{inner:.1f}" '
                   f'preserveAspectRatio="xMidYMid meet" href="{_data_uri(FILES[tag])}"/>')
    else:
        s = inner / 24
        out.append(f'<path transform="translate({x + pad:.1f} {y + pad:.1f}) scale({s:.3f})" d="{ICONS[tag]["d"]}" fill="{BRAND[tag]}"/>')
    return "".join(out)
