"""Generate assets/banner-dark.svg and assets/banner-light.svg.

The right-hand graph is a layered map: engineering domains -> projects ->
kinds of evidence. Edges come from data/projects.json, so the banner stays in
step with the project list. Run from the repo root: python scripts/make_banner.py
"""

from __future__ import annotations

import json
from pathlib import Path
from xml.sax.saxutils import escape

ROOT = Path(__file__).resolve().parent.parent
W, H = 1280, 320

THEMES = {
    "dark": {
        "bg": "#0B1018",
        "grid": "#FFFFFF",
        "grid_opacity": "0.045",
        "ink": "#E8ECF2",
        "muted": "#8A94A6",
        "accent": "#22D3EE",
        "edge": "#5B6578",
        "node": "#131B27",
    },
    "light": {
        "bg": "#F6F7F9",
        "grid": "#0B1018",
        "grid_opacity": "0.05",
        "ink": "#0B1018",
        "muted": "#4B5565",
        "accent": "#0E7490",
        "edge": "#A3ACBA",
        "node": "#FFFFFF",
    },
}

FONT = "'Space Grotesk', Inter, 'Segoe UI', Helvetica, Arial, sans-serif"
MONO = "'JetBrains Mono', 'SFMono-Regular', Consolas, 'Liberation Mono', monospace"


def column(xs: float, n: int, top: float = 52, bottom: float = 268) -> list[tuple[float, float]]:
    step = (bottom - top) / (n - 1) if n > 1 else 0
    return [(xs, top + i * step) for i in range(n)]


def curve(a: tuple[float, float], b: tuple[float, float]) -> str:
    mx = (a[0] + b[0]) / 2
    return f"M{a[0]:.1f},{a[1]:.1f} C{mx:.1f},{a[1]:.1f} {mx:.1f},{b[1]:.1f} {b[0]:.1f},{b[1]:.1f}"


def build(theme: dict[str, str]) -> str:
    data = json.loads((ROOT / "data" / "projects.json").read_text(encoding="utf-8"))
    domains: list[str] = data["domains"]
    projects = [p for p in data["projects"] if p.get("featured")]
    evidence = ["tests", "audit", "human gate"]

    d_pos = dict(zip(domains, column(800, len(domains), 70, 250)))
    p_pos = {p["name"]: xy for p, xy in zip(projects, column(985, len(projects)))}
    e_pos = dict(zip(evidence, column(1170, len(evidence), 100, 220)))

    out: list[str] = []
    a = out.append
    a(
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" '
        'role="img" aria-labelledby="t d">'
    )
    a('<title id="t">Mummuluri Sandeep Sunny: Cybersecurity and Agentic AI Engineer</title>')
    a(
        '<desc id="d">Banner with name and role. A layered graph links four engineering domains '
        "to six projects and to the kinds of evidence behind them.</desc>"
    )
    a(f'<rect width="{W}" height="{H}" fill="{theme["bg"]}"/>')

    # blueprint grid
    a(f'<g stroke="{theme["grid"]}" stroke-opacity="{theme["grid_opacity"]}" stroke-width="1">')
    for x in range(0, W + 1, 40):
        a(f'<line x1="{x}" y1="0" x2="{x}" y2="{H}"/>')
    for y in range(0, H + 1, 40):
        a(f'<line x1="0" y1="{y}" x2="{W}" y2="{y}"/>')
    a("</g>")

    # edges: domain -> project -> evidence
    a(f'<g fill="none" stroke="{theme["edge"]}" stroke-width="1" stroke-opacity="0.7">')
    for p in projects:
        for dom in p["domains"]:
            a(f'<path d="{curve(d_pos[dom], p_pos[p["name"]])}"/>')
        for ev in p["evidence_kinds"]:
            a(f'<path d="{curve(p_pos[p["name"]], e_pos[ev])}"/>')
    a("</g>")
    # one highlighted path per project's first domain, in the accent colour
    a(f'<g fill="none" stroke="{theme["accent"]}" stroke-width="1.4" stroke-opacity="0.85">')
    for p in projects[:3]:
        a(f'<path d="{curve(d_pos[p["domains"][0]], p_pos[p["name"]])}"/>')
    a("</g>")

    # nodes
    for x, y in d_pos.values():
        a(
            f'<rect x="{x - 5}" y="{y - 5}" width="10" height="10" fill="{theme["node"]}" '
            f'stroke="{theme["accent"]}" stroke-width="1.4"/>'
        )
    for name, (x, y) in p_pos.items():
        a(f'<circle cx="{x}" cy="{y}" r="4.5" fill="{theme["node"]}" stroke="{theme["ink"]}" stroke-width="1.2"/>')
        a(
            f'<text x="{x + 12}" y="{y + 4}" font-family="{FONT}" font-size="12" '
            f'fill="{theme["muted"]}">{escape(name)}</text>'
        )
    for label, (x, y) in e_pos.items():
        a(f'<circle cx="{x}" cy="{y}" r="3" fill="{theme["accent"]}"/>')
        a(
            f'<text x="{x + 10}" y="{y + 4}" font-family="{MONO}" font-size="10" letter-spacing="1" '
            f'fill="{theme["muted"]}">{escape(label.upper())}</text>'
        )

    # text block
    a(
        f'<text x="64" y="86" font-family="{MONO}" font-size="12" letter-spacing="3" '
        f'fill="{theme["accent"]}">SS / ENGINEERING PORTFOLIO</text>'
    )
    a(
        f'<text x="62" y="152" font-family="{FONT}" font-size="50" font-weight="600" '
        f'fill="{theme["ink"]}">Mummuluri Sandeep Sunny</text>'
    )
    a(
        f'<text x="64" y="194" font-family="{FONT}" font-size="22" '
        f'fill="{theme["ink"]}">Cybersecurity &amp; Agentic AI Engineer</text>'
    )
    a(
        f'<text x="64" y="232" font-family="{MONO}" font-size="12" letter-spacing="2" '
        f'fill="{theme["muted"]}">ENDPOINT SECURITY · CLOUD SECURITY · M.TECH CSE · APPLIED AI RESEARCH</text>'
    )
    a(f'<rect x="64" y="258" width="28" height="2" fill="{theme["accent"]}"/>')
    a(
        f'<text x="102" y="264" font-family="{FONT}" font-size="14" font-style="italic" '
        f'fill="{theme["muted"]}">Evidence before autonomy.</text>'
    )
    a("</svg>")
    return "\n".join(out) + "\n"


def main() -> None:
    for name, theme in THEMES.items():
        path = ROOT / "assets" / f"banner-{name}.svg"
        path.write_text(build(theme), encoding="utf-8")
        print(f"wrote {path.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
