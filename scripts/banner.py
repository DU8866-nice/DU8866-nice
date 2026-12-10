"""Draw the profile banner (light and dark) as animated SVGs: a square wave built from its odd harmonics."""
import math
from pathlib import Path

W, H = 1200, 300
X0, X1 = 640, 1150          # wave panel
PERIOD = 170                 # px per wave period
ROWS = [(1, 74), (3, 112), (5, 150), (7, 188)]
SUM_Y = 248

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
        rows.append(f'<text x="{X0 - 14}" y="{y + 4}" text-anchor="end" class="lab">sin {k}x/{k}</text>' if k > 1 else
                    f'<text x="{X0 - 14}" y="{y + 4}" text-anchor="end" class="lab">sin x</text>')
        rows.append(f'<g clip-path="url(#panel)"><path class="w" d="{d}" stroke="{t["waves"][idx]}" stroke-width="2" fill="none"/></g>')
    s = lambda x: sum(math.sin(k * x) / k for k, _ in ROWS)
    rows.append(f'<line x1="{X0}" x2="{X1}" y1="{SUM_Y - 30}" y2="{SUM_Y - 30}" stroke="{t["faint"]}" stroke-dasharray="3 5"/>')
    rows.append(f'<text x="{X0 - 14}" y="{SUM_Y + 4}" text-anchor="end" class="lab" fill="{t["sum"]}">= sum</text>')
    rows.append(f'<g clip-path="url(#panel)"><path class="w" d="{path(s, SUM_Y, 20)}" stroke="{t["sum"]}" stroke-width="3" fill="none" stroke-linejoin="round"/></g>')
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-labelledby="t d">
<title id="t">James Du · DU8866-nice</title>
<desc id="d">Interactive explainers, awesome lists and open-source fixes. Four sine waves add up to a square wave.</desc>
<style>
.name{{font:700 54px {FONT};fill:{t["ink"]}}}
.handle{{font:500 17px {MONO};fill:{t["muted"]}}}
.zh{{font:600 23px {FONT};fill:{t["ink"]}}}
.en{{font:400 18px {FONT};fill:{t["muted"]}}}
.lab{{font:500 13px {MONO};fill:{t["muted"]}}}
.w{{animation:slide 6s linear infinite}}
@keyframes slide{{to{{transform:translateX(-{PERIOD}px)}}}}
@media (prefers-reduced-motion:reduce){{.w{{animation:none}}}}
</style>
<defs><clipPath id="panel"><rect x="{X0}" y="0" width="{X1 - X0}" height="{H}"/></clipPath></defs>
<rect x="1" y="1" width="{W - 2}" height="{H - 2}" rx="18" fill="{t["bg"]}" stroke="{t["border"]}" stroke-width="2"/>
<text x="56" y="112" class="name">James Du</text>
<text x="58" y="146" class="handle">@DU8866-nice</text>
<text x="56" y="204" class="zh">把难懂的东西，做成能动手玩的小实验</text>
<text x="56" y="238" class="en">Interactive explainers · Awesome lists · Open-source fixes</text>
{chr(10).join(rows)}
</svg>
'''


for name, theme in THEMES.items():
    Path(__file__).resolve().parent.parent.joinpath("assets", f"banner-{name}.svg").write_text(svg(theme), encoding="utf-8")
print("wrote assets/banner-light.svg and assets/banner-dark.svg")
