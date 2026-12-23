"""Redraw assets/radar.svg from CISA's Known Exploited Vulnerabilities catalog.

Run daily by GitHub Actions. If the catalog can't be reached, it exits with an
error and the previous picture stays.
"""
import json
import math
import urllib.request
from html import escape
from pathlib import Path

from art import C, D, G, M, OUT, T, svg

URL = "https://raw.githubusercontent.com/cisagov/kev-data/develop/known_exploited_vulnerabilities.json"


def clip(text, size):
    return escape(text if len(text) <= size else text[: size - 1].rstrip() + "…")


def main():
    with urllib.request.urlopen(URL, timeout=60) as response:
        catalog = json.load(response)
    items = sorted(catalog["vulnerabilities"], key=lambda v: (v["dateAdded"], v["cveID"]), reverse=True)
    w, h, cx, cy, period = 900, 360, 180, 190, 5
    body = "".join(f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="{G}" stroke-opacity=".3"/>' for r in (35, 70, 105, 140))
    body += f'<path d="M{cx - 140} {cy}h280M{cx} {cy - 140}v280" stroke="{G}" stroke-opacity=".2"/>'
    a = math.radians(50)
    wedge = f"M{cx} {cy}L{cx + 140 * math.cos(-a):.1f} {cy + 140 * math.sin(-a):.1f}A140 140 0 0 1 {cx + 140} {cy}Z"
    body += f'<g class="sweep"><path d="{wedge}" fill="{G}" fill-opacity=".16"/><path d="M{cx} {cy}h140" stroke="{G}" stroke-width="2.5"/></g>'
    body += f'<text x="340" y="46" font-size="20" font-weight="700" fill="{G}" filter="url(#g)">LIVE THREAT RADAR</text>'
    body += f'<text x="340" y="72" font-size="14" fill="{D}">{len(items)} vulnerabilities exploited in the wild | CISA KEV {escape(catalog["catalogVersion"])}</text>'
    for i, v in enumerate(items[:6]):
        angle, radius, y = (i * 137 + 25) % 360, 48 + (i * 37) % 82, 112 + i * 40
        x1, y1 = cx + radius * math.cos(math.radians(angle)), cy + radius * math.sin(math.radians(angle))
        color = M if v["dateAdded"] == items[0]["dateAdded"] else C
        delay = angle / 360 * period - period
        body += f'<circle class="blip" style="animation-delay:{delay:.2f}s" cx="{x1:.1f}" cy="{y1:.1f}" r="6" fill="{color}" filter="url(#g)"/>'
        body += (
            f'<circle cx="346" cy="{y - 5}" r="4" fill="{color}"/><text x="362" y="{y}" font-size="16" font-weight="700" fill="{color}">{escape(v["cveID"])}</text>'
            f'<text x="532" y="{y}" font-size="15" fill="{T}">{clip(v["product"], 28)}</text><text x="866" y="{y}" text-anchor="end" font-size="14" fill="{D}">{v["dateAdded"][5:]}</text>'
        )
    css = f""".sweep{{transform-origin:{cx}px {cy}px;animation:sw {period}s linear infinite}}@keyframes sw{{to{{transform:rotate(360deg)}}}}
    .blip{{animation:bp {period}s linear infinite}}@keyframes bp{{0%{{opacity:1}}70%,99%{{opacity:.15}}}}"""
    body += f'<text x="340" y="342" font-size="13" fill="{D}">pink = newest batch, updated daily by GitHub Actions</text>'
    (OUT / "radar.svg").write_text(svg(w, h, "Radar of the latest actively exploited vulnerabilities", css, body), encoding="utf-8", newline="\n")


if __name__ == "__main__":
    main()
