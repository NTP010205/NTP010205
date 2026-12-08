"""Generate animated Cyber-Sapphire Blue SVG assets for the NTP010205 GitHub profile README.

Usage (from the repo root):
    python scripts/gen_svgs.py            # writes into ./assets
    python scripts/gen_svgs.py <out_dir>  # writes somewhere else

Generates:
    header.svg, footer.svg                                  widescreen Cyber-Ocean Sapphire banner & footer
    divider.svg                                             dual-rail sapphire circuit horizon divider
    terminal.svg, ai-radar.svg                              2-column About Me IDE + AI architecture HUD
    spotlight-cv.svg, spotlight-recsys.svg,
    spotlight-ribbon.svg                                    2-column flagship engineering cards + competition ribbon
    stack-languages.svg, stack-aiml.svg, stack-cloud.svg    3-column animated Tech Stack Bento cards
    projects/<slug>.svg                                     3x2 widescreen Featured Project cards

Every generated SVG is strictly validated for well-formed XML before saving.
"""
import math
import os
import random
import sys
import xml.etree.ElementTree as ET
from xml.sax.saxutils import escape

OUT = sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "assets")
os.makedirs(os.path.join(OUT, "projects"), exist_ok=True)
random.seed(10205)

# Cyber-Sapphire & Electric Azure Blue palette
BG0, BG1, BG2 = "#030914", "#081a36", "#0d1117"
B0, B1, B2, B3, B4, B5 = "#0c357a", "#1d4ed8", "#2563eb", "#38bdf8", "#93c5fd", "#dbeafe"
CYAN, AQUA, GOLD = "#22d3ee", "#2dd4bf", "#fbbf24"
FONT = "-apple-system,BlinkMacSystemFont,'Segoe UI',Helvetica,Arial,sans-serif"
MONO = "'SFMono-Regular',Consolas,'Liberation Mono',Menlo,monospace"

BORDER_DEF = f"""<linearGradient id="border" x1="0" y1="0" x2="1" y2="0" gradientUnits="objectBoundingBox">
    <stop offset="0" stop-color="{B1}"/><stop offset=".32" stop-color="{B4}"/>
    <stop offset=".52" stop-color="{CYAN}" stop-opacity=".88"/><stop offset=".76" stop-color="{B2}"/><stop offset="1" stop-color="{B1}"/>
    <animateTransform attributeName="gradientTransform" type="rotate" values="0 .5 .5;360 .5 .5" dur="8s" repeatCount="indefinite"/>
  </linearGradient>"""

TOP_ACCENT_DEF = f"""<linearGradient id="topBar" x1="0" y1="0" x2="1" y2="0">
    <stop offset="0" stop-color="{B1}" stop-opacity="0"/>
    <stop offset=".25" stop-color="{B2}"/>
    <stop offset=".5" stop-color="{CYAN}"/>
    <stop offset=".75" stop-color="{B3}"/>
    <stop offset="1" stop-color="{B1}" stop-opacity="0"/>
  </linearGradient>"""

SHINE_DEF = """<linearGradient id="shine" x1="0" x2="1">
    <stop offset="0" stop-color="#e0f2fe" stop-opacity="0"/>
    <stop offset=".5" stop-color="#bae6fd" stop-opacity=".075"/>
    <stop offset="1" stop-color="#e0f2fe" stop-opacity="0"/>
  </linearGradient>"""

IN_CSS = (
    ".in { animation: in .5s ease-out }\n"
    "  @keyframes in { from { opacity:.86; transform:translateY(4px) } to { opacity:1; transform:translateY(0) } }"
)


def write(name, svg):
    ET.fromstring(svg.encode("utf-8"))
    path = os.path.join(OUT, name)
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(svg)


def twinkles(n, x0, x1, y0, y1, colors=(B4, "#ffffff", B3, CYAN)):
    out = []
    for _ in range(n):
        cx = random.randint(x0, x1)
        cy = random.randint(y0, y1)
        r = random.choice([0.9, 1.2, 1.5, 1.9])
        dur = random.uniform(2.1, 4.6)
        begin = -random.uniform(0, dur)
        col = random.choice(colors)
        out.append(
            f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{col}">'
            f'<animate attributeName="opacity" values="0.14;0.95;0.14" dur="{dur:.1f}s" begin="{begin:.1f}s" repeatCount="indefinite"/>'
            "</circle>"
        )
    return "".join(out)


def shooting_star(x0, y0, dx, dy, dur, begin, stroke_w=1.8):
    x1, y1 = x0 + dx, y0 + dy
    return (
        f'<g opacity="0">'
        f'<line x1="0" y1="0" x2="-66" y2="-22" stroke="url(#meteor)" stroke-width="{stroke_w}" stroke-linecap="round"/>'
        f'<circle cx="0" cy="0" r="2.2" fill="#ffffff" filter="url(#softglow)"/>'
        f'<animateTransform attributeName="transform" type="translate" '
        f'values="{x0} {y0};{x1} {y1};{x1} {y1}" keyTimes="0;0.22;1" dur="{dur}s" begin="{begin}s" repeatCount="indefinite"/>'
        f'<animate attributeName="opacity" values="0;1;0.9;0;0" keyTimes="0;0.04;0.18;0.24;1" '
        f'dur="{dur}s" begin="{begin}s" repeatCount="indefinite"/>'
        "</g>"
    )


def hud_corners(w, h, pad=14, size=14, color=B3):
    x0, y0, x1, y1 = pad, pad, w - pad, h - pad
    pts = [
        f"M{x0} {y0 + size} L{x0} {y0} L{x0 + size} {y0}",
        f"M{x1 - size} {y0} L{x1} {y0} L{x1} {y0 + size}",
        f"M{x0} {y1 - size} L{x0} {y1} L{x0 + size} {y1}",
        f"M{x1 - size} {y1} L{x1} {y1} L{x1} {y1 - size}",
    ]
    return "".join(
        f'<path d="{d}" fill="none" stroke="{color}" stroke-width="1.5" stroke-opacity=".48" stroke-linecap="round"/>'
        for d in pts
    )


def hex_points(cx, cy, r):
    pts = []
    for k in range(6):
        ang = math.radians(60 * k - 30)
        pts.append(f"{cx + r * math.cos(ang):.1f},{cy + r * math.sin(ang):.1f}")
    return " ".join(pts)


# ---------------------------------------------------------------- 1. Cyber-Ocean Sapphire Landscape Header (1200x310)
def header():
    W, H = 1200, 310
    stars = twinkles(46, 24, W - 24, 16, 200)

    # Rising bioluminescent ocean-data particles
    particles = []
    for _ in range(26):
        x = random.randint(28, W - 28)
        drift = x + random.randint(-30, 30)
        r = random.choice([1.0, 1.4, 1.8, 2.2])
        dur = random.uniform(6.5, 12.0)
        begin = -random.uniform(0, dur)
        col = random.choice([B4, B3, CYAN])
        t = f'dur="{dur:.1f}s" begin="{begin:.1f}s" repeatCount="indefinite"'
        particles.append(
            f'<circle cx="{x}" cy="{H + 8}" r="{r}" fill="{col}">'
            f'<animate attributeName="cy" values="{H + 8};78" {t}/>'
            f'<animate attributeName="cx" values="{x};{drift};{x}" {t}/>'
            f'<animate attributeName="opacity" values="0;.85;.7;0" keyTimes="0;.2;.8;1" {t}/>'
            "</circle>"
        )

    # Sapphire & cyan northern-lights aurora ribbons
    aurora1 = [
        "M-40 118 Q 260 32 560 92 T 1240 62 L1240 152 Q 920 118 600 154 T -40 172 Z",
        "M-40 92 Q 280 124 590 58 T 1240 102 L1240 172 Q 900 152 580 118 T -40 158 Z",
        "M-40 132 Q 250 52 540 112 T 1240 74 L1240 162 Q 910 132 570 162 T -40 182 Z",
    ]
    aurora2 = [
        "M-40 72 Q 340 128 680 54 T 1240 94 L1240 138 Q 860 104 540 144 T -40 124 Z",
        "M-40 104 Q 320 44 650 108 T 1240 58 L1240 124 Q 880 144 560 94 T -40 144 Z",
        "M-40 84 Q 360 114 690 68 T 1240 114 L1240 154 Q 870 114 550 128 T -40 134 Z",
    ]

    # Perspective cyber-grid horizon floor (y=228..310)
    horizon_y = 228
    grid_lines = [f'<line x1="0" y1="{horizon_y}" x2="{W}" y2="{horizon_y}" stroke="{B3}" stroke-opacity=".35" stroke-width="1.2"/>']
    for hy in (240, 255, 273, 294):
        op = 0.10 + (hy - 228) / 420.0
        grid_lines.append(f'<line x1="0" y1="{hy}" x2="{W}" y2="{hy}" stroke="{B3}" stroke-opacity="{op:.2f}" stroke-width="1"/>')
    for k in range(-9, 10):
        top_x = 600 + k * 42
        bot_x = 600 + k * 145
        grid_lines.append(
            f'<line x1="{top_x}" y1="{horizon_y}" x2="{bot_x}" y2="{H}" stroke="{B3}" stroke-opacity=".14" stroke-width="1"/>'
        )
    cyber_grid = "<g>" + "".join(grid_lines) + "</g>"

    # Bioluminescent sapphire ocean waves at the foreground
    wave1 = [
        "M0 310 L0 270 Q 300 252 600 272 T 1200 262 L1200 310 Z",
        "M0 310 L0 262 Q 300 278 600 260 T 1200 274 L1200 310 Z",
        "M0 310 L0 274 Q 300 258 600 268 T 1200 258 L1200 310 Z",
    ]
    wave2 = [
        "M0 310 L0 282 Q 300 295 600 280 T 1200 286 L1200 310 Z",
        "M0 310 L0 288 Q 300 274 600 288 T 1200 278 L1200 310 Z",
        "M0 310 L0 278 Q 300 290 600 276 T 1200 290 L1200 310 Z",
    ]

    def morph_path(vals, fill, dur, begin, opacity):
        loop = ";".join(vals + vals[:1])
        return (
            f'<path d="{vals[0]}" fill="{fill}" opacity="{opacity}">'
            f'<animate attributeName="d" values="{loop}" dur="{dur}" begin="{begin}" repeatCount="indefinite"/>'
            "</path>"
        )

    # Left sky: Hexagonal AI Neural Mesh Constellation
    mesh_pts = [(74, 88), (124, 56), (182, 74), (196, 126), (144, 154), (88, 136), (136, 104)]
    mesh_edges = [(0, 1), (1, 2), (2, 3), (3, 4), (4, 5), (5, 0), (0, 6), (1, 6), (2, 6), (3, 6), (4, 6), (5, 6)]
    orbit_loop = "M74 88 L124 56 L182 74 L196 126 L144 154 L88 136 Z"
    left_mesh_svg = (
        "<g>"
        + "".join(
            f'<line x1="{mesh_pts[a][0]}" y1="{mesh_pts[a][1]}" x2="{mesh_pts[b][0]}" y2="{mesh_pts[b][1]}" '
            f'stroke="{B3}" stroke-width="1" stroke-opacity=".26"/>'
            for a, b in mesh_edges
        )
        + "".join(
            f'<circle cx="{cx}" cy="{cy}" r="{3.4 if i == 6 else 2.5}" fill="{CYAN if i == 6 else B4}" opacity=".82">'
            f'<animate attributeName="r" values="2.2;3.8;2.2" dur="3.2s" begin="{i * 0.4:.1f}s" repeatCount="indefinite"/>'
            "</circle>"
            for i, (cx, cy) in enumerate(mesh_pts)
        )
        + f'<circle r="3.2" fill="{CYAN}" filter="url(#softglow)">'
        f'<animateMotion dur="7.5s" repeatCount="indefinite" path="{orbit_loop}"/>'
        "</circle></g>"
    )

    # Right sky: Futuristic Dual-Ring Sapphire Orbital Core / Radar Planetoid
    core_x, core_y = 1060, 102
    orbital_core_svg = f"""
    <g transform="translate({core_x},{core_y})">
      <circle cx="0" cy="0" r="72" fill="url(#coreGlow)"/>
      <circle cx="0" cy="0" r="44" fill="none" stroke="{B3}" stroke-width="1" stroke-opacity=".34" stroke-dasharray="6 5">
        <animateTransform attributeName="transform" type="rotate" values="0;360" dur="24s" repeatCount="indefinite"/>
      </circle>
      <ellipse cx="0" cy="0" rx="58" ry="19" fill="none" stroke="{B4}" stroke-width="1.3" stroke-opacity=".5" transform="rotate(-16)"/>
      <ellipse cx="0" cy="0" rx="42" ry="14" fill="none" stroke="{CYAN}" stroke-width="1.1" stroke-opacity=".45" stroke-dasharray="4 4" transform="rotate(24)">
        <animateTransform attributeName="transform" type="rotate" values="24;384" dur="20s" repeatCount="indefinite"/>
      </ellipse>
      <circle cx="0" cy="0" r="24" fill="url(#coreBody)"/>
      <polygon points="{hex_points(0, 0, 14)}" fill="none" stroke="#ffffff" stroke-opacity=".45" stroke-width="1">
        <animateTransform attributeName="transform" type="rotate" values="360;0" dur="18s" repeatCount="indefinite"/>
      </polygon>
      <g transform="rotate(-16)">
        <circle r="3.5" fill="{CYAN}" filter="url(#softglow)">
          <animateMotion dur="7.5s" repeatCount="indefinite" path="M-58 0 A 58 19 0 1 0 58 0 A 58 19 0 1 0 -58 0"/>
        </circle>
        <circle r="2.5" fill="{B5}">
          <animateMotion dur="7.5s" begin="-3.75s" repeatCount="indefinite" path="M-58 0 A 58 19 0 1 0 58 0 A 58 19 0 1 0 -58 0"/>
        </circle>
      </g>
    </g>"""

    # Distant geometric tech-ridge horizon silhouette
    ridges = f"""
    <path d="M0 228 L0 198 L105 166 L210 196 L330 156 L455 198 L585 168 L715 198 L840 154 L965 194 L1095 164 L1200 188 L1200 228 Z"
          fill="url(#ridgeFar)" opacity=".75"/>
    <path d="M0 228 L0 210 L145 184 L285 212 L435 182 L600 212 L765 180 L925 210 L1070 184 L1200 204 L1200 228 Z"
          fill="url(#ridgeNear)" opacity=".9"/>"""

    meteors = (
        shooting_star(320, 26, 230, 74, 7.6, 0.9, 1.8)
        + shooting_star(820, 20, 210, 68, 9.4, 3.8, 1.5)
        + shooting_star(540, 36, 190, 60, 11.2, 6.6, 1.3)
    )

    # 3 segmented glassmorphic domain pills at bottom of hero
    domain_pills = [
        (206, 248, "👁️ COMPUTER VISION"),
        (468, 264, "🧠 MULTIMODAL & ML HPO"),
        (746, 248, "☁️ CLOUD & FULL-STACK"),
    ]
    pills_svg = "".join(
        f'<rect x="{px}" y="190" width="{pw}" height="30" rx="15" fill="#06152d" fill-opacity=".86" stroke="{B3}" stroke-opacity=".52" stroke-width="1.1"/>'
        f'<text x="{px + pw / 2:.0f}" y="209" text-anchor="middle" class="dom">{escape(lbl)}</text>'
        for px, pw, lbl in domain_pills
    )

    write("header.svg", f"""<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">
<defs>
  <linearGradient id="sky" x1="0" y1="0" x2="0" y2="1">
    <stop offset="0" stop-color="#020712"/>
    <stop offset=".48" stop-color="#071937"/>
    <stop offset=".78" stop-color="#0d2e68"/>
    <stop offset="1" stop-color="#061226"/>
  </linearGradient>
  {BORDER_DEF}
  {SHINE_DEF}
  <linearGradient id="auroraG1" x1="0" x2="1">
    <stop offset="0" stop-color="{B1}" stop-opacity="0"/>
    <stop offset=".28" stop-color="{B2}" stop-opacity=".55"/>
    <stop offset=".58" stop-color="{CYAN}" stop-opacity=".45"/>
    <stop offset=".85" stop-color="{B3}" stop-opacity=".48"/>
    <stop offset="1" stop-color="{B1}" stop-opacity="0"/>
  </linearGradient>
  <linearGradient id="auroraG2" x1="0" x2="1">
    <stop offset="0" stop-color="{CYAN}" stop-opacity="0"/>
    <stop offset=".35" stop-color="{B1}" stop-opacity=".5"/>
    <stop offset=".7" stop-color="{B3}" stop-opacity=".34"/>
    <stop offset="1" stop-color="{B4}" stop-opacity="0"/>
  </linearGradient>
  <linearGradient id="ridgeFar" x1="0" y1="0" x2="0" y2="1">
    <stop offset="0" stop-color="#0f316e"/><stop offset="1" stop-color="#071735"/>
  </linearGradient>
  <linearGradient id="ridgeNear" x1="0" y1="0" x2="0" y2="1">
    <stop offset="0" stop-color="#0a224e"/><stop offset="1" stop-color="#051127"/>
  </linearGradient>
  <linearGradient id="floorBg" x1="0" y1="0" x2="0" y2="1">
    <stop offset="0" stop-color="#0a2558" stop-opacity=".72"/>
    <stop offset="1" stop-color="#040b18" stop-opacity=".96"/>
  </linearGradient>
  <linearGradient id="wave" x1="0" x2="1">
    <stop offset="0" stop-color="{B1}"/><stop offset=".5" stop-color="{CYAN}" stop-opacity=".78"/><stop offset="1" stop-color="{B3}"/>
  </linearGradient>
  <linearGradient id="meteor" x1="0" y1="0" x2="1" y2="0">
    <stop offset="0" stop-color="#ffffff" stop-opacity="1"/>
    <stop offset="1" stop-color="{B3}" stop-opacity="0"/>
  </linearGradient>
  <radialGradient id="coreGlow">
    <stop offset="0" stop-color="{B3}" stop-opacity=".45"/>
    <stop offset=".55" stop-color="{B1}" stop-opacity=".18"/>
    <stop offset="1" stop-color="{B1}" stop-opacity="0"/>
  </radialGradient>
  <radialGradient id="coreBody" cx="35%" cy="35%" r="70%">
    <stop offset="0" stop-color="#ffffff"/><stop offset=".55" stop-color="{B4}"/><stop offset="1" stop-color="{B1}"/>
  </radialGradient>
  <radialGradient id="horizonGlow" cx="50%" cy="100%" r="65%">
    <stop offset="0" stop-color="{B2}" stop-opacity=".5"/><stop offset="1" stop-color="{B1}" stop-opacity="0"/>
  </radialGradient>
  <linearGradient id="shimmer" x1="0" x2="1" gradientUnits="objectBoundingBox">
    <stop offset="0" stop-color="#ffffff"/><stop offset=".38" stop-color="#ffffff"/>
    <stop offset=".5" stop-color="{B4}"/>
    <stop offset=".62" stop-color="#ffffff"/><stop offset="1" stop-color="#ffffff"/>
    <animateTransform attributeName="gradientTransform" type="translate" values="-1 0;1 0" dur="4.2s" repeatCount="indefinite"/>
  </linearGradient>
  <filter id="glow" x="-25%" y="-65%" width="150%" height="230%">
    <feGaussianBlur stdDeviation="7"/>
  </filter>
  <filter id="softglow" x="-100%" y="-100%" width="300%" height="300%">
    <feGaussianBlur stdDeviation="2.5" result="b"/>
    <feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge>
  </filter>
  <clipPath id="clip"><rect x="2" y="2" width="{W - 4}" height="{H - 4}" rx="18"/></clipPath>
</defs>
<style>
  .pill {{ font:700 11px {MONO}; fill:{B5}; letter-spacing:1.5px }}
  .name {{ font:800 50px {FONT}; fill:url(#shimmer) }}
  .halo {{ font:800 50px {FONT}; fill:{B2}; opacity:.72 }}
  .sub  {{ font:500 17.5px {FONT}; fill:#e2e8f0 }}
  .dom  {{ font:700 11.5px {MONO}; fill:{B4}; letter-spacing:1.3px }}
  {IN_CSS}
</style>
<rect x="2" y="2" width="{W - 4}" height="{H - 4}" rx="18" fill="url(#sky)"/>
<g clip-path="url(#clip)">
  <rect x="0" y="78" width="{W}" height="156" fill="url(#horizonGlow)"/>
  {stars}
  {morph_path(aurora1, "url(#auroraG1)", "15s", "0s", ".64")}
  {morph_path(aurora2, "url(#auroraG2)", "12s", "-4s", ".52")}
  {left_mesh_svg}
  {orbital_core_svg}
  {meteors}
  {ridges}
  <rect x="0" y="{horizon_y}" width="{W}" height="{H - horizon_y}" fill="url(#floorBg)"/>
  {cyber_grid}
  {''.join(particles)}
  {morph_path(wave1, "url(#wave)", "13s", "0s", ".32")}
  {morph_path(wave2, "url(#wave)", "10s", "-4s", ".24")}
  {hud_corners(W, H, pad=16, size=16, color=B3)}
  <rect x="-320" y="0" width="240" height="{H}" fill="url(#shine)" transform="skewX(-20)">
    <animate attributeName="x" values="-320;1600" dur="7.2s" repeatCount="indefinite"/>
  </rect>
</g>
<rect x="2" y="2" width="{W - 4}" height="{H - 4}" rx="18" fill="none" stroke="url(#border)" stroke-width="2.5"/>

<!-- Live status badge -->
<g class="in">
  <rect x="384" y="26" width="432" height="26" rx="13" fill="#06142b" fill-opacity=".88" stroke="{B3}" stroke-opacity=".62" stroke-width="1"/>
  <circle cx="404" cy="39" r="4" fill="{AQUA}">
    <animate attributeName="opacity" values="1;.35;1" dur="1.8s" repeatCount="indefinite"/>
  </circle>
  <circle cx="404" cy="39" r="4" fill="none" stroke="{AQUA}" stroke-width="1.5">
    <animate attributeName="r" values="4;10" dur="1.8s" repeatCount="indefinite"/>
    <animate attributeName="opacity" values=".8;0" dur="1.8s" repeatCount="indefinite"/>
  </circle>
  <text x="418" y="43" class="pill">👋 HELLO WORLD · @NTP010205 · AI &amp; SOFTWARE</text>
</g>

<!-- Centered Hero Display Name (safe across all OS fonts & Vietnamese diacritics) -->
<g class="in">
  <text x="{W // 2}" y="124" text-anchor="middle" class="halo" filter="url(#glow)">Nguyễn Thành Phát</text>
  <text x="{W // 2}" y="124" text-anchor="middle" class="name">Nguyễn Thành Phát</text>
</g>
<g class="in">
  <text x="{W // 2}" y="164" text-anchor="middle" class="sub">AI, Machine Learning &amp; Software Engineering Student @ Van Lang University · HCMC</text>
</g>
<g class="in">
  {pills_svg}
</g>
</svg>
""")


# ---------------------------------------------------------------- 2. Dual-Rail Sapphire Circuit Horizon Divider (1200x22)
def divider():
    W, H = 1200, 22
    cx, cy = W // 2, H // 2
    write("divider.svg", f"""<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">
<defs>
  <linearGradient id="rail" x1="0" x2="1" y1="0" y2="0">
    <stop offset="0" stop-color="{B1}" stop-opacity="0"/>
    <stop offset=".2" stop-color="{B2}" stop-opacity=".35"/>
    <stop offset=".5" stop-color="{B3}" stop-opacity=".6"/>
    <stop offset=".8" stop-color="{B2}" stop-opacity=".35"/>
    <stop offset="1" stop-color="{B1}" stop-opacity="0"/>
  </linearGradient>
  <linearGradient id="pulse1" x1="0" x2="1" y1="0" y2="0" gradientUnits="objectBoundingBox">
    <stop offset="0" stop-color="{B1}" stop-opacity="0"/>
    <stop offset=".42" stop-color="{B2}"/>
    <stop offset=".5" stop-color="{CYAN}"/>
    <stop offset=".58" stop-color="{B4}"/>
    <stop offset="1" stop-color="{B1}" stop-opacity="0"/>
    <animateTransform attributeName="gradientTransform" type="translate" values="-1 0;1 0" dur="3.6s" repeatCount="indefinite"/>
  </linearGradient>
  <linearGradient id="pulse2" x1="0" x2="1" y1="0" y2="0" gradientUnits="objectBoundingBox">
    <stop offset="0" stop-color="{B1}" stop-opacity="0"/>
    <stop offset=".45" stop-color="{B3}"/>
    <stop offset=".55" stop-color="{B5}"/>
    <stop offset="1" stop-color="{B1}" stop-opacity="0"/>
    <animateTransform attributeName="gradientTransform" type="translate" values="1 0;-1 0" dur="4.6s" repeatCount="indefinite"/>
  </linearGradient>
</defs>
<rect x="0" y="10" width="{W}" height="2" rx="1" fill="url(#rail)"/>
<rect x="0" y="9.5" width="{W}" height="3" rx="1.5" fill="url(#pulse1)"/>
<rect x="0" y="10" width="{W}" height="2" rx="1" fill="url(#pulse2)" opacity=".85"/>
<circle cx="{cx - 26}" cy="{cy}" r="2.4" fill="{B3}" opacity=".75"/>
<circle cx="{cx + 26}" cy="{cy}" r="2.4" fill="{B3}" opacity=".75"/>
<g transform="translate({cx}, {cy})">
  <polygon points="{hex_points(0, 0, 7.5)}" fill="#071936" stroke="{CYAN}" stroke-width="1.5">
    <animateTransform attributeName="transform" type="scale" values=".9;1.15;.9" dur="2.4s" repeatCount="indefinite"/>
  </polygon>
  <circle cx="0" cy="0" r="2.6" fill="{B5}">
    <animate attributeName="opacity" values=".5;1;.5" dur="2.4s" repeatCount="indefinite"/>
  </circle>
</g>
</svg>
""")


# ---------------------------------------------------------------- 3. About Me Left: Sapphire Pro IDE Window (690x350)
KW, CLS, STR, SLF, TXT, OKC = "#38bdf8", "#93c5fd", "#7dd3fc", "#22d3ee", "#cbd5e1", "#2dd4bf"
PROP = "#e2e8f0"
TERMINAL_LINES = [
    [("class ", KW), ("NguyenThanhPhat", CLS), (":", TXT)],
    [("    def ", KW), ("__init__", CLS), ("(", TXT), ("self", SLF), ("):", TXT)],
    [("        self", SLF), (".handle  = ", PROP), ('"NTP010205"', STR)],
    [("        self", SLF), (".school  = ", PROP), ('"Van Lang University · FIT (HCMC)"', STR)],
    [("        self", SLF), (".focus   = [", PROP), ('"Computer Vision"', STR), (", ", TXT), ('"Multimodal AI"', STR), (", ", TXT), ('"HPO"', STR), ("]", TXT)],
    [("        self", SLF), (".stack   = [", PROP), ('"Python"', STR), (", ", TXT), ('"TypeScript"', STR), (", ", TXT), ('"Next.js"', STR), (", ", TXT), ('"Azure"', STR), ("]", TXT)],
    [("        self", SLF), (".motto   = ", PROP), ('"Study · Training · Try Hard"', STR)],
    [],
    [("    def ", KW), ("mission", CLS), ("(", TXT), ("self", SLF), ("):", TXT)],
    [("        return ", KW), ('"Build reproducible AI & scalable cloud apps 🚀"', STR)],
    [],
    [(">>> ", B3), ("NguyenThanhPhat", CLS), ("().", TXT), ("mission", CLS), ("()", TXT)],
    [("Build reproducible AI & scalable cloud apps 🚀", OKC)],
    [(">>> ", B3)],
]
OUTPUT_LINE = 12


def terminal():
    W, H, LH, TOP = 690, 350, 20, 68
    T, HOLD_END, FADE_END = 15.0, 14.0, 14.6
    CHAR_W = 8.0
    CODE_X = 56

    clips, texts, line_nums = [], [], []
    t = 0.08
    for i, segs in enumerate(TERMINAL_LINES):
        y = TOP + i * LH
        line_nums.append(f'<text x="38" y="{y}" text-anchor="end" class="ln">{i + 1:02d}</text>')
        n = sum(len(s) for s, _ in segs)
        if n == 0:
            continue
        assert n <= 72, f"Terminal line {i} too long ({n} chars)"
        if i == OUTPUT_LINE:
            t += 0.25
            dur = 0.05
        else:
            dur = 0.12 + n * 0.011
        a, b = t / T, (t + dur) / T
        t += dur + 0.10
        width = n * CHAR_W + 24
        if i == len(TERMINAL_LINES) - 1:
            width += 28
        clips.append(
            f'<clipPath id="l{i}"><rect x="{CODE_X - 4}" y="{y - 15}" width="0" height="{LH}">'
            f'<animate attributeName="width" values="0;0;{width:.0f};{width:.0f}" keyTimes="0;{a:.4f};{b:.4f};1" dur="{T}s" repeatCount="indefinite"/>'
            "</rect></clipPath>"
        )
        spans = "".join(f'<tspan fill="{color}">{escape(s)}</tspan>' for s, color in segs)
        if i == len(TERMINAL_LINES) - 1:
            spans += (
                f'<tspan fill="{CYAN}">▋<animate attributeName="fill-opacity" values="1;0" dur="0.9s" '
                'calcMode="discrete" repeatCount="indefinite"/></tspan>'
            )
        texts.append(f'<text x="{CODE_X}" y="{y}" class="code" clip-path="url(#l{i})">{spans}</text>')
    assert t < HOLD_END, f"typing ({t:.2f}s) exceeds hold window ({HOLD_END}s)"

    write("terminal.svg", f"""<svg xmlns="http://www.w3.org/2000/svg" xml:space="preserve" width="{W}" height="{H}" viewBox="0 0 {W} {H}">
<defs>
  <linearGradient id="ideBg" x1="0" y1="0" x2="1" y2="1">
    <stop offset="0" stop-color="#071326"/><stop offset="1" stop-color="#0b111d"/>
  </linearGradient>
  {BORDER_DEF}
  {SHINE_DEF}
  <clipPath id="win"><rect x="2" y="2" width="{W - 4}" height="{H - 4}" rx="14"/></clipPath>
  {''.join(clips)}
</defs>
<style>
  .code  {{ font:500 12.6px {MONO}; white-space:pre }}
  .ln    {{ font:500 11px {MONO}; fill:#335384 }}
  .tab   {{ font:600 11.5px {MONO}; fill:{B5} }}
  .path  {{ font:500 11px {MONO}; fill:#64748b }}
  .live  {{ font:700 10px {MONO}; fill:{AQUA}; letter-spacing:1px }}
</style>
<rect x="2" y="2" width="{W - 4}" height="{H - 4}" rx="14" fill="url(#ideBg)"/>
<g clip-path="url(#win)">
  <!-- Modern IDE Header & Active Sapphire Tab -->
  <rect x="0" y="0" width="{W}" height="40" fill="#050d1c"/>
  <rect x="82" y="6" width="164" height="34" rx="8" fill="#071326"/>
  <rect x="82" y="6" width="164" height="2.5" rx="1.2" fill="{B3}"/>
  <rect x="0" y="40" width="{W}" height="1" fill="#17315c"/>
  <!-- Gutter background -->
  <rect x="0" y="41" width="48" height="{H - 41}" fill="#050e1f" opacity=".65"/>
  <line x1="48" y1="41" x2="48" y2="{H}" stroke="#142b52" stroke-width="1"/>
  <rect x="-220" y="41" width="160" height="{H - 41}" fill="url(#shine)" transform="skewX(-18)">
    <animate attributeName="x" values="-220;960" dur="8s" repeatCount="indefinite"/>
  </rect>
</g>
<circle cx="22" cy="20" r="5" fill="#1e3a8a" stroke="{B3}" stroke-width="1"/>
<circle cx="38" cy="20" r="5" fill="#1d4ed8" stroke="{B4}" stroke-width="1"/>
<circle cx="54" cy="20" r="5" fill="#0284c7" stroke="{CYAN}" stroke-width="1"/>
<text x="164" y="26" text-anchor="middle" class="tab">🐍 ntp_profile.py</text>
<text x="264" y="26" class="path">~/vlu-fit/NTP010205 — Python 3.11</text>
<circle cx="{W - 62}" cy="20" r="3.5" fill="{AQUA}">
  <animate attributeName="opacity" values="1;.3;1" dur="1.6s" repeatCount="indefinite"/>
</circle>
<text x="{W - 52}" y="23.5" class="live">READY</text>
{''.join(line_nums)}
<g>
  <animate attributeName="opacity" values="1;1;0;0" keyTimes="0;{HOLD_END / T:.4f};{FADE_END / T:.4f};1" dur="{T}s" repeatCount="indefinite"/>
  {''.join(texts)}
</g>
<rect x="2" y="2" width="{W - 4}" height="{H - 4}" rx="14" fill="none" stroke="url(#border)" stroke-width="2"/>
</svg>
""")


# ---------------------------------------------------------------- 4. About Me Right: Sapphire AI Architecture & Telemetry HUD (490x350)
def ai_radar():
    W, H = 490, 350
    cx, cy = 245, 134

    # 3-stage pipeline: Input Modalities (left) -> Central Hexagonal Sapphire AI Core -> Deployed Systems (right)
    left_nodes = [
        (76, 78, "VISION", "Image/Video"),
        (76, 134, "VN TEXT", "Reviews/NLP"),
        (76, 190, "TABULAR", "HPO/Web3"),
    ]
    right_nodes = [
        (414, 78, "YOLOv8", "Tracking"),
        (414, 134, "CLIP + E5", "RecSys"),
        (414, 190, "CLOUD", "Azure/Solana"),
    ]

    streams = []
    for idx, (lx, ly, _, _) in enumerate(left_nodes):
        d_in = f"M{lx + 38} {ly} C 155 {ly}, 175 {cy}, {cx - 36} {cy}"
        col = CYAN if idx == 1 else B3
        begin = round(idx * 0.55, 2)
        streams.append(
            f'<path d="{d_in}" fill="none" stroke="{B2}" stroke-opacity=".38" stroke-width="1.5"/>'
            f'<circle r="3.4" fill="{col}" filter="url(#glow)">'
            f'<animateMotion dur="2.6s" begin="{begin}s" repeatCount="indefinite" path="{d_in}"/>'
            f'<animate attributeName="opacity" values="0;1;1;0" keyTimes="0;.12;.86;1" dur="2.6s" begin="{begin}s" repeatCount="indefinite"/>'
            "</circle>"
        )
    for idx, (rx, ry, _, _) in enumerate(right_nodes):
        d_out = f"M{cx + 36} {cy} C 315 {cy}, 335 {ry}, {rx - 38} {ry}"
        col = B4 if idx != 1 else AQUA
        begin = round(0.35 + idx * 0.55, 2)
        streams.append(
            f'<path d="{d_out}" fill="none" stroke="{B2}" stroke-opacity=".38" stroke-width="1.5"/>'
            f'<circle r="3.4" fill="{col}" filter="url(#glow)">'
            f'<animateMotion dur="2.6s" begin="{begin}s" repeatCount="indefinite" path="{d_out}"/>'
            f'<animate attributeName="opacity" values="0;1;1;0" keyTimes="0;.12;.86;1" dur="2.6s" begin="{begin}s" repeatCount="indefinite"/>'
            "</circle>"
        )

    def io_boxes(items, align_color):
        out = []
        for idx, (nx, ny, t1, t2) in enumerate(items):
            out.append(
                f'<g>'
                f'<rect x="{nx - 42}" y="{ny - 20}" width="84" height="40" rx="9" fill="#071833" stroke="{align_color}" stroke-opacity=".65" stroke-width="1.2"/>'
                f'<text x="{nx}" y="{ny - 3}" text-anchor="middle" class="nt">{escape(t1)}</text>'
                f'<text x="{nx}" y="{ny + 12}" text-anchor="middle" class="ns">{escape(t2)}</text>'
                "</g>"
            )
        return "".join(out)

    # Central Sapphire Hexagonal AI Core
    core_svg = f"""
    <g transform="translate({cx},{cy})">
      <circle cx="0" cy="0" r="54" fill="url(#coreHalo)"/>
      <circle cx="0" cy="0" r="46" fill="none" stroke="{B3}" stroke-opacity=".35" stroke-width="1.2" stroke-dasharray="5 4">
        <animateTransform attributeName="transform" type="rotate" values="0;360" dur="18s" repeatCount="indefinite"/>
      </circle>
      <circle cx="0" cy="0" r="38" fill="none" stroke="{CYAN}" stroke-opacity=".4" stroke-width="1" stroke-dasharray="10 6">
        <animateTransform attributeName="transform" type="rotate" values="360;0" dur="14s" repeatCount="indefinite"/>
      </circle>
      <polygon points="{hex_points(0, 0, 32)}" fill="url(#hexFill)" stroke="{B4}" stroke-width="1.8">
        <animate attributeName="stroke-opacity" values=".6;1;.6" dur="2.4s" repeatCount="indefinite"/>
      </polygon>
      <text x="0" y="-2" text-anchor="middle" class="ct">AI CORE</text>
      <text x="0" y="13" text-anchor="middle" class="cs">FUSION · HPO</text>
    </g>"""

    # Bottom 2x2 Highlight Bento Chips
    chips = [
        (22, 256, 218, "🎓 VLU · Faculty of IT (K30)", B1),
        (250, 256, 218, "👁️ YOLOv8 & ByteTrack CV", "#0c2d6b"),
        (22, 296, 218, "🧠 Multimodal CLIP + E5", "#0c2d6b"),
        (250, 296, 218, "☁️ Azure · Docker · Web3", B1),
    ]
    chips_svg = "".join(
        f'<rect x="{x}" y="{y}" width="{w}" height="30" rx="9" fill="{bg}" fill-opacity=".46" stroke="{B3}" stroke-opacity=".5" stroke-width="1"/>'
        f'<text x="{x + w / 2:.0f}" y="{y + 19}" text-anchor="middle" class="chip">{escape(txt)}</text>'
        for x, y, w, txt, bg in chips
    )

    write("ai-radar.svg", f"""<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">
<defs>
  <linearGradient id="bg" x1="0" y1="0" x2="1" y2="1">
    <stop offset="0" stop-color="#071836"/><stop offset="1" stop-color="#0b111d"/>
  </linearGradient>
  {BORDER_DEF}
  {SHINE_DEF}
  <radialGradient id="coreHalo">
    <stop offset="0" stop-color="{B2}" stop-opacity=".42"/><stop offset="1" stop-color="{B1}" stop-opacity="0"/>
  </radialGradient>
  <linearGradient id="hexFill" x1="0" y1="0" x2="1" y2="1">
    <stop offset="0" stop-color="#0f398a"/><stop offset="1" stop-color="#071a3e"/>
  </linearGradient>
  <filter id="glow" x="-200%" y="-200%" width="500%" height="500%">
    <feGaussianBlur stdDeviation="2.5" result="b"/>
    <feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge>
  </filter>
  <clipPath id="clip"><rect x="2" y="2" width="{W - 4}" height="{H - 4}" rx="14"/></clipPath>
</defs>
<style>
  .hdr  {{ font:700 11px {MONO}; fill:{B4}; letter-spacing:1.5px }}
  .nt   {{ font:700 10.5px {MONO}; fill:{B5}; letter-spacing:.8px }}
  .ns   {{ font:500 9.5px {FONT}; fill:#94a3b8 }}
  .ct   {{ font:800 11px {MONO}; fill:#ffffff; letter-spacing:1px }}
  .cs   {{ font:600 8.8px {MONO}; fill:{CYAN}; letter-spacing:.6px }}
  .tele {{ font:600 10px {MONO}; fill:{B3}; letter-spacing:1.1px }}
  .chip {{ font:600 11.4px {FONT}; fill:#e2e8f0 }}
</style>
<rect x="2" y="2" width="{W - 4}" height="{H - 4}" rx="14" fill="url(#bg)"/>
<g clip-path="url(#clip)">
  {twinkles(14, 16, W - 16, 16, 232)}
  <rect x="-240" y="0" width="160" height="{H}" fill="url(#shine)" transform="skewX(-18)">
    <animate attributeName="x" values="-240;760" dur="6.6s" repeatCount="indefinite"/>
  </rect>
</g>
<text x="24" y="27" class="hdr">◈ AI ARCHITECTURE · PIPELINE FLOW</text>
<circle cx="{W - 26}" cy="23" r="3.8" fill="{CYAN}">
  <animate attributeName="opacity" values=".35;1;.35" dur="2s" repeatCount="indefinite"/>
</circle>
{''.join(streams)}
{io_boxes(left_nodes, B3)}
{io_boxes(right_nodes, CYAN)}
{core_svg}
<text x="{W // 2}" y="232" text-anchor="middle" class="tele">INPUTS ➔ DEEP REPRESENTATION &amp; HPO ➔ PRODUCTION</text>
<line x1="22" y1="244" x2="{W - 22}" y2="244" stroke="{B2}" stroke-opacity=".28" stroke-width="1"/>
{chips_svg}
<rect x="2" y="2" width="{W - 4}" height="{H - 4}" rx="14" fill="none" stroke="url(#border)" stroke-width="2"/>
</svg>
""")


# ---------------------------------------------------------------- 5. Flagship Spotlights (2x 590x252 cards + 1200x128 ribbon)
def spotlight_card(filename, tag_text, title_lines, summary_line, detail_svg, badges, motif_svg, delay_offset=0.0):
    W, H = 590, 252
    pills, x = [], 26
    for label, bg, fg in badges:
        w = len(label) * 7.0 + 20
        pills.append(
            f'<rect x="{x:.0f}" y="206" width="{w:.0f}" height="24" rx="12" fill="{bg}" stroke="{B3}" stroke-opacity=".32" stroke-width="1"/>'
            f'<text x="{x + w / 2:.0f}" y="222" text-anchor="middle" class="pill" fill="{fg}">{escape(label)}</text>'
        )
        x += w + 8

    titles_svg = "".join(
        f'<text x="26" y="{84 + idx * 24}" class="t">{escape(line)}</text>' for idx, line in enumerate(title_lines)
    )
    tag_w = len(tag_text) * 7.1 + 34

    write(filename, f"""<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">
<defs>
  <linearGradient id="bg" x1="0" y1="0" x2="1" y2="1">
    <stop offset="0" stop-color="#081a38"/><stop offset="1" stop-color="#0b111d"/>
  </linearGradient>
  {BORDER_DEF}
  {TOP_ACCENT_DEF}
  {SHINE_DEF}
  <clipPath id="clip"><rect x="2" y="2" width="{W - 4}" height="{H - 4}" rx="16"/></clipPath>
</defs>
<style>
  .tag  {{ font:700 10.5px {MONO}; fill:#ffffff; letter-spacing:1.2px }}
  .t    {{ font:700 17.5px {FONT}; fill:#ffffff }}
  .sub  {{ font:500 13px {FONT}; fill:#cbd5e1 }}
  .s    {{ font:400 12px {FONT}; fill:#94a3b8 }}
  .hi   {{ font:700 12px {FONT}; fill:{B4} }}
  .pill {{ font:700 10.5px {MONO} }}
  .go   {{ font:700 18px {FONT}; fill:{B3}; animation:bob 2s ease-in-out infinite }}
  @keyframes bob {{ 0%,100% {{transform:translate(0,0)}} 50% {{transform:translate(3px,-3px)}} }}
  {IN_CSS}
</style>
<rect x="2" y="2" width="{W - 4}" height="{H - 4}" rx="16" fill="url(#bg)"/>
<g clip-path="url(#clip)">
  <rect x="40" y="2" width="{W - 80}" height="3" fill="url(#topBar)"/>
  {twinkles(12, 340, W - 16, 16, H - 16)}
  {motif_svg}
  <rect x="-260" y="0" width="180" height="{H}" fill="url(#shine)" transform="skewX(-20)">
    <animate attributeName="x" values="-260;900" dur="5.4s" begin="{delay_offset:.1f}s" repeatCount="indefinite"/>
  </rect>
</g>
<g class="in">
  <rect x="26" y="22" width="{tag_w:.0f}" height="24" rx="12" fill="{B1}"/>
  <text x="40" y="38" class="tag">{escape(tag_text)}</text>
  <text x="{W - 24}" y="38" text-anchor="end" class="go">↗</text>
</g>
<g class="in" style="animation-delay:.16s">
  {titles_svg}
</g>
<g class="in" style="animation-delay:.3s">
  <text x="26" y="138" class="sub">{escape(summary_line)}</text>
</g>
<g class="in" style="animation-delay:.44s">
  {detail_svg}
</g>
<g class="in" style="animation-delay:.58s">
  {''.join(pills)}
</g>
<rect x="2" y="2" width="{W - 4}" height="{H - 4}" rx="16" fill="none" stroke="url(#border)" stroke-width="2.2"/>
</svg>
""")


def spotlights():
    # Motif 1: Animated Vision Bounding-Box Scanner Reticle
    cv_motif = f"""
    <g transform="translate(526, 98)" opacity=".48">
      <path d="M-26 -14 L-26 -26 L-14 -26 M14 -26 L26 -26 L26 -14 M26 14 L26 26 L14 26 M-14 26 L-26 26 L-26 14"
            fill="none" stroke="{CYAN}" stroke-width="2.2" stroke-linecap="round"/>
      <rect x="-20" y="-20" width="40" height="40" rx="4" fill="none" stroke="{B3}" stroke-width="1" stroke-dasharray="4 3"/>
      <line x1="-24" y1="-18" x2="24" y2="-18" stroke="{AQUA}" stroke-width="1.8">
        <animate attributeName="y1" values="-18;18;-18" dur="2.8s" repeatCount="indefinite"/>
        <animate attributeName="y2" values="-18;18;-18" dur="2.8s" repeatCount="indefinite"/>
      </line>
      <circle cx="0" cy="0" r="4.5" fill="{B4}">
        <animate attributeName="r" values="3.5;6;3.5" dur="2s" repeatCount="indefinite"/>
      </circle>
    </g>"""

    spotlight_card(
        "spotlight-cv.svg",
        "👁️ COMPUTER VISION · MULTI-STAGE PIPELINE",
        [
            "Motorcycle & Helmet Violation",
            "Detection & Multi-Object Tracking",
        ],
        "YOLOv8m detector + MobileNetV3 head verifier + 3-pool ByteTrack",
        (
            '<text x="26" y="164" class="s">5-class detection on image &amp; video · '
            '<tspan class="hi">Streamlit Web UI</tspan> + person recovery</text>'
            '<text x="26" y="182" class="s">Evidence-aware <tspan class="hi">UNKNOWN / REVIEW</tspan> tagging · VLU Machine Learning Project</text>'
        ),
        [
            ("YOLOv8m", B1, "#ffffff"),
            ("MobileNetV3", "#0f3577", B5),
            ("ByteTrack", "#0c2d6b", CYAN),
            ("Streamlit", "#163868", B4),
        ],
        cv_motif,
        delay_offset=0.0,
    )

    # Motif 2: Dual-Modality Vector Fusion Rings (Text + Image -> Similarity Core)
    recsys_motif = f"""
    <g transform="translate(526, 98)" opacity=".48">
      <circle cx="-10" cy="0" r="20" fill="none" stroke="{B3}" stroke-width="1.6" stroke-dasharray="6 4">
        <animateTransform attributeName="transform" type="rotate" values="0 -10 0;360 -10 0" dur="12s" repeatCount="indefinite"/>
      </circle>
      <circle cx="10" cy="0" r="20" fill="none" stroke="{CYAN}" stroke-width="1.6" stroke-dasharray="6 4">
        <animateTransform attributeName="transform" type="rotate" values="360 10 0;0 10 0" dur="12s" repeatCount="indefinite"/>
      </circle>
      <circle cx="0" cy="0" r="14" fill="none" stroke="{B4}" stroke-width="1.4">
        <animate attributeName="r" values="10;32" dur="3.2s" repeatCount="indefinite"/>
        <animate attributeName="opacity" values=".8;0" dur="3.2s" repeatCount="indefinite"/>
      </circle>
      <circle cx="0" cy="0" r="5.5" fill="{CYAN}"/>
    </g>"""

    spotlight_card(
        "spotlight-recsys.svg",
        "🧠 MULTIMODAL AI · RECOMMENDER SYSTEM",
        [
            "Hợp Gu V2 — Multimodal Vietnamese",
            "E-Commerce Product Discovery",
        ],
        "Hybrid text + image retrieval across 860 Tiki products & 14,219 reviews",
        (
            '<text x="26" y="164" class="s"><tspan class="hi">Multilingual-E5</tspan> (384d) + '
            '<tspan class="hi">CLIP ViT-B/32</tspan> (512d) with 0.8 alpha fusion</text>'
            '<text x="26" y="182" class="s">Editorial web UI + Python API adapter · Optional <tspan class="hi">Qwen / Ollama</tspan> runtime</text>'
        ),
        [
            ("CLIP + E5", B1, "#ffffff"),
            ("Multimodal", "#0f3577", B5),
            ("Qwen / Ollama", "#0c2d6b", CYAN),
            ("Python 3.11", "#163868", B4),
        ],
        recsys_motif,
        delay_offset=1.8,
    )

    # Wide Competition, Hackathon & Optimization Ribbon (1200x128)
    W, H = 1200, 128
    write("spotlight-ribbon.svg", f"""<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">
<defs>
  <linearGradient id="bg" x1="0" y1="0" x2="1" y2="1">
    <stop offset="0" stop-color="#081a38"/><stop offset="1" stop-color="#0b111d"/>
  </linearGradient>
  {BORDER_DEF}
  {TOP_ACCENT_DEF}
  {SHINE_DEF}
  <clipPath id="clip"><rect x="2" y="2" width="{W - 4}" height="{H - 4}" rx="16"/></clipPath>
</defs>
<style>
  .tag  {{ font:700 10.5px {MONO}; fill:#ffffff; letter-spacing:1.4px }}
  .t    {{ font:700 19px {FONT}; fill:#ffffff }}
  .s    {{ font:400 13.5px {FONT}; fill:#cbd5e1 }}
  .m    {{ font:600 12px {MONO}; fill:{B3} }}
  .me   {{ font:700 12px {MONO}; fill:{B5} }}
  {IN_CSS}
</style>
<rect x="2" y="2" width="{W - 4}" height="{H - 4}" rx="16" fill="url(#bg)"/>
<g clip-path="url(#clip)">
  <rect x="80" y="2" width="{W - 160}" height="3" fill="url(#topBar)"/>
  {twinkles(18, 860, W - 18, 14, H - 14)}
  <rect x="-280" y="0" width="220" height="{H}" fill="url(#shine)" transform="skewX(-20)">
    <animate attributeName="x" values="-280;1550" dur="5.6s" repeatCount="indefinite"/>
  </rect>
</g>
<!-- Animated Sapphire Hexagon Medallion -->
<g transform="translate(64, 64)">
  <circle cx="0" cy="0" r="30" fill="none" stroke="{CYAN}" stroke-width="1.8">
    <animate attributeName="r" values="28;43" dur="2.8s" repeatCount="indefinite"/>
    <animate attributeName="opacity" values=".75;0" dur="2.8s" repeatCount="indefinite"/>
  </circle>
  <polygon points="{hex_points(0, 0, 30)}" fill="{B1}" fill-opacity=".42" stroke="{B3}" stroke-width="1.8"/>
  <text x="0" y="10" text-anchor="middle" font-size="26">⚡</text>
</g>
<g class="in" style="animation-delay:.12s">
  <text x="118" y="46" class="t">Competitive AI, Web3 Hackathons &amp; Reproducible Optimization</text>
  <text x="118" y="73" class="s">IOAI-Style Vietnam AI Olympiad Benchmark (OlpAI_VLU) · UniHackFest Solana App (SolStreak) · 400-Trial Pareto HPO</text>
  <text x="118" y="99" class="m">◈ <tspan class="me">Nguyễn Thành Phát</tspan> (@NTP010205) · Van Lang University · Motto: <tspan class="me">"Study · Training · Try Hard"</tspan></text>
</g>
<g class="in" style="animation-delay:.3s">
  <rect x="966" y="48" width="206" height="32" rx="16" fill="{B1}" stroke="{B3}" stroke-opacity=".55" stroke-width="1"/>
  <text x="1069" y="68" text-anchor="middle" class="tag">🏅 OLP AI · HACKATHON</text>
</g>
<rect x="2" y="2" width="{W - 4}" height="{H - 4}" rx="16" fill="none" stroke="url(#border)" stroke-width="2.2"/>
</svg>
""")


# ---------------------------------------------------------------- 6. Tech Stack 3-Column Sapphire Bento Cards (390x180 each)
def tech_stack_cards():
    W, H = 390, 180
    cards_spec = [
        (
            "stack-languages.svg",
            "💻 CORE LANGUAGES",
            CYAN,
            [
                ("Python", "#1d4ed8"), ("TypeScript", "#0284c7"), ("JavaScript", "#0369a1"),
                ("HTML5 / CSS3", "#1e40af"), ("SQL / PLpgSQL", "#0f3d91"), ("PowerShell", "#164e63"),
            ],
            "bars",
            0.0,
            "PRIMARY · PYTHON 3.11 & TYPESCRIPT",
        ),
        (
            "stack-aiml.svg",
            "🧠 AI, VISION & DATA",
            B3,
            [
                ("YOLOv8 / OpenCV", "#1d4ed8"), ("CLIP & E5", "#0284c7"), ("Scikit-learn", "#1e40af"),
                ("Optuna HPO", "#0369a1"), ("Streamlit", "#0f3d91"), ("Jupyter", "#164e63"),
            ],
            "wave",
            0.9,
            "FOCUS · CV · MULTIMODAL · PARETO HPO",
        ),
        (
            "stack-cloud.svg",
            "☁️ FULL-STACK & CLOUD",
            AQUA,
            [
                ("Next.js / React", "#1d4ed8"), ("Node.js", "#0284c7"), ("Microsoft Azure", "#0369a1"),
                ("Docker (ACR/ACI)", "#1e40af"), ("PostgreSQL", "#0f3d91"), ("Solana & Git", "#164e63"),
            ],
            "orbit",
            1.8,
            "DEPLOY · MICROSERVICES · WEB3",
        ),
    ]

    for fname, title, accent, items, anim_kind, delay, foot_txt in cards_spec:
        pills_svg = []
        x, y = 22, 68
        for idx, (label, bg) in enumerate(items):
            pw = len(label) * 7.3 + 28
            if x + pw > W - 20:
                x = 22
                y += 32
            pills_svg.append(
                f'<rect x="{x:.0f}" y="{y}" width="{pw:.0f}" height="24" rx="12" fill="{bg}" fill-opacity=".42" stroke="{B3}" stroke-opacity=".45" stroke-width="1.1"/>'
                f'<circle cx="{x + 11:.0f}" cy="{y + 12}" r="3" fill="{accent}">'
                f'<animate attributeName="opacity" values=".35;1;.35" dur="2.4s" begin="{idx * 0.28:.2f}s" repeatCount="indefinite"/>'
                "</circle>"
                f'<text x="{x + 20:.0f}" y="{y + 16}" class="chip">{escape(label)}</text>'
            )
            x += pw + 8

        if anim_kind == "bars":
            mini_anim = "".join(
                f'<rect x="{W - 58 + b * 9}" y="22" width="5" height="16" rx="2.5" fill="{accent}" opacity=".88">'
                f'<animate attributeName="height" values="6;18;9;16;6" dur="{1.4 + b * 0.25:.2f}s" repeatCount="indefinite"/>'
                f'<animate attributeName="y" values="32;20;29;22;32" dur="{1.4 + b * 0.25:.2f}s" repeatCount="indefinite"/>'
                "</rect>"
                for b in range(4)
            )
        elif anim_kind == "wave":
            mini_anim = (
                f'<path d="M{W - 76} 30 L{W - 64} 30 L{W - 58} 19 L{W - 50} 41 L{W - 42} 25 L{W - 36} 30 L{W - 22} 30" '
                f'fill="none" stroke="{accent}" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" '
                'stroke-dasharray="90" stroke-dashoffset="90">'
                '<animate attributeName="stroke-dashoffset" values="90;0;0;-90" keyTimes="0;.45;.7;1" dur="2.6s" repeatCount="indefinite"/>'
                "</path>"
            )
        else:
            mini_anim = (
                f'<g transform="translate({W - 36}, 30)">'
                f'<circle cx="0" cy="0" r="11" fill="none" stroke="{accent}" stroke-width="1.6" stroke-dasharray="5 4">'
                '<animateTransform attributeName="transform" type="rotate" values="0;360" dur="8s" repeatCount="indefinite"/>'
                "</circle>"
                f'<circle cx="0" cy="0" r="4" fill="{accent}">'
                '<animate attributeName="r" values="3;5;3" dur="2s" repeatCount="indefinite"/>'
                "</circle></g>"
            )

        write(fname, f"""<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">
<defs>
  <linearGradient id="bg" x1="0" y1="0" x2="1" y2="1">
    <stop offset="0" stop-color="#071836"/><stop offset="1" stop-color="#0b111d"/>
  </linearGradient>
  {BORDER_DEF}
  {TOP_ACCENT_DEF}
  {SHINE_DEF}
  <clipPath id="clip"><rect x="2" y="2" width="{W - 4}" height="{H - 4}" rx="14"/></clipPath>
</defs>
<style>
  .hdr  {{ font:700 12px {MONO}; fill:{B4}; letter-spacing:1.4px }}
  .chip {{ font:600 11.4px {FONT}; fill:#e2e8f0 }}
  .foot {{ font:600 10px {MONO}; fill:#7da2ce; letter-spacing:1.2px }}
  {IN_CSS}
</style>
<rect x="2" y="2" width="{W - 4}" height="{H - 4}" rx="14" fill="url(#bg)"/>
<g clip-path="url(#clip)">
  <rect x="30" y="2" width="{W - 60}" height="2.5" fill="url(#topBar)"/>
  {twinkles(8, 220, W - 14, 14, H - 14)}
  <rect x="-220" y="0" width="140" height="{H}" fill="url(#shine)" transform="skewX(-20)">
    <animate attributeName="x" values="-220;620" dur="5.6s" begin="{delay:.1f}s" repeatCount="indefinite"/>
  </rect>
</g>
<text x="22" y="34" class="hdr">{escape(title)}</text>
{mini_anim}
<line x1="22" y1="49" x2="{W - 22}" y2="49" stroke="{B2}" stroke-opacity=".26" stroke-width="1"/>
<g class="in" style="animation-delay:.15s">
  {''.join(pills_svg)}
</g>
<line x1="22" y1="144" x2="{W - 22}" y2="144" stroke="{B2}" stroke-opacity=".2" stroke-width="1"/>
<text x="22" y="162" class="foot">{escape(foot_txt)}</text>
<rect x="2" y="2" width="{W - 4}" height="{H - 4}" rx="14" fill="none" stroke="url(#border)" stroke-width="2"/>
</svg>
""")


# ---------------------------------------------------------------- 7. Featured Projects: 3x2 Sapphire Bento Grid (390x186 each)
PY_TAG = ("Python", "#1d4ed8", "#ffffff")
PROJECTS = [
    (
        "hopgu",
        "Hopgu",
        "Hợp Gu V2",
        "🛍️",
        ["Multimodal e-commerce product discovery", "with Multilingual-E5, CLIP & Ollama"],
        [PY_TAG, ("CLIP + E5", "#0284c7", "#ffffff"), ("Streamlit", "#0f3577", B5)],
    ),
    (
        "helmet-detection",
        "motorcycle-helmet-violation-detection",
        "Helmet Violation AI",
        "🪖",
        ["Multi-stage motorcycle & helmet tracking", "using YOLOv8m, MobileNetV3 & ByteTrack"],
        [PY_TAG, ("YOLOv8m", "#0284c7", "#ffffff"), ("ByteTrack", "#0f3577", B5)],
    ),
    (
        "solstreak",
        "UniHackFest_SolStreak",
        "SolStreak (Web3)",
        "⚡",
        ["Full-stack Solana USDC saving streak app", "with Next.js, Privy wallets & PostgreSQL"],
        [("TypeScript", "#0284c7", "#ffffff"), ("Next.js", "#1e3a8a", "#ffffff"), ("Solana", "#0f3577", CYAN)],
    ),
    (
        "nmtuh-vlu",
        "NMTUH_VLU",
        "RF Pareto Optimizer",
        "📈",
        ["Reproducible 400-trial multi-objective", "Random Forest HPO (AP vs. model size)"],
        [PY_TAG, ("Optuna TPE", "#0284c7", "#ffffff"), ("Scikit-learn", "#0f3577", B5)],
    ),
    (
        "olpai-vlu",
        "OlpAI_VLU",
        "OlpAI Contest Suite",
        "🏅",
        ["IOAI-style Vietnam Student AI Olympiad", "training problems across CV, NLP & ML"],
        [PY_TAG, ("Jupyter", "#0284c7", "#ffffff"), ("CV · NLP · ML", "#0f3577", B5)],
    ),
    (
        "eco-fertilizer",
        "eco-fertilizer-project",
        "Eco-Fertilizer Cloud",
        "🌱",
        ["Cloud-native microservices on Microsoft", "Azure (ACR, ACI & Static Web Apps)"],
        [("Azure", "#0284c7", "#ffffff"), ("Docker", "#1d4ed8", "#ffffff"), ("Node.js", "#0f3577", B5)],
    ),
]


def project_card(idx, slug, repo, title, icon, desc, stack):
    W, H = 390, 186
    pills, x = [], 24
    for label, bg, fg in stack:
        w = len(label) * 7.0 + 20
        pills.append(
            f'<rect x="{x:.0f}" y="146" width="{w:.0f}" height="22" rx="11" fill="{bg}" stroke="{B3}" stroke-opacity=".3" stroke-width="1"/>'
            f'<text x="{x + w / 2:.0f}" y="161" text-anchor="middle" class="pill" fill="{fg}">{escape(label)}</text>'
        )
        x += w + 8

    desc_svg = "".join(
        f'<text x="24" y="{108 + k * 19}" class="d">{escape(line)}</text>' for k, line in enumerate(desc)
    )
    short_repo = repo if len(repo) <= 28 else repo[:27] + "…"

    write(f"projects/{slug}.svg", f"""<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">
<defs>
  <linearGradient id="bg" x1="0" y1="0" x2="1" y2="1">
    <stop offset="0" stop-color="#071836"/><stop offset="1" stop-color="#0b111d"/>
  </linearGradient>
  {BORDER_DEF}
  {TOP_ACCENT_DEF}
  {SHINE_DEF}
  <clipPath id="clip"><rect x="2" y="2" width="{W - 4}" height="{H - 4}" rx="14"/></clipPath>
</defs>
<style>
  .t    {{ font:700 16.8px {FONT}; fill:#ffffff }}
  .r    {{ font:600 10.8px {MONO}; fill:{B3} }}
  .d    {{ font:400 13px {FONT}; fill:#cbd5e1 }}
  .pill {{ font:700 10.4px {MONO} }}
  .go   {{ font:700 17px {FONT}; fill:{B3}; animation:bob 2s ease-in-out infinite }}
  @keyframes bob {{ 0%,100% {{transform:translate(0,0)}} 50% {{transform:translate(3px,-3px)}} }}
  {IN_CSS}
</style>
<rect x="2" y="2" width="{W - 4}" height="{H - 4}" rx="14" fill="url(#bg)"/>
<g clip-path="url(#clip)">
  <rect x="36" y="2" width="{W - 72}" height="2.5" fill="url(#topBar)"/>
  {twinkles(8, 220, W - 14, 14, 125)}
  <rect x="-240" y="0" width="150" height="{H}" fill="url(#shine)" transform="skewX(-20)">
    <animate attributeName="x" values="-240;650" dur="5.2s" begin="{idx * 0.75:.2f}s" repeatCount="indefinite"/>
  </rect>
</g>
<g class="in">
  <!-- Rounded Squircle Icon Badge -->
  <rect x="24" y="28" width="46" height="46" rx="13" fill="none" stroke="{CYAN}" stroke-width="1.5">
    <animate attributeName="opacity" values=".75;0;.75" dur="2.8s" begin="{idx * 0.4:.1f}s" repeatCount="indefinite"/>
  </rect>
  <rect x="24" y="28" width="46" height="46" rx="13" fill="{B1}" fill-opacity=".34" stroke="{B3}" stroke-opacity=".75" stroke-width="1.4"/>
  <text x="47" y="59" text-anchor="middle" font-size="22">{icon}</text>
  <text x="82" y="48" class="t">{escape(title)}</text>
  <text x="82" y="67" class="r">NTP010205/{escape(short_repo)}</text>
  <text x="{W - 22}" y="38" text-anchor="end" class="go">↗</text>
</g>
<g class="in" style="animation-delay:.22s">{desc_svg}</g>
<g class="in" style="animation-delay:.4s">{''.join(pills)}</g>
<circle cx="{W - 24}" cy="157" r="3.5" fill="{AQUA}">
  <animate attributeName="opacity" values=".3;1;.3" dur="2.2s" begin="{idx * 0.3:.1f}s" repeatCount="indefinite"/>
</circle>
<rect x="2" y="2" width="{W - 4}" height="{H - 4}" rx="14" fill="none" stroke="url(#border)" stroke-width="2"/>
</svg>
""")


# ---------------------------------------------------------------- 8. Cyber-Ocean Sapphire Horizon Footer (1200x180)
def footer():
    W, H = 1200, 180
    wave1 = [
        "M0 0 L0 44 Q 300 76 600 46 T 1200 54 L1200 0 Z",
        "M0 0 L0 60 Q 300 38 600 62 T 1200 42 L1200 0 Z",
        "M0 0 L0 48 Q 300 66 600 38 T 1200 64 L1200 0 Z",
    ]
    wave2 = [
        "M0 0 L0 28 Q 300 54 600 32 T 1200 36 L1200 0 Z",
        "M0 0 L0 38 Q 300 20 600 40 T 1200 28 L1200 0 Z",
        "M0 0 L0 24 Q 300 44 600 22 T 1200 44 L1200 0 Z",
    ]

    def wave(vals, dur, begin, opacity):
        loop = ";".join(vals + vals[:1])
        return (
            f'<path d="{vals[0]}" fill="url(#wave)" opacity="{opacity}">'
            f'<animate attributeName="d" values="{loop}" dur="{dur}" begin="{begin}" repeatCount="indefinite"/>'
            "</path>"
        )

    write("footer.svg", f"""<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">
<defs>
  <linearGradient id="bg" x1="0" y1="0" x2="0" y2="1">
    <stop offset="0" stop-color="#0b111d"/><stop offset="1" stop-color="#05132b"/>
  </linearGradient>
  {BORDER_DEF}
  <linearGradient id="wave" x1="0" x2="1">
    <stop offset="0" stop-color="{B3}"/><stop offset=".5" stop-color="{CYAN}" stop-opacity=".75"/><stop offset="1" stop-color="{B1}"/>
  </linearGradient>
  <linearGradient id="meteor" x1="0" y1="0" x2="1" y2="0">
    <stop offset="0" stop-color="#ffffff" stop-opacity="1"/><stop offset="1" stop-color="{B3}" stop-opacity="0"/>
  </linearGradient>
  <linearGradient id="shimmer" x1="0" x2="1" gradientUnits="objectBoundingBox">
    <stop offset="0" stop-color="{B4}"/><stop offset=".4" stop-color="{B4}"/>
    <stop offset=".5" stop-color="#ffffff"/>
    <stop offset=".6" stop-color="{B4}"/><stop offset="1" stop-color="{B4}"/>
    <animateTransform attributeName="gradientTransform" type="translate" values="-1 0;1 0" dur="4s" repeatCount="indefinite"/>
  </linearGradient>
  <filter id="softglow" x="-100%" y="-100%" width="300%" height="300%">
    <feGaussianBlur stdDeviation="2.5" result="b"/>
    <feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge>
  </filter>
  <clipPath id="clip"><rect x="2" y="2" width="{W - 4}" height="{H - 4}" rx="18"/></clipPath>
</defs>
<style>
  .big  {{ font:800 31px {FONT}; fill:url(#shimmer) }}
  .mono {{ font:600 12px {MONO}; fill:{B3}; letter-spacing:2.2px }}
</style>
<rect x="2" y="2" width="{W - 4}" height="{H - 4}" rx="18" fill="url(#bg)"/>
<g clip-path="url(#clip)">
  {wave(wave1, "14s", "0s", .34)}
  {wave(wave2, "11s", "-5s", .28)}
  {twinkles(12, 40, 340, 62, 162)}{twinkles(12, 860, 1160, 62, 162)}
  {shooting_star(190, 72, 180, 52, 8.5, 1.5, 1.4)}
  <path d="M0 180 L0 156 L140 134 L290 158 L470 138 L660 160 L860 136 L1030 156 L1200 140 L1200 180 Z"
        fill="#030915" opacity=".72"/>
  {hud_corners(W, H, pad=14, size=14, color=B3)}
</g>
<text x="{W // 2}" y="108" text-anchor="middle" class="big">Thanks for stopping by! 🚀</text>
<text x="{W // 2}" y="145" text-anchor="middle" class="mono">NGUYỄN THÀNH PHÁT (@NTP010205)  ✦  STUDY · TRAINING · TRY HARD  ✦  HCMC</text>
<rect x="2" y="2" width="{W - 4}" height="{H - 4}" rx="18" fill="none" stroke="url(#border)" stroke-width="2"/>
</svg>
""")


header()
divider()
terminal()
ai_radar()
spotlights()
tech_stack_cards()
for i, p in enumerate(PROJECTS):
    project_card(i, *p)
footer()

print("Generated & XML-validated Blue SVGs:")
print("  assets:", sorted(f for f in os.listdir(OUT) if f.endswith(".svg")))
print("  projects:", sorted(os.listdir(os.path.join(OUT, "projects"))))
