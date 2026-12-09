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
PAL = {
    "K": "#05070d",  # 외곽선
    "O": ORANGE, "C": CYAN, "W": WHITE, "L": LIME, "G": MUTED,
    "S": "#f6c9a6",  # 피부
    "s": "#e3a981",  # 피부 그림자
    "E": "#05070d",  # 눈
    "P": "#2b3a67",  # 와이드 데님
    "R": "#ff7aa8",  # 혀 (장꾸)
}

# 덱스터 미니미 16x21: 고글 비니 · 윙크+메롱 · 하프집 트랙탑 · 와이드 팬츠 · 스케보
DEXTER = [
    "....KKKKKKKK....",
    "...KOOOOOOOOK...",
    "..KOOOOOOOOOOK..",
    ".KKCCKKKKKKCCKK.",
    ".KCWCKKKKKKCWCK.",
    ".KKCCKKKKKKCCKK.",
    "..KOOOOOOOOOOK..",
    "..KSSSSSSSSSSK..",
    "..KSEESSSSSSSK..",
    "..KSEESSSKKKSK..",
    "..KSSSSKKKSSSK..",
    "...KSSSSRSSSK...",
    "....KKKKKKKK....",
    "...KLLLWWLLLK...",
    "..KLWLLWWLLWLK..",
    "..KLWLLLLLLWLK..",
    "...KPPPPPPPPK...",
    "...KPPPKKPPPK...",
    "...KWWK..KWWK...",
    "KOOOOOOOOOOOOOOK",
    ".KCK........KCK.",
]
DEXTER_BODY_ROWS = 19  # 0~18 = 몸(통통 튐), 19~20 = 보드(고정)


def pixel_art(grid, x: float, y: float, scale: float, *, only: str | None = None,
              replace: dict | None = None) -> str:
    """문자 격자 → 색별 <path>. only: 이 문자들만 그림. replace: 문자 치환(예: 눈 → 피부)."""
    assert len({len(r) for r in grid}) == 1, "pixel art rows must have equal length"
    by_color: dict[str, list[str]] = {}
    for r, row in enumerate(grid):
        if replace:
            row = "".join(replace.get(ch, ch) for ch in row)
        c = 0
        while c < len(row):
            ch = row[c]
            if ch == "." or (only and ch not in only):
                c += 1
                continue
            start = c
            while c < len(row) and row[c] == ch:
                c += 1
            run = (c - start) * scale
            by_color.setdefault(PAL[ch], []).append(
                f"M{n(x + start * scale)} {n(y + r * scale)}h{n(run)}v{n(scale)}h{n(-run)}z")
    return "".join(f'<path d="{"".join(d)}" fill="{color}"/>' for color, d in by_color.items())


def minimi(x: float, y: float, scale: float) -> str:
    """덱스터 미니미: 몸은 통통 튀고(.bob), 왼쪽 눈은 가끔 깜빡(.eye), 보드는 고정."""
    body = DEXTER[:DEXTER_BODY_ROWS]
    board = DEXTER[DEXTER_BODY_ROWS:]
    return (
        f'<g class="bob">{pixel_art(body, x, y, scale, replace={"E": "S"})}'
        f'<g class="eye">{pixel_art(body, x, y, scale, only="E")}</g></g>'
        + pixel_art(board, x, y + DEXTER_BODY_ROWS * scale, scale)
    )


def minimi_css(scale: float) -> str:
    return (
        f".bob{{animation:bob .9s steps(1,end) infinite}}"
        f"@keyframes bob{{50%{{transform:translateY({n(-scale)}px)}}}}"
        ".eye{animation:eye 3.6s steps(1,end) infinite}"
        "@keyframes eye{0%{opacity:1}93%{opacity:0}97%{opacity:1}}"
    )


def sparkle(cx: float, cy: float, s: float, color: str, delay: float = 0) -> str:
    """픽셀 십자 반짝이."""
    d = (f"M{n(cx - s / 2)} {n(cy - 1.5 * s)}h{n(s)}v{n(3 * s)}h{n(-s)}z"
         f"M{n(cx - 1.5 * s)} {n(cy - s / 2)}h{n(3 * s)}v{n(s)}h{n(-3 * s)}z")
    return f'<path d="{d}" fill="{color}" class="blink" style="animation-delay:{n(delay)}s"/>'


# ── shapes ──────────────────────────────────────────────────────────────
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
