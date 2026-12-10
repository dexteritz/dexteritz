"""DEXTERITZ design system: tokens, pixel font, shapes, SVG document helper.

모든 에셋(scripts/kit.py, scripts/gen_stats.py)은 여기 정의된 것만 쓴다.
  - 색: INK(바탕) + 액센트 3색(LIME / ORANGE / CYAN)
  - 글자: 직접 정의한 5x7 픽셀 폰트 (라틴 대문자·숫자·기호). 시스템 폰트 안 씀
  - 모양: 둥근 모서리 없음. 모서리는 45도 컷(chamfer)만
"""
from __future__ import annotations

# ── tokens ──────────────────────────────────────────────────────────────
INK = "#0a0e1a"      # 바탕
PANEL = "#0d1224"    # 카드 면
DEEP = "#070a14"     # 바 / 플레이트
LINE = "#232c4e"     # 테두리
DIM = "#151c36"      # 꺼진 LED, 빈 칸
LIME = "#c6ff3d"
ORANGE = "#ff6b35"
CYAN = "#22d3ee"
WHITE = "#f4f6fb"
MUTED = "#8a93ad"

ACCENTS = {"lime": LIME, "orange": ORANGE, "cyan": CYAN, "white": WHITE, "muted": MUTED}

# ── pixel font (5x7, monospace, advance 6) ───────────────────────────────
_G = {
    "A": ".###.|#...#|#...#|#####|#...#|#...#|#...#",
    "B": "####.|#...#|#...#|####.|#...#|#...#|####.",
    "C": ".####|#....|#....|#....|#....|#....|.####",
    "D": "####.|#...#|#...#|#...#|#...#|#...#|####.",
    "E": "#####|#....|#....|####.|#....|#....|#####",
    "F": "#####|#....|#....|####.|#....|#....|#....",
    "G": ".####|#....|#....|#.###|#...#|#...#|.###.",
    "H": "#...#|#...#|#...#|#####|#...#|#...#|#...#",
    "I": "#####|..#..|..#..|..#..|..#..|..#..|#####",
    "J": "..###|...#.|...#.|...#.|...#.|#..#.|.##..",
    "K": "#...#|#..#.|#.#..|##...|#.#..|#..#.|#...#",
    "L": "#....|#....|#....|#....|#....|#....|#####",
    "M": "#...#|##.##|#.#.#|#.#.#|#...#|#...#|#...#",
    "N": "#...#|##..#|#.#.#|#..##|#...#|#...#|#...#",
    "O": ".###.|#...#|#...#|#...#|#...#|#...#|.###.",
    "P": "####.|#...#|#...#|####.|#....|#....|#....",
    "Q": ".###.|#...#|#...#|#...#|#.#.#|#..#.|.##.#",
    "R": "####.|#...#|#...#|####.|#.#..|#..#.|#...#",
    "S": ".####|#....|#....|.###.|....#|....#|####.",
    "T": "#####|..#..|..#..|..#..|..#..|..#..|..#..",
    "U": "#...#|#...#|#...#|#...#|#...#|#...#|.###.",
    "V": "#...#|#...#|#...#|#...#|#...#|.#.#.|..#..",
    "W": "#...#|#...#|#...#|#.#.#|#.#.#|##.##|#...#",
    "X": "#...#|#...#|.#.#.|..#..|.#.#.|#...#|#...#",
    "Y": "#...#|#...#|.#.#.|..#..|..#..|..#..|..#..",
    "Z": "#####|....#|...#.|..#..|.#...|#....|#####",
    "0": ".###.|#...#|#..##|#.#.#|##..#|#...#|.###.",
    "1": "..#..|.##..|..#..|..#..|..#..|..#..|.###.",
    "2": ".###.|#...#|....#|...#.|..#..|.#...|#####",
    "3": "####.|....#|....#|.###.|....#|....#|####.",
    "4": "...#.|..##.|.#.#.|#..#.|#####|...#.|...#.",
    "5": "#####|#....|####.|....#|....#|#...#|.###.",
    "6": ".###.|#....|#....|####.|#...#|#...#|.###.",
    "7": "#####|....#|...#.|..#..|.#...|.#...|.#...",
    "8": ".###.|#...#|#...#|.###.|#...#|#...#|.###.",
    "9": ".###.|#...#|#...#|.####|....#|....#|.###.",
    " ": ".....|.....|.....|.....|.....|.....|.....",
    ".": ".....|.....|.....|.....|.....|.....|..#..",
    ",": ".....|.....|.....|.....|.....|..#..|.#...",
    ":": ".....|..#..|.....|.....|.....|..#..|.....",
    "!": "..#..|..#..|..#..|..#..|..#..|.....|..#..",
    "?": ".###.|#...#|....#|...#.|..#..|.....|..#..",
    "'": "..#..|..#..|.....|.....|.....|.....|.....",
    "-": ".....|.....|.....|#####|.....|.....|.....",
    "_": ".....|.....|.....|.....|.....|.....|#####",
    "/": "....#|....#|...#.|..#..|.#...|#....|#....",
    "(": "...#.|..#..|.#...|.#...|.#...|..#..|...#.",
    ")": ".#...|..#..|...#.|...#.|...#.|..#..|.#...",
    "[": ".###.|.#...|.#...|.#...|.#...|.#...|.###.",
    "]": ".###.|...#.|...#.|...#.|...#.|...#.|.###.",
    "+": ".....|..#..|..#..|#####|..#..|..#..|.....",
    "%": "##..#|##..#|...#.|..#..|.#...|#..##|#..##",
    "#": ".#.#.|.#.#.|#####|.#.#.|#####|.#.#.|.#.#.",
    "&": ".##..|#..#.|#.#..|.#...|#.#.#|#..#.|.##.#",
    "*": ".....|#.#.#|.###.|#####|.###.|#.#.#|.....",
    ">": ".#...|..#..|...#.|....#|...#.|..#..|.#...",
    "<": "...#.|..#..|.#...|#....|.#...|..#..|...#.",
    "=": ".....|.....|#####|.....|#####|.....|.....",
    "|": "..#..|..#..|..#..|..#..|..#..|..#..|..#..",
    "@": ".###.|#...#|#.###|#.#.#|#.###|#....|.####",
    "·": ".....|.....|.....|..#..|.....|.....|.....",
    "▶": "#....|##...|###..|####.|###..|##...|#....",
    "▲": ".....|..#..|.###.|#####|.....|.....|.....",
    "★": ".....|..#..|#####|.###.|.#.#.|.....|.....",
}
GLYPHS = {k: v.split("|") for k, v in _G.items()}


def n(v: float) -> str:
    """숫자를 짧게 (소수점 2자리까지, 불필요한 0 제거)."""
    s = f"{v:.2f}".rstrip("0").rstrip(".")
    return s if s not in ("-0", "") else "0"


def text_width(s: str, scale: float) -> float:
    return (len(s) * 6 - 1) * scale if s else 0


def pixel_text(s: str, x: float, y: float, scale: float, fill: str, *, anchor: str = "start",
               gap: float = 0, unlit: str | None = None, cls: str | None = None,
               opacity: float | None = None) -> str:
    """픽셀 폰트 문자열 → <path>. y 는 글자 윗변. gap>0 이면 LED 도트(칸 사이 틈)."""
    s = s.upper()
    w = text_width(s, scale)
    if anchor == "end":
        x -= w
    elif anchor == "middle":
        x -= w / 2
    lit, off = [], []
    for i, ch in enumerate(s):
        g = GLYPHS.get(ch, GLYPHS["?"])
        ox = x + i * 6 * scale
        for r, row in enumerate(g):
            py = y + r * scale
            if gap:
                sz = scale - gap
                for c, v in enumerate(row):
                    (lit if v == "#" else off).append(f"M{n(ox + c * scale)} {n(py)}h{n(sz)}v{n(sz)}h{n(-sz)}z")
            else:
                c = 0
                while c < 5:
                    if row[c] == "#":
                        start = c
                        while c < 5 and row[c] == "#":
                            c += 1
                        run = (c - start) * scale
                        lit.append(f"M{n(ox + start * scale)} {n(py)}h{n(run)}v{n(scale)}h{n(-run)}z")
                    else:
                        c += 1
    out = []
    if unlit and off:
        out.append(f'<path d="{"".join(off)}" fill="{unlit}"/>')
    extra = (f' class="{cls}"' if cls else "") + (f' opacity="{opacity}"' if opacity is not None else "")
    if lit:
        out.append(f'<path d="{"".join(lit)}" fill="{fill}"{extra}/>')
    return "".join(out)


# ── pixel art ───────────────────────────────────────────────────────────
# ── 도트 아이콘 ─────────────────────────────────────────────────────────
ICON_PAL = {
    "W": WHITE, "O": ORANGE, "o": "#c4471c", "L": LIME, "C": CYAN, "c": "#1677c9",
    "S": "#ffd2b0", "s": "#e0a27a", "G": MUTED, "g": "#4a5372", "Y": "#ffd23f",
}


def pixel_icon(rows: list[str], x: float, y: float, s: float) -> str:
    """문자 격자 → 도트. 같은 색 가로 연속은 한 rect 로 합친다."""
    out = []
    for r, row in enumerate(rows):
        c = 0
        while c < len(row):
            ch = row[c]
            if ch == ".":
                c += 1
                continue
            e = c
            while e < len(row) and row[e] == ch:
                e += 1
            out.append(f'<rect x="{n(x + c * s)}" y="{n(y + r * s)}" width="{n((e - c) * s)}" '
                       f'height="{n(s)}" fill="{ICON_PAL[ch]}"/>')
            c = e
    return "".join(out)


def chamfer(x: float, y: float, w: float, h: float, c: float) -> str:
    """왼쪽 위·오른쪽 아래를 45도로 자른 사각형의 points."""
    pts = [(x + c, y), (x + w, y), (x + w, y + h - c), (x + w - c, y + h), (x, y + h), (x, y + c)]
    return " ".join(f"{n(px)},{n(py)}" for px, py in pts)


def plate(x, y, w, h, c, fill, stroke=None, sw=1):
    s = f' stroke="{stroke}" stroke-width="{sw}"' if stroke else ""
    return f'<polygon points="{chamfer(x, y, w, h, c)}" fill="{fill}"{s}/>'


def rect(x, y, w, h, fill, extra=""):
    return f'<rect x="{n(x)}" y="{n(y)}" width="{n(w)}" height="{n(h)}" fill="{fill}"{extra}/>'


CSS = """
.blink{animation:blink 1.1s steps(1,end) infinite}
@keyframes blink{50%{opacity:0}}
.seg{animation:segon 3s steps(2,end) infinite}
@keyframes segon{0%{opacity:.3}8%{opacity:1}}
.drift{animation:drift 2.8s linear infinite}
@keyframes drift{from{transform:translateX(-240px)}to{transform:translateX(1100px)}}
@media (prefers-reduced-motion:reduce){*{animation:none!important}}
"""


def svg_doc(w: float, h: float, label: str, body: str, css: str = "") -> str:
    import html
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{n(w)}" height="{n(h)}" viewBox="0 0 {n(w)} {n(h)}" '
        f'role="img" aria-label="{html.escape(label, quote=True)}" shape-rendering="crispEdges">\n'
        f"<style>{CSS}{css}</style>\n{body}\n</svg>\n"
    )


def still(svg: str) -> str:
    """정지 버전: 애니메이션을 모두 끈 SVG (움직임 줄이기 설정용 <picture> source)."""
    return svg.replace("<style>", "<style>*{animation:none!important}", 1)


def panel(w: float, h: float, c: float = 16) -> str:
    """큰 카드의 바탕: 컷 코너 면 + 모서리 브래킷."""
    k = 14
    return (
        plate(0.5, 0.5, w - 1, h - 1, c, PANEL, LINE)
        + f'<path d="M{n(w - 1 - k)} 1.5H{n(w - 1.5)}V{n(1 + k)}" fill="none" stroke="{LIME}" stroke-width="2"/>'
        + f'<path d="M1.5 {n(h - 1 - k)}V{n(h - 1.5)}H{n(1 + k)}" fill="none" stroke="{LIME}" stroke-width="2"/>'
    )


def header_bar(w: float, index: str, title: str, right: str | None = None, scale: float = 2.5) -> str:
    """카드 상단: [01] TITLE ----------- RIGHT"""
    th = 7 * scale
    tag_w = text_width(index, 2) + 16
    out = [plate(24, 20, tag_w, 26, 6, LIME), pixel_text(index, 24 + tag_w / 2, 26, 2, INK, anchor="middle")]
    tx = 24 + tag_w + 12
    out.append(pixel_text(title, tx, 33 - th / 2, scale, WHITE))
    line_x1 = tx + text_width(title, scale) + 14
    line_x2 = w - 24
    if right:
        out.append(pixel_text(right, w - 24, 33 - 5.25, 1.5, MUTED, anchor="end"))
        line_x2 = w - 24 - text_width(right, 1.5) - 14
    if line_x2 > line_x1:
        out.append(f'<line x1="{n(line_x1)}" y1="33" x2="{n(line_x2)}" y2="33" stroke="{LINE}" stroke-width="2" stroke-dasharray="4 4"/>')
    return "".join(out)
