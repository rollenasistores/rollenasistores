#!/usr/bin/env python3
"""Draws the images used in README.md into assets/. Run: python3 build.py"""
import math

WARM = ("#FFB84D", "#FF6B6B")
COOL = ("#8CBFFF", "#9E80FF")
MINT = ("#33CCFF", "#00FF99")
GREEN = "#5CE680"
RED = "#FF6B66"
SANS = '-apple-system, BlinkMacSystemFont, "Segoe UI", Helvetica, Arial, sans-serif'
MONO = 'ui-monospace, SFMono-Regular, "SF Mono", Menlo, Consolas, monospace'

DEFS = f"""
    <linearGradient id="warm" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{WARM[0]}"/><stop offset="1" stop-color="{WARM[1]}"/></linearGradient>
    <linearGradient id="cool" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{COOL[0]}"/><stop offset="1" stop-color="{COOL[1]}"/></linearGradient>
    <linearGradient id="mint" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{MINT[0]}"/><stop offset="1" stop-color="{MINT[1]}"/></linearGradient>
    <radialGradient id="glowMint"><stop offset="0" stop-color="{MINT[0]}" stop-opacity="0.4"/><stop offset="1" stop-color="{MINT[0]}" stop-opacity="0"/></radialGradient>
    <radialGradient id="glowWarm"><stop offset="0" stop-color="{WARM[1]}" stop-opacity="0.5"/><stop offset="1" stop-color="{WARM[1]}" stop-opacity="0"/></radialGradient>
    <radialGradient id="glowCool"><stop offset="0" stop-color="{COOL[1]}" stop-opacity="0.55"/><stop offset="1" stop-color="{COOL[1]}" stop-opacity="0"/></radialGradient>
    <radialGradient id="glowGreen"><stop offset="0" stop-color="#34D399" stop-opacity="0.4"/><stop offset="1" stop-color="#34D399" stop-opacity="0"/></radialGradient>"""

STYLE = f"""
      text {{ font-family: {SANS}; }}
      .mono {{ font-family: {MONO}; }}
      .kicker {{ font-size: 12px; font-weight: 700; letter-spacing: 2.4px; }}
      .title {{ font-size: 36px; font-weight: 800; letter-spacing: -1.2px; fill: #fff; }}
      .body {{ font-size: 16px; fill: #fff; fill-opacity: 0.7; }}
      .cmd {{ font-size: 12.5px; fill: #fff; fill-opacity: 0.55; }}
      .driftA {{ animation: drift 14s ease-in-out infinite alternate; }}
      .driftB {{ animation: drift 18s ease-in-out infinite alternate-reverse; }}
      .twinkle {{ animation: twinkle 3.2s ease-in-out infinite alternate; }}
      .bar {{ animation: beat 1.1s ease-in-out infinite alternate; transform-box: fill-box; transform-origin: 50% 100%; }}
      .pulse {{ animation: pulse 1.4s ease-in-out infinite alternate; transform-box: fill-box; transform-origin: center; }}
      .blink {{ animation: blink 1.1s steps(2) infinite; }}
      @keyframes drift {{ from {{ transform: translateX(-50px); }} to {{ transform: translateX(70px); }} }}
      @keyframes twinkle {{ from {{ opacity: 0.15; }} to {{ opacity: 0.9; }} }}
      @keyframes beat {{ from {{ transform: scaleY(0.3); }} to {{ transform: scaleY(1); }} }}
      @keyframes pulse {{ from {{ transform: scale(0.75); opacity: 0.6; }} to {{ transform: scale(1.15); opacity: 1; }} }}
      @keyframes blink {{ from {{ opacity: 1; }} to {{ opacity: 0; }} }}
      @media (prefers-reduced-motion: reduce) {{ * {{ animation: none !important; }} }}"""


def rnd(i, n):
    v = math.sin(i * 127.1 + n * 311.7) * 43758.5453
    return v - math.floor(v)


def stars(count, width, height):
    out = []
    for i in range(count):
        color = WARM[0] if rnd(i, 3) > 0.5 else COOL[0]
        out.append(f'<circle class="twinkle" cx="{rnd(i, 1) * width:.0f}" cy="{rnd(i, 2) * height:.0f}" r="{1 + rnd(i, 4) * 1.6:.1f}" fill="{color}" style="animation-delay:-{rnd(i, 5) * 3:.1f}s"/>')
    return "\n    ".join(out)


def svg(name, width, height, label, body, extra_style=""):
    text = f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} {height}" width="{width}" height="{height}" role="img" aria-label="{label}">
  <defs>{DEFS}
    <clipPath id="frame"><rect width="{width}" height="{height}" rx="26"/></clipPath>
    <style>{STYLE}{extra_style}
    </style>
  </defs>
  <g clip-path="url(#frame)">
{body}
  </g>
  <rect x="0.75" y="0.75" width="{width - 1.5}" height="{height - 1.5}" rx="25.25" fill="none" stroke="#fff" stroke-opacity="0.1" stroke-width="1.5"/>
</svg>
"""
    open(f"assets/{name}.svg", "w").write(text)


def equaliser(x, y, height=16):
    return "".join(f'<rect class="bar" x="{x + i * 8}" y="{y}" width="4" height="{height}" rx="2" fill="url(#warm)" style="animation-delay:-{i * 0.37:.2f}s"/>' for i in range(3))


# ── The banner: a notch that opens on a Claude Code approval, then closes again ──

LOOP = 'dur="9s" repeatCount="indefinite" keyTimes="0;0.1;0.18;0.72;0.79;1" calcMode="spline" keySplines="0 0 1 1;0.3 1.5 0.5 1;0 0 1 1;0.5 0 0.2 1;0 0 1 1"'
diff = [("-", "const total = items.length * price", RED), ("+", "const total = items.reduce((sum, item) => sum + item.price * item.qty, 0)", GREEN), ("+", 'if (total &lt; 0) throw new Error("negative total")', GREEN)]
lines = "".join(
    f'<rect x="352" y="{70 + i * 21}" width="496" height="18" rx="4" fill="{color}" fill-opacity="0.14"/>'
    f'<text class="mono" x="360" y="{83 + i * 21}" font-size="10.5" fill="{color}">{sign} {code}</text>'
    for i, (sign, code, color) in enumerate(diff)
)
phrases = ["Native Mac apps in Swift.", "Web products with Laravel, Vue and Next.js.", "Developer tools I wanted to exist."]
rotating = "".join(f'<text class="phrase" x="600" y="400" text-anchor="middle" font-size="24" font-weight="600" fill="url(#warm)" style="animation-delay:-{(3 - i) % 3 * 3}s">{p}</text>' for i, p in enumerate(phrases))

svg("hero", 1200, 460, "Rollen Jay Asistores. Native Mac apps and web products, built in the Philippines.", f"""    <rect width="1200" height="460" fill="#0b0a12"/>
    <ellipse class="driftA" cx="300" cy="170" rx="460" ry="320" fill="url(#glowWarm)"/>
    <ellipse class="driftB" cx="900" cy="280" rx="500" ry="340" fill="url(#glowCool)"/>
    {stars(34, 1200, 460)}
    <rect x="500" y="-30" width="200" height="64" rx="20" fill="#000">
      <animate attributeName="x" values="500;500;320;320;500;500" {LOOP}/>
      <animate attributeName="width" values="200;200;560;560;200;200" {LOOP}/>
      <animate attributeName="height" values="64;64;214;214;64;64" {LOOP}/>
    </rect>
    <g opacity="0">
      <animate attributeName="opacity" values="0;0;1;1;0;0" keyTimes="0;0.17;0.23;0.69;0.72;1" dur="9s" repeatCount="indefinite"/>
      <rect x="336" y="34" width="528" height="138" rx="16" fill="#fff" fill-opacity="0.07" stroke="#fff" stroke-opacity="0.1"/>
      <text x="352" y="57" font-size="9.5" font-weight="700" letter-spacing="1" fill="#fff" fill-opacity="0.5">CLAUDE CODE WANTS PERMISSION</text>
      {lines}
      <rect x="352" y="138" width="126" height="24" rx="12" fill="#fff" fill-opacity="0.12"/>
      <text x="415" y="154" text-anchor="middle" font-size="11" font-weight="600" fill="#fff">Answer in terminal</text>
      <rect x="712" y="138" width="62" height="24" rx="12" fill="{RED}" fill-opacity="0.16"/>
      <text x="743" y="154" text-anchor="middle" font-size="11" font-weight="600" fill="{RED}">Deny</text>
      <rect x="782" y="138" width="66" height="24" rx="12" fill="{GREEN}">
        <animate attributeName="fill-opacity" values="1;0.55;1" dur="1.2s" repeatCount="indefinite"/>
      </rect>
      <text x="815" y="154" text-anchor="middle" font-size="11" font-weight="700" fill="#000">Allow</text>
    </g>
    <g>
      <animate attributeName="opacity" values="1;1;0;0;1;1" keyTimes="0;0.1;0.14;0.76;0.8;1" dur="9s" repeatCount="indefinite"/>
      {equaliser(664, 9)}
    </g>
    <text x="600" y="296" text-anchor="middle" font-size="74" font-weight="800" letter-spacing="-2.8" fill="#fff">Rollen Jay Asistores</text>
    <text x="600" y="346" text-anchor="middle" font-size="25" font-weight="500" fill="#fff" fill-opacity="0.66">Full-stack developer in the Philippines</text>
    {rotating}""", """
      .phrase { opacity: 0; animation: phrase 9s ease-in-out infinite; }
      @keyframes phrase { 0% { opacity: 0; transform: translateY(10px); } 5%, 28% { opacity: 1; transform: none; } 33%, 100% { opacity: 0; transform: translateY(-10px); } }""")


# ── Project cards ──

def card(name, label, glow, kicker, kicker_fill, title, body_lines, command, art):
    body = "".join(f'<text class="body" x="34" y="{132 + i * 24}">{line}</text>' for i, line in enumerate(body_lines))
    svg(name, 590, 340, label, f"""    <rect width="590" height="340" fill="#0d0c14"/>
    <ellipse class="driftA" cx="120" cy="40" rx="330" ry="240" fill="url(#{glow})"/>
    {stars(7, 590, 150)}
    <text class="kicker" x="34" y="56" fill="{kicker_fill}">{kicker}</text>
    <text class="title" x="34" y="98">{title}</text>
    {body}
    {art}
    <text class="mono cmd" x="34" y="312"><tspan fill="{GREEN}" fill-opacity="1">$</tspan> {command}</text>""")


def session(y, text, states):
    """One session row. `states` is a list of (label, colour, opacity animation or None)."""
    pills = ""
    for label, color, values in states:
        anim = f'<animate attributeName="opacity" values="{values}" keyTimes="0;0.45;0.5;0.95;1" dur="7s" repeatCount="indefinite"/>' if values else ""
        pills += f'<g>{anim}<circle class="pulse" cx="46" cy="{y - 4}" r="4" fill="{color}"/><rect x="{540 - len(label) * 6.6 - 18:.0f}" y="{y - 15}" width="{len(label) * 6.6 + 18:.0f}" height="22" rx="11" fill="{color}" fill-opacity="0.16"/><text x="{540 - (len(label) * 6.6 + 18) / 2:.0f}" y="{y}" text-anchor="middle" font-size="11" font-weight="700" fill="{color}">{label}</text></g>'
    return f'<text x="62" y="{y}" font-size="13" font-weight="600" fill="#fff">{text}</text>{pills}'


perch_art = f"""<rect x="215" y="-22" width="160" height="46" rx="15" fill="#000"/>{equaliser(338, 5, 12)}
    <rect x="34" y="198" width="522" height="84" rx="14" fill="#fff" fill-opacity="0.06" stroke="#fff" stroke-opacity="0.09"/>
    {session(224, "Fix the failing checkout test", [("Working", WARM[0], "1;1;0;0;1"), ("Done", GREEN, "0;0;1;1;0")])}
    {session(250, "Add the pricing page", [("Needs you", "#FFD60A", None)])}
    {session(274, "Update the README", [("Done", GREEN, None)])}"""
card("perch", "Perch: a Mac notch app built around Claude Code.", "glowWarm", "MAC APP · SWIFT", "url(#warm)", "Perch",
     ["A Mac notch app built around Claude Code. Approvals,", "session status, usage and cost, and CPU and GPU temperature."],
     "brew install --cask rollenasistores/tap/perch", perch_art)

points = [(34 + i * 14.5, 262 - (18 + 22 * math.sin(i * 0.55) + 14 * math.sin(i * 1.3 + 1) + (20 if 22 < i < 27 else 0))) for i in range(37)]
path = "M" + " L".join(f"{x:.1f} {y:.1f}" for x, y in points)
rack_art = f"""<rect x="34" y="198" width="522" height="84" rx="14" fill="#fff" fill-opacity="0.06" stroke="#fff" stroke-opacity="0.09"/>
    <circle class="pulse" cx="52" cy="216" r="4" fill="{GREEN}"/>
    <text class="mono" x="64" y="220" font-size="11.5" fill="#fff" fill-opacity="0.8">web-01 · connected over SSH</text>
    <text class="mono" x="540" y="220" text-anchor="end" font-size="11.5" fill="{COOL[0]}">CPU 34%</text>
    <path d="{path} L556 282 L34 282 Z" fill="url(#cool)" fill-opacity="0.12"/>
    <path d="{path}" fill="none" stroke="url(#cool)" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round" pathLength="1" stroke-dasharray="1" stroke-dashoffset="1">
      <animate attributeName="stroke-dashoffset" values="1;0;0;1" keyTimes="0;0.45;0.9;1" dur="7s" repeatCount="indefinite"/>
    </path>"""
card("rackside", "Rackside: a native Mac app for looking after Linux servers over SSH.", "glowCool", "MAC APP · SWIFT", "url(#cool)", "Rackside",
     ["Look after Linux servers over SSH from a native Mac app.", "Processes, Docker, logs, firewall. Nothing to install on the server."],
     "brew install --cask rollenasistores/rackside/rackside", rack_art)

# Roost: windows opening one after another, each splitting the space of the one before it.
def tile(x, y, width, height, appear, grow=None, until=1.0):
    """One window. It fades in at `appear`, keeps the gradient border until `until`, and `grow` animates one side."""
    fade = f'<animate attributeName="opacity" values="0;0;1;1" keyTimes="0;{appear};{appear + 0.05:.2f};1" dur="8s" repeatCount="indefinite"/>' if appear else ""
    size = ""
    if grow:
        attribute, start_value, end_value, at = grow
        size = f'<animate attributeName="{attribute}" values="{start_value};{start_value};{end_value};{end_value}" keyTimes="0;{at};{at + 0.05:.2f};1" dur="8s" repeatCount="indefinite" calcMode="spline" keySplines="0 0 1 1;0.3 0 0.2 1;0 0 1 1"/>'
    if grow:  # Without animation the card shows the finished layout.
        width, height = (grow[2], height) if grow[0] == "width" else (width, grow[2])
    edge = f'<animate attributeName="stroke-opacity" values="1;1;0;0" keyTimes="0;{until};{until + 0.05:.2f};1" dur="8s" repeatCount="indefinite"/>' if until < 1 else ""
    return f'<rect x="{x}" y="{y}" width="{width}" height="{height}" rx="7" fill="#fff" fill-opacity="0.08" stroke="url(#mint)" stroke-width="2">{fade}{size}{edge}</rect>'


roost_art = f"""<g><animate attributeName="opacity" values="1;1;0;0" keyTimes="0;0.93;0.97;1" dur="8s" repeatCount="indefinite"/>
    {tile(35, 199, 520, 82, 0, ("width", 520, 257, 0.15), 0.15)}
    {tile(298, 199, 257, 82, 0.15, ("height", 82, 38, 0.35), 0.35)}
    {tile(298, 243, 257, 38, 0.35, ("width", 257, 125, 0.55), 0.55)}
    {tile(430, 243, 125, 38, 0.55)}</g>"""
card("roost", "Roost: dynamic tiling for macOS in the manner of Hyprland.", "glowMint", "MAC APP · SWIFT", "url(#mint)", "Roost",
     ["Dynamic tiling for macOS in the manner of Hyprland. Dwindle", "layout, workspaces, gaps and a gradient border, from the keyboard."],
     "git clone https://github.com/rollenasistores/roost", roost_art)

# DevSum: a terminal that types out a commit.
term = [("$ devsum commit", "#fff", 0.9), ("feat(checkout): validate the order total", GREEN, 1), ("Committed to fix/checkout-total", "#fff", 0.5)]
term_lines = "".join(
    f'<text class="mono" x="50" y="{222 + i * 22}" font-size="12" fill="{color}" fill-opacity="{opacity}" opacity="0">{text}<animate attributeName="opacity" values="0;0;1;1;0" keyTimes="0;{0.08 + i * 0.14:.2f};{0.12 + i * 0.14:.2f};0.92;1" dur="8s" repeatCount="indefinite"/></text>'
    for i, (text, color, opacity) in enumerate(term)
)
devsum_art = f"""<rect x="34" y="198" width="522" height="84" rx="14" fill="#000" fill-opacity="0.45" stroke="#fff" stroke-opacity="0.1"/>
    {term_lines}"""
card("devsum", "DevSum: a command-line tool that writes commit messages and work summaries from your Git history.", "glowGreen", "CLI · TYPESCRIPT", GREEN, "DevSum",
     ["A command-line tool that writes commit messages, manages", "branches and turns your Git history into work summaries."],
     "npm install -g @rollenasistores/devsum", devsum_art)

# ── What I work with: rows of chips ──
rows = [("MAC", "url(#warm)", ["Swift", "SwiftUI", "AppKit", "Swift Package Manager"]),
        ("WEB", "url(#cool)", ["TypeScript", "Next.js", "React", "Vue", "Tailwind CSS"]),
        ("BACKEND", GREEN, ["Laravel", "PHP", "MySQL", "Node.js"])]
chips = ""
for r, (label, fill, items) in enumerate(rows):
    y = 34 + r * 52
    chips += f'<text class="kicker" x="34" y="{y + 23}" fill="{fill}">{label}</text>'
    x = 150
    for item in items:
        width = len(item) * 8.6 + 30
        chips += f'<rect x="{x:.0f}" y="{y}" width="{width:.0f}" height="36" rx="18" fill="#fff" fill-opacity="0.07" stroke="#fff" stroke-opacity="0.13"/><text x="{x + width / 2:.0f}" y="{y + 23}" text-anchor="middle" font-size="15" font-weight="600" fill="#fff" fill-opacity="0.9">{item}</text>'
        x += width + 10
svg("stack", 1200, 34 * 2 + 52 * 3 - 16, "What I work with. Mac: Swift, SwiftUI, AppKit. Web: TypeScript, Next.js, React, Vue, Tailwind CSS. Backend: Laravel, PHP, MySQL, Node.js.", f"""    <rect width="1200" height="240" fill="#0d0c14"/>
    <ellipse class="driftA" cx="1050" cy="120" rx="380" ry="240" fill="url(#glowCool)" opacity="0.6"/>
    {chips}""")
print("wrote assets/")
