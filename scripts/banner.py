"""Draw the profile banner (light and dark) as animated SVGs: a square wave built from its odd harmonics."""
import math
from pathlib import Path

W, H = 1000, 300
X0, X1 = 570, 890           # wave panel; labels sit to its right
PERIOD = 160                 # px per wave period
ROWS = [(1, 62), (3, 106), (5, 150), (7, 194)]
SUM_Y = 252

THEMES = {
    "light": dict(bg="#fbfaf7", border="#d8dee4", ink="#1f2328", muted="#59636e", faint="#d8dee4",
                  waves=["#cf222e", "#bc4c00", "#1a7f37", "#0969da"], sum="#8250df"),
    "dark": dict(bg="#11161d", border="#30363d", ink="#e6edf3", muted="#9198a1", faint="#30363d",
                 waves=["#ff7b72", "#ffa657", "#56d364", "#79c0ff"], sum="#d2a8ff"),
}
FONT = "ui-sans-serif, -apple-system, 'Segoe UI', 'PingFang SC', 'Hiragino Sans GB', 'Microsoft YaHei', 'Noto Sans CJK SC', sans-serif"
MONO = "ui-monospace, SFMono-Regular, Menlo, Consolas, monospace"


def path(fn, y0, amp):
    pts = []
    for i in range(0, X1 - X0 + PERIOD + 1, 2):
        pts.append(f"{X0 + i:.0f},{y0 - amp * fn(2 * math.pi * i / PERIOD):.1f}")
    return "M" + " L".join(pts)


def svg(t):
    rows = []
    for idx, (k, y) in enumerate(ROWS):
        d = path(lambda x, k=k: math.sin(k * x) / k, y, 14)
        label = f"sin {k}x/{k}" if k > 1 else "sin x"
        rows.append(f'<text x="{X1 + 14}" y="{y + 5}" class="lab">{label}</text>')
        rows.append(f'<g clip-path="url(#panel)"><path class="w" d="{d}" stroke="{t["waves"][idx]}" stroke-width="2" fill="none"/></g>')
    s = lambda x: sum(math.sin(k * x) / k for k, _ in ROWS)
    rows.append(f'<line x1="{X0}" x2="{X1}" y1="{SUM_Y - 30}" y2="{SUM_Y - 30}" stroke="{t["faint"]}" stroke-dasharray="3 5"/>')
    rows.append(f'<text x="{X1 + 14}" y="{SUM_Y + 5}" class="lab sum">= sum</text>')
    rows.append(f'<g clip-path="url(#panel)"><path class="w" d="{path(s, SUM_Y, 20)}" stroke="{t["sum"]}" stroke-width="3" fill="none" stroke-linejoin="round"/></g>')
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-labelledby="t d">
<title id="t">James Du · DU8866-nice</title>
<desc id="d">Interactive explainers, awesome lists and open-source fixes. Four sine waves add up to a square wave.</desc>
<style>
.name{{font:700 64px {FONT};fill:{t["ink"]}}}
.handle{{font:500 20px {MONO};fill:{t["muted"]}}}
.zh{{font:600 28px {FONT};fill:{t["ink"]}}}
.en{{font:400 20px {FONT};fill:{t["muted"]}}}
.lab{{font:500 15px {MONO};fill:{t["muted"]}}}
.sum{{fill:{t["sum"]}}}
.w{{animation:slide 6s linear infinite}}
@keyframes slide{{to{{transform:translateX(-{PERIOD}px)}}}}
@media (prefers-reduced-motion:reduce){{.w{{animation:none}}}}
</style>
<defs><clipPath id="panel"><rect x="{X0}" y="0" width="{X1 - X0}" height="{H}"/></clipPath></defs>
<rect x="1" y="1" width="{W - 2}" height="{H - 2}" rx="18" fill="{t["bg"]}" stroke="{t["border"]}" stroke-width="2"/>
<text x="48" y="112" class="name">James Du</text>
<text x="51" y="148" class="handle">@DU8866-nice</text>
<text x="48" y="212" class="zh">把难懂的东西，做成能动手玩的小实验</text>
<text x="48" y="250" class="en">Hands-on explainers, awesome lists, OSS fixes</text>
{chr(10).join(rows)}
</svg>
'''


for name, theme in THEMES.items():
    Path(__file__).resolve().parent.parent.joinpath("assets", f"banner-{name}.svg").write_text(svg(theme), encoding="utf-8")
print("wrote assets/banner-light.svg and assets/banner-dark.svg")
