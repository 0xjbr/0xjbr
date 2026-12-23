"""Draw the static artwork in assets/. Run by hand after changing the design."""
import random
from pathlib import Path

OUT = Path(__file__).resolve().parent / "assets"
G, C, M, T, D = "#00ff9c", "#00e5ff", "#ff2bd6", "#d7ffe9", "#5f8f86"
FONT = "font-family:ui-monospace,'Cascadia Code',Consolas,Menlo,'DejaVu Sans Mono',monospace"


def svg(w, h, title, css, body):
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" role="img" aria-label="{title}">'
        f"<title>{title}</title><style>text{{{FONT}}}{css}</style>"
        '<defs><filter id="g" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="4" result="b"/>'
        '<feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter>'
        f'<clipPath id="card"><rect width="{w}" height="{h}" rx="14"/></clipPath></defs>'
        f'<g clip-path="url(#card)"><rect width="{w}" height="{h}" fill="#04080c"/>{body}</g>'
        f'<rect x="1" y="1" width="{w-2}" height="{h-2}" rx="13" fill="none" stroke="{G}" stroke-opacity=".35" stroke-width="2"/></svg>\n'
    )


def header():
    r = random.Random(1337)
    w, h = 900, 320
    glyphs = "01アイウエカキクケサシスセ0x7F$#<>{}"
    rain = []
    for i in range(45):
        x, n, dur = 10 + i * 20, r.randint(8, 15), r.uniform(5, 12)
        spans = "".join(
            f'<tspan x="{x}" dy="18" fill-opacity="{(k + 1) / n:.2f}"{" fill=\"#eafff5\"" if k == n - 1 else ""}>{r.choice(glyphs).replace("<", "&lt;").replace(">", "&gt;")}</tspan>'
            for k in range(n)
        )
        rain.append(f'<text class="rain" y="-{n * 18}" style="animation-duration:{dur:.1f}s;animation-delay:-{r.uniform(0, 12):.1f}s">{spans}</text>')
    title = '<text x="48" y="168" class="h {c}" fill="{f}">0xJBR</text>'
    hood = f"""
    <g transform="translate(638 40)">
      <ellipse cx="85" cy="130" rx="150" ry="140" fill="url(#halo)"/>
      <path d="M85 0C35 4 12 48 10 100C8 140-12 160-50 182C-72 196-80 230-82 290H252C250 230 242 196 220 182C182 160 162 140 160 100C158 48 135 4 85 0Z" fill="#071218" stroke="{G}" stroke-width="2.5" filter="url(#g)"/>
      <path d="M85 26C52 30 38 62 38 98C38 138 60 164 85 176C110 164 132 138 132 98C132 62 118 30 85 26Z" fill="#010304" stroke="{C}" stroke-opacity=".6" stroke-width="1.5"/>
      <path d="M38 98C20 140 10 170-20 200M132 98C150 140 160 170 190 200M85 176V206" fill="none" stroke="{G}" stroke-opacity=".35" stroke-width="1.5"/>
      <g class="eyes" filter="url(#g)"><path d="M52 92L77 101L74 108L56 104Z" fill="{G}"/><path d="M118 92L93 101L96 108L114 104Z" fill="{G}"/></g>
      <path d="M64 134h6l4-7 6 15 6-19 5 14 4-3h11" fill="none" stroke="{C}" stroke-width="2" class="wave"/>
      <path d="M-14 206H184L198 290H-28Z" fill="#0a1a20" stroke="{G}" stroke-width="2"/>
      <text x="85" y="256" text-anchor="middle" font-size="26" font-weight="700" fill="{G}" class="blink2" filter="url(#g)">&lt;/&gt;</text>
    </g>"""
    css = f"""
    .rain{{font-size:16px;fill:{G};opacity:.5;animation:fall linear infinite}}
    @keyframes fall{{from{{transform:translateY(0)}}to{{transform:translateY({h + 290}px)}}}}
    .h{{font-size:122px;font-weight:800;letter-spacing:-2px}}
    .a{{animation:ga 3.4s steps(1) infinite}}.b{{animation:gb 3.4s steps(1) infinite}}
    @keyframes ga{{0%,100%{{transform:translate(-3px,0)}}42%{{transform:translate(-10px,3px)}}45%{{transform:translate(6px,-3px)}}48%{{transform:translate(-3px,0)}}80%{{transform:translate(-14px,0)}}82%{{transform:translate(-3px,0)}}}}
    @keyframes gb{{0%,100%{{transform:translate(3px,0)}}42%{{transform:translate(10px,-3px)}}45%{{transform:translate(-6px,3px)}}48%{{transform:translate(3px,0)}}80%{{transform:translate(14px,2px)}}82%{{transform:translate(3px,0)}}}}
    .eyes{{animation:eyes 5s infinite}}@keyframes eyes{{0%,92%,100%{{opacity:1}}95%{{opacity:.05}}}}
    .wave,.blink2{{animation:bl 1.6s ease-in-out infinite}}@keyframes bl{{50%{{opacity:.35}}}}
    .scan{{animation:scan 5s linear infinite}}@keyframes scan{{from{{transform:translateY(-60px)}}to{{transform:translateY({h}px)}}}}
    .cur{{animation:cur 1s steps(1) infinite}}@keyframes cur{{50%{{opacity:0}}}}"""
    body = (
        f'<defs><radialGradient id="halo"><stop stop-color="{G}" stop-opacity=".3"/><stop offset="1" stop-color="{G}" stop-opacity="0"/></radialGradient>'
        f'<linearGradient id="fade"><stop stop-color="#04080c" stop-opacity=".93"/><stop offset=".6" stop-color="#04080c" stop-opacity=".78"/><stop offset="1" stop-color="#04080c" stop-opacity=".1"/></linearGradient>'
        f'<linearGradient id="sc" x2="0" y2="1"><stop stop-color="{C}" stop-opacity="0"/><stop offset="1" stop-color="{C}" stop-opacity=".16"/></linearGradient></defs>'
        + "".join(rain) + f'<rect width="{w}" height="{h}" fill="url(#fade)"/>' + hood
        + f'<text x="52" y="62" font-size="16" fill="{D}">root@0xjbr:~# ./identity --reveal</text>'
        + title.format(c="a", f=M) + title.format(c="b", f=C) + title.format(c="", f="#f2fffa")
        + f'<text x="54" y="212" font-size="25" font-weight="700" fill="{G}" filter="url(#g)">SAUD ALJABRI</text>'
        f'<text x="54" y="246" font-size="18" fill="{T}">OSINT / Web Security / Python Automation<tspan class="cur" fill="{G}"> █</tspan></text>'
        f'<text x="54" y="286" font-size="14" fill="{D}">[ think like an attacker, build like a defender ]</text>'
        f'<rect class="scan" width="{w}" height="60" fill="url(#sc)"/>'
    )
    return svg(w, h, "0xJBR, Saud Aljabri: OSINT, web security and Python automation", css, body)


def terminal():
    w, rows, css, t, y = 900, [], "", 0.4, 82
    cycle = 14  # seconds per loop; typing takes about 7

    def at(seconds):
        return f"{seconds / cycle * 100:.2f}%"

    def appear(cls, start):
        return (
            f"@keyframes {cls}{{0%,{at(start)}{{opacity:0}}{at(start + 0.15)},100%{{opacity:1}}}}"
            f".{cls}{{animation:{cls} {cycle}s infinite}}"
        )

    def typing(cls, start, dur, steps):
        return (
            f"@keyframes {cls}{{0%,{at(start)}{{clip-path:inset(0 100% 0 0);animation-timing-function:steps({steps})}}"
            f"{at(start + dur)},100%{{clip-path:inset(0 0 0 0)}}}}.{cls}{{animation:{cls} {cycle}s infinite}}"
        )

    script = [
        ("$", "whoami"), ("", "Saud Aljabri (0xjbr) - builder with a hacker mindset"),
        ("$", "cat focus.txt"), ("", "OSINT investigations | web app security | automation"),
        ("$", "nmap -sV 127.0.0.1"),
        ("h", "PORT       STATE   SERVICE"),
        ("o", "22/tcp     open    curiosity"), ("o", "443/tcp    open    python-automation"), ("o", "1337/tcp   open    osint-recon"),
        ("$", "./rules --show"), ("w", "Authorized targets only. Break to learn, report to fix."),
    ]
    for i, (kind, text) in enumerate(script):
        if kind == "$":
            y += 10 if i else 0
            dur = len(text) * 0.06
            css += appear(f"p{i}", max(t - 0.3, 0)) + typing(f"c{i}", t, dur, len(text))
            rows.append(f'<text x="34" y="{y}" class="p l p{i}">0xjbr@kernel<tspan fill="{C}">:~$</tspan></text><text x="206" y="{y}" class="t c{i}" fill="#fff">{text}</text>')
            t += dur + 0.35
        else:
            color = {"": T, "h": D, "o": G, "w": M}[kind]
            css += appear(f"c{i}", t)
            rows.append(f'<text x="34" y="{y}" class="l c{i}" fill="{color}" xml:space="preserve">{text}</text>')
            t += 0.25
        y += 28
    y += 10
    css += appear("end", t)
    rows.append(f'<g class="l end"><text x="34" y="{y}" class="p">0xjbr@kernel<tspan fill="{C}">:~$</tspan></text><rect class="cur" x="206" y="{y - 15}" width="10" height="19" fill="{G}"/></g>')
    h = y + 28
    css += f"text{{font-size:18px}}.p{{fill:{G};font-weight:700}}.cur{{animation:cur 1s steps(1) infinite}}@keyframes cur{{50%{{opacity:0}}}}"
    bar = (f'<rect width="{w}" height="44" fill="#0a141a"/><circle cx="28" cy="22" r="7" fill="#ff5f57"/><circle cx="52" cy="22" r="7" fill="#febc2e"/><circle cx="76" cy="22" r="7" fill="#28c840"/>'
           f'<text x="{w // 2}" y="28" text-anchor="middle" style="font-size:15px" fill="{D}">0xjbr@kernel: ~/recon</text>')
    return svg(w, h, "Terminal introducing Saud Aljabri: OSINT, web app security and automation", css, bar + "".join(rows))


ICONS = {
    "Nmap": '<circle r="20"/><circle r="11"/><path d="M0 0L15-13M-26 0h8M18 0h8M0-26v8M0 18v8"/><circle r="2.5" class="f"/>',
    "Burp Suite": '<path d="M5-26L-15 4H-2L-6 26L16-6H3Z"/>',
    "OSINT": '<circle cx="-5" cy="-5" r="16"/><path d="M7 7L23 23M-13-5a8 8 0 0 1 8-8"/>',
    "Linux": '<rect x="-25" y="-20" width="50" height="40" rx="5"/><path d="M-15-8L-5 0L-15 8M1 9H14"/>',
    "Web Security": '<path d="M0-26L22-17V0C22 14 12 22 0 27C-12 22-22 14-22 0V-17Z"/><path d="M-9 0L-2 8L11-8"/>',
    "Threat Intel": '<path d="M-27 0C-14-19 14-19 27 0C14 19-14 19-27 0Z"/><circle r="9"/><circle r="3" class="f"/>',
    "Python": '<path d="M-22 8V-2C-22-8-17-10-12-10H6V-18C6-24-12-24-12-18V-14M22-8V2C22 8 17 10 12 10H-6V18C-6 24 12 24 12 18V14"/><circle cx="-5" cy="-17" r="1.5" class="f"/><circle cx="5" cy="17" r="1.5" class="f"/>',
    "Flask": '<path d="M-8-25H8M-5-25V-8L-21 18C-23 23-20 25-16 25H16C20 25 23 23 21 18L5-8V-25M-14 9H14"/>',
    "FastAPI": '<circle r="25"/><path d="M4-16L-9 3H0L-4 16L10-4H1Z"/>',
    "JavaScript": '<path d="M-9-22C-19-22-13-3-24 0C-13 3-19 22-9 22M9-22C19-22 13-3 24 0C13 3 19 22 9 22"/><path d="M-6 0h.1M6 0h.1" stroke-width="5"/>',
    "Docker": '<path d="M-24 0H24C22 16 10 22-4 22C-16 22-24 14-24 0Z"/><path d="M-17-10h9v9h-9zM-5-10h9v9h-9zM7-10h9v9h-9zM-5-22h9v9h-9z"/>',
    "SQLite": '<ellipse cy="-17" rx="20" ry="8"/><path d="M-20-17V17C-20 28 20 28 20 17V-17M-20 0C-20 11 20 11 20 0"/>',
}


def arsenal():
    w, h, body = 900, 446, ""
    for i, (name, icon) in enumerate(ICONS.items()):
        row, col = divmod(i, 6)
        x, y, color = 85 + col * 146, 118 + row * 204, G if row == 0 else C
        body += (
            f'<g transform="translate({x} {y})"><g class="hex" style="animation-delay:{i * 0.35:.2f}s"><path d="M0-56L48-28V28L0 56L-48 28V-28Z" fill="{color}" fill-opacity=".06" stroke="{color}" stroke-width="2"/></g>'
            f'<path class="orb" style="animation-delay:-{i * 0.4:.1f}s" d="M0-56L48-28V28L0 56L-48 28V-28Z" fill="none" stroke="#fff" stroke-width="2.5" stroke-dasharray="26 310"/>'
            f'<g fill="none" stroke="{color}" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round" style="--c:{color}">{icon}</g>'
            f'<text y="82" text-anchor="middle" font-size="16" font-weight="600" fill="{T}">{name}</text></g>'
        )
    css = """.f{fill:var(--c);stroke:none}.hex{animation:pulse 4.2s ease-in-out infinite}@keyframes pulse{0%,100%{opacity:.45}15%{opacity:1}}
    .orb{animation:orb 4s linear infinite}@keyframes orb{to{stroke-dashoffset:-336}}"""
    label = f'<text x="37" y="38" font-size="16" fill="{G}">// recon + security</text><text x="37" y="242" font-size="16" fill="{C}">// build + automate</text>'
    return svg(w, h, "Tools: " + ", ".join(ICONS), css, label + body)


PROJECTS = {
    "Cybersecurity-Tools-Library": ("OSINT", M, "Website", ("Hand-picked security tools, labs and courses, with search,", "filters and learning paths for beginners and pros")),
    "phishing-link-checker": ("Phishing", G, "Website", ("Explains why a suspicious link", "is a trap, in plain words")),
    "ghost-check": ("Threat Intel", C, "Website", ("See what sites learn about you", "and whether your VPN works")),
    "ghost-phone": ("Ghost", M, "Website", ("Make your iPhone or Android", "say less about you")),
    "ghost-pc": ("Ghost", G, "Website", ("Privacy steps for Windows,", "macOS and Linux")),
    "web-header-audit": ("Web Security", C, "Python", ("Grades a site's headers, cookies", "and TLS certificate, A to F")),
    "daily-security-digest": ("Nmap", G, "Python", ("Exploited vulnerabilities from", "CISA, reported every day")),
}

CARD_ICONS = {
    **ICONS,
    "Phishing": '<path d="M8-24V8a14 14 0 0 1-28 0V-2l10 8"/><circle cx="8" cy="-24" r="4"/>',
    "Ghost": '<path d="M-20 24V-4a20 20 0 0 1 40 0V24l-7-6-6 6-7-6-7 6-6-6Z"/><circle cx="-7" cy="-4" r="2.500"/><circle cx="7" cy="-4" r="2.500"/>',
}


def card(name):
    icon, color, language, lines = PROJECTS[name]
    w, h = (890 if name == "Cybersecurity-Tools-Library" else 440), 170
    edge = 2 * (w + h)
    css = f""".f{{fill:{color};stroke:none}}.run{{animation:run 7s linear infinite}}@keyframes run{{to{{stroke-dashoffset:-{edge}}}}}
    .ic{{animation:gl 3.5s ease-in-out infinite}}@keyframes gl{{50%{{opacity:.45}}}}"""
    body = (
        f'<rect class="run" x="2" y="2" width="{w - 4}" height="{h - 4}" rx="12" fill="none" stroke="{color}" stroke-width="3" stroke-dasharray="110 {edge - 110}"/>'
        f'<g class="ic" transform="translate(52 62)" fill="none" stroke="{color}" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round">{CARD_ICONS[icon]}</g>'
        f'<text x="100" y="50" font-size="21" font-weight="700" fill="{color}">{name}</text>'
        + "".join(f'<text x="100" y="{80 + i * 22}" font-size="15" fill="{T}">{line}</text>' for i, line in enumerate(lines))
        + f'<circle cx="105" cy="138" r="5" fill="{color}"/><text x="118" y="143" font-size="14" fill="{D}">{language}</text>'
        f'<text x="{w - 28}" y="143" text-anchor="end" font-size="14" fill="{color}">open &gt;</text>'
    )
    return svg(w, h, f"{name}: {' '.join(lines)}", css, body)


if __name__ == "__main__":
    for name, draw in {"header": header, "terminal": terminal, "arsenal": arsenal}.items():
        (OUT / f"{name}.svg").write_text(draw(), encoding="utf-8", newline="\n")
    for name in PROJECTS:
        (OUT / f"card-{name}.svg").write_text(card(name), encoding="utf-8", newline="\n")
