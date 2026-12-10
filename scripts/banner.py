"""Draw assets/scope.svg: an oscilloscope-style header with live stats and a typed tagline.

update.py calls scope(stats) every week so the readouts stay current.
"""
import math
from pathlib import Path

ASSETS = Path(__file__).resolve().parent.parent / "assets"
FONT = "ui-sans-serif, -apple-system, 'Segoe UI', 'PingFang SC', 'Hiragino Sans GB', 'Microsoft YaHei', 'Noto Sans CJK SC', sans-serif"
MONO = "ui-monospace, SFMono-Regular, Menlo, Consolas, 'PingFang SC', 'Microsoft YaHei', monospace"

W, H = 1200, 340
SX0, SX1, SY0, SY1 = 600, 1150, 34, 236     # scope screen
MID = (SY0 + SY1) / 2
HARM = [1, 3, 5, 7, 9]
LINES = [
    "把难懂的东西，做成能动手玩的小实验",
    "hands-on explainers you can drag, play and break",
    "fixing i18n & a11y bugs in AFFiNE, docling, Pillow…",
]
TYPE, HOLD, ERASE, GAP = 0.08, 2.4, 0.03, 0.5


def trace(fn, amp):
    pts, length, prev = [], 0.0, None
    for x in range(SX0, SX1 + 1, 3):
        y = MID - amp * fn(2 * math.pi * 2 * (x - SX0) / (SX1 - SX0))
        if prev:
            length += math.hypot(x - prev[0], y - prev[1])
        prev = (x, y)
        pts.append(f"{x},{y:.1f}")
    return "M" + " L".join(pts), length


def esc(c):
    return c.replace("&", "&amp;").replace("<", "&lt;")


def typed(x, y):
    windows, t = [], 0.0
    for line in LINES:
        n = len(line)
        shown = [t + i * TYPE for i in range(n)]
        full = t + n * TYPE
        hidden = [full + HOLD + (n - 1 - i) * ERASE for i in range(n)]
        windows.append((line, shown, hidden, t, full + HOLD + n * ERASE))
        t = full + HOLD + n * ERASE + GAP
    total = t

    def disp(on, off):
        return (f'<animate attributeName="display" values="none;inline;none" keyTimes="0;{on / total:.5f};{off / total:.5f}" '
                f'dur="{total:.2f}s" repeatCount="indefinite" calcMode="discrete"/>')

    out = []
    for line, shown, hidden, start, end in windows:
        chars = "".join(f'<tspan display="none">{esc(c)}{disp(s, h)}</tspan>' for c, s, h in zip(line, shown, hidden))
        out.append(f'<text x="{x}" y="{y}" class="type">{chars}<tspan class="cur" display="none">▍{disp(start, end)}</tspan></text>')
    return "\n".join(out)


def scope(stats: dict) -> str:
    grid = []
    for x in range(SX0, SX1 + 1, 55):
        grid.append(f'<line x1="{x}" y1="{SY0}" x2="{x}" y2="{SY1}"/>')
    for y in range(SY0, SY1 + 1, 50):
        grid.append(f'<line x1="{SX0}" y1="{y:.0f}" x2="{SX1}" y2="{y:.0f}"/>')
    harmonics = "\n".join(
        f'<path d="{trace(lambda t, k=k: math.sin(k * t) / k, 46)[0]}" class="h"/>' for k in HARM[:4]
    )
    d, length = trace(lambda t: sum(math.sin(k * t) / k for k in HARM), 62)
    rows = [("PRs MERGED", stats["merged"]), ("PROJECTS", stats["projects"]), ("STARS", stats["stars"])]
    readout = "\n".join(
        f'<text x="58" y="{196 + 30 * i}" class="key">{k}</text><text x="300" y="{196 + 30 * i}" text-anchor="end" class="val">{v}</text>'
        for i, (k, v) in enumerate(rows)
    )
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-labelledby="t d">
<title id="t">James Du · @DU8866-nice</title>
<desc id="d">{stats["merged"]} merged pull requests in {stats["projects"]} projects, {stats["stars"]} stars. {esc(" / ".join(LINES))}</desc>
<defs>
<filter id="glow" x="-5%" y="-30%" width="110%" height="160%"><feGaussianBlur stdDeviation="3" result="b"/><feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter>
<clipPath id="screen"><rect x="{SX0}" y="{SY0}" width="{SX1 - SX0}" height="{SY1 - SY0}" rx="6"/></clipPath>
</defs>
<style>
.name{{font:800 66px {FONT};fill:#f8fafc;letter-spacing:-1px}}
.handle{{font:500 20px {MONO};fill:#5eead4}}
.tag{{font:700 17px {MONO};fill:#fbbf24;letter-spacing:2px}}
.key{{font:500 19px {MONO};fill:#94a3b8;letter-spacing:1px}}
.val{{font:700 21px {MONO};fill:#fbbf24}}
.lab{{font:500 15px {MONO};fill:#5b6b82}}
.grid line{{stroke:#16233a;stroke-width:1}}
.h{{fill:none;stroke:#2c5d73;stroke-width:1.5}}
.sum{{fill:none;stroke:#4ade80;stroke-width:3;stroke-linejoin:round;stroke-dasharray:{length:.0f};stroke-dashoffset:{length:.0f};animation:draw 4.5s ease-in-out infinite}}
@keyframes draw{{0%{{stroke-dashoffset:{length:.0f}}}55%,85%{{stroke-dashoffset:0}}100%{{stroke-dashoffset:-{length:.0f}}}}}
.type{{font:600 23px {MONO};fill:#4ade80}}
.prompt{{font:700 23px {MONO};fill:#5eead4}}
.cur{{fill:#4ade80;animation:blink 1s steps(1) infinite}}
@keyframes blink{{50%{{opacity:0}}}}
@media (prefers-reduced-motion:reduce){{.sum{{animation:none;stroke-dashoffset:0}}}}
</style>
<rect x="1" y="1" width="{W - 2}" height="{H - 2}" rx="20" fill="#0b1220" stroke="#22314a" stroke-width="2"/>
<text x="58" y="66" class="tag">● CH1 · EXPLORABLES</text>
<text x="54" y="134" class="name">James Du</text>
<text x="58" y="164" class="handle">@DU8866-nice</text>
{readout}
<rect x="{SX0}" y="{SY0}" width="{SX1 - SX0}" height="{SY1 - SY0}" rx="6" fill="#0e1830"/>
<g clip-path="url(#screen)"><g class="grid">{"".join(grid)}</g>
{harmonics}
<path d="{d}" class="sum" filter="url(#glow)"/></g>
<text x="{SX0 + 10}" y="{SY1 + 22}" class="lab">sin x + sin 3x/3 + sin 5x/5 + … → square wave</text>
<line x1="40" x2="{W - 40}" y1="270" y2="270" stroke="#1b2940"/>
<text x="58" y="312" class="prompt">&gt;</text>
{typed(86, 312)}
</svg>
'''


if __name__ == "__main__":
    (ASSETS / "scope.svg").write_text(scope({"merged": 13, "projects": 9, "stars": 75}), encoding="utf-8")
    print("wrote assets/scope.svg")
