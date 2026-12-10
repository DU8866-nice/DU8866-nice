"""Draw assets/banner.svg (gradient banner with a moving wavy edge) and assets/typing.svg (typing tagline)."""
import math
from pathlib import Path

ASSETS = Path(__file__).resolve().parent.parent / "assets"
FONT = "ui-sans-serif, -apple-system, 'Segoe UI', 'PingFang SC', 'Hiragino Sans GB', 'Microsoft YaHei', 'Noto Sans CJK SC', sans-serif"
MONO = "ui-monospace, SFMono-Regular, Menlo, Consolas, 'PingFang SC', 'Microsoft YaHei', monospace"

# ---------- banner ----------
W, H, EDGE = 1200, 260, 205   # the wavy bottom edge sits around y = EDGE


def wave(phase, amp, period, extra):
    """Closed path: top of the banner, then a wavy edge made of sin x + sin 3x / 3."""
    pts = []
    for x in range(0, W + period + 1, 6):
        t = 2 * math.pi * x / period + phase
        pts.append(f"{x},{EDGE + amp * (math.sin(t) + math.sin(3 * t) / 3) + extra:.1f}")
    return f"M0,0 L{W + period},0 L" + " L".join(reversed(pts)) + " Z"


def banner():
    period = 400
    layers = [  # (opacity, amplitude, phase, vertical offset, seconds per period)
        (0.35, 16, 1.4, 14, 9),
        (0.55, 12, 3.0, 6, 13),
        (1.00, 10, 0.0, 0, 18),
    ]
    paths = "\n".join(
        f'<path d="{wave(ph, a, period, dy)}" fill="url(#g)" opacity="{o}" class="l{i}"/>'
        for i, (o, a, ph, dy, _) in enumerate(layers)
    )
    anims = "\n".join(f".l{i}{{animation:slide {s}s linear infinite}}" for i, (*_, s) in enumerate(layers))
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-labelledby="t">
<title id="t">James Du · Interactive explainers, awesome lists and open-source fixes</title>
<defs>
<linearGradient id="g" x1="0" y1="0" x2="1" y2="0.35">
<stop offset="0" stop-color="#f6a35b"/><stop offset="0.45" stop-color="#e2649a"/><stop offset="1" stop-color="#7c6cf2"/>
</linearGradient>
<filter id="s" x="-10%" y="-30%" width="120%" height="160%"><feDropShadow dx="0" dy="2" stdDeviation="3" flood-color="#5b2a6e" flood-opacity="0.35"/></filter>
</defs>
<style>
{anims}
@keyframes slide{{to{{transform:translateX(-{period}px)}}}}
@media (prefers-reduced-motion:reduce){{path{{animation:none}}}}
.name{{font:800 76px {FONT};fill:#fff}}
.sub{{font:600 25px {FONT};fill:#fff;opacity:.95}}
</style>
{paths}
<g filter="url(#s)">
<text x="{W // 2}" y="104" text-anchor="middle" class="name">James Du</text>
<text x="{W // 2}" y="152" text-anchor="middle" class="sub">Interactive Explainers · Awesome Lists · Open-source Fixes</text>
</g>
</svg>
'''


# ---------- typing tagline ----------
LINES = [
    "把难懂的东西，做成能动手玩的小实验",
    "Hands-on explainers you can drag, play and break",
    "给 AFFiNE、docling、Pillow 等项目修 bug",
]
TYPE, HOLD, ERASE, GAP = 0.09, 2.2, 0.035, 0.4   # seconds per char / pause / per char / pause


def typing():
    spans, t = [], 0.0
    windows = []
    for line in LINES:
        n = len(line)
        start = t
        shown = [start + i * TYPE for i in range(n)]
        full = start + n * TYPE
        hidden = [full + HOLD + (n - 1 - i) * ERASE for i in range(n)]
        end = full + HOLD + n * ERASE
        windows.append((line, shown, hidden, start, end))
        t = end + GAP
    total = t

    def disp(on, off):
        kt = f"0;{on / total:.5f};{off / total:.5f}"
        return f'<animate attributeName="display" values="none;inline;none" keyTimes="{kt}" dur="{total:.2f}s" repeatCount="indefinite" calcMode="discrete"/>'

    for line, shown, hidden, start, end in windows:
        chars = "".join(
            f'<tspan display="none">{c.replace("&", "&amp;").replace("<", "&lt;")}{disp(s, h)}</tspan>'
            for c, s, h in zip(line, shown, hidden)
        )
        cursor = f'<tspan class="cur" display="none">▍{disp(start, end)}</tspan>'
        spans.append(f'<text x="450" y="34" text-anchor="middle" class="t">{chars}{cursor}</text>')
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="900" height="52" viewBox="0 0 900 52" role="img" aria-labelledby="t">
<title id="t">{" / ".join(LINES)}</title>
<style>
.t{{font:600 26px {MONO};fill:#a371f7}}
.cur{{fill:#e2649a;animation:blink 1s steps(1) infinite}}
@keyframes blink{{50%{{opacity:0}}}}
</style>
{chr(10).join(spans)}
</svg>
'''


(ASSETS / "banner.svg").write_text(banner(), encoding="utf-8")
(ASSETS / "typing.svg").write_text(typing(), encoding="utf-8")
print("wrote assets/banner.svg and assets/typing.svg")
