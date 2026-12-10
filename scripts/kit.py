#!/usr/bin/env python3
"""DEXTERITZ 에셋 키트 생성기.

sections/*.md 에 적힌 <img src="./assets/kit/<종류>-<이름>.svg" alt="표시할 글자"> 를 읽어서
그 파일을 디자인 시스템(scripts/design.py) 규칙대로 만든다. 그림을 그릴 필요 없이 한 줄만 쓰면 된다.

  종류            파일명 예시                         alt (표시 글자)
  title-NN-*      title-02-player-card.svg           PLAYER CARD      섹션 타이틀 (NN = 번호)
  chip-lang-*     chip-lang-typescript.svg           TypeScript       라임 칩 (언어)
  chip-front-*    chip-front-react.svg               React            시안 칩 (프론트)
  chip-back-*     chip-back-spring.svg               Spring           오렌지 칩 (백엔드/DB)
  chip-sport-*    chip-sport-surfing.svg             Surfing          화이트 칩 (운동)
  tag-*           tag-clear.svg                      CLEAR            상태 태그 (clear/in-progress/playable/private)
  label-*         label-home-base.svg                HOME BASE        표 라벨
  btn-*           btn-press-start.svg                PRESS START      버튼

추가로 배너(assets/header.svg, header-m.svg)와 카탈로그(DESIGN.md)를 만든다.
쓰이지 않는 키트 파일은 지운다. 사용법: python3 scripts/kit.py
"""
from __future__ import annotations

import html
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from design import (CYAN, DEEP, DIM, GLYPHS, INK, LIME, LINE, MUTED, ORANGE, WHITE,  # noqa: E402
                    n, pixel_icon, pixel_text, plate, rect, still, svg_doc, text_width)

ROOT = Path(__file__).resolve().parent.parent
KIT = ROOT / "assets" / "kit"

# 배너 문구 (여기만 고치면 배너가 바뀐다)
BANNER = {
    "hud_left": "PLAYER 1 READY",
    "hud_right": "LV.99 // SEASON 2026",
    "title": "DEXTER",
    "tagline": "BUILD. BREAK. REMATCH.",
    "chip": "COMMITS ▲ NEVER STOP",
}

CHIP_ACCENT = {"lang": LIME, "front": CYAN, "back": ORANGE, "sport": WHITE, "tool": MUTED}
TAG_COLOR = {"clear": LIME, "in-progress": ORANGE, "playable": CYAN, "private": MUTED}


def check(label: str, name: str) -> str:
    up = label.upper()
    bad = sorted({ch for ch in up if ch not in GLYPHS})
    if bad:
        sys.exit(f"[kit] {name}: 픽셀 폰트에 없는 글자 {bad} (영문 대문자·숫자·기호만 가능)")
    return up


def rich(parts, x, y, s, anchor="start"):
    """색이 다른 조각들을 한 줄로: parts = [(text, color), ...]"""
    full = "".join(t for t, _ in parts)
    w = text_width(full, s)
    if anchor == "middle":
        x -= w / 2
    out, i = [], 0
    for t, color in parts:
        out.append(pixel_text(t, x + i * 6 * s, y, s, color))
        i += len(t)
    return "".join(out)


# ── components ──────────────────────────────────────────────────────────
def title(index: str, label: str) -> str:
    h, ts = 38, 2.5
    tag_w = text_width(index, 2) + 18
    w = tag_w + 14 + text_width(label, ts) + 18
    body = (
        plate(0.5, 0.5, w - 1, h - 1, 9, DEEP, LINE)
        + plate(0, 0, tag_w, h, 9, LIME)
        + pixel_text(index, tag_w / 2, (h - 14) / 2, 2, INK, anchor="middle")
        + pixel_text(label, tag_w + 14, (h - 7 * ts) / 2, ts, WHITE)
    )
    return svg_doc(w, h, label, body)


# 종목 칩 도트 아이콘 (16x16, 문자 → 색은 design.ICON_PAL)
SPORT_ICONS = {
    "surfing": [
        ".......OO.......",
        "......OOOO......",
        "......OWOO......",
        ".....OOWOOo.....",
        ".....YYYYYY.....",
        ".....OOWOOo.....",
        ".....OOWOOo.....",
        ".....OOWOOo.....",
        ".....OOWOOo.....",
        ".....OOWOOo.....",
        ".....OOWOOo.....",
        "......OWOo......",
        "..W...OOOo...W..",
        ".CCC.W.oo.WCCCC.",
        "CCCCCCCCCCCCCCCC",
        "cccccccccccccccc",
    ],
    "skateboarding": [
        "................",
        "................",
        "................",
        "................",
        "................",
        "O..............O",
        "OO............OO",
        ".OOOOOOOOOOOOOO.",
        ".YoooooooooooYo.",
        "..oooooooooooo..",
        "....gGG..GGg....",
        "...CCC....CCC...",
        "...CWC....CWC...",
        "...CCC....CCC...",
        "................",
        "................",
    ],
    "swimming": [
        "................",
        "...........SS...",
        "..........SSs...",
        ".........SSs....",
        "...OOOO..Ss.....",
        "..OOWOOO.Ss.....",
        ".OOOOOOOOSs.....",
        ".OOOOOOOOs......",
        ".gCCgCCgS.......",
        ".SSSSSSSs.......",
        "C.SSSSSs..CC..C.",
        "CCC.sss.CCCCCCCC",
        "CCCCCCCCCCCCCCCC",
        "cCCCcCCCcCCCcCCC",
        "cccccccccccccccc",
        "................",
    ],
    "running": [
        "................",
        "................",
        "................",
        "...LLLL.........",
        "..LWLLLL........",
        "..LLLLLLL.......",
        "..LLLLWLWL......",
        "..LLLLLWLWL.....",
        ".LLLLLLLLWLLL...",
        ".LLOOOLLLLLLLLL.",
        ".LLLOOOOLLLLLLLL",
        ".LLLLLLLLLLLLLLL",
        ".WWWWWWWWWWWWWWW",
        "..GgGgGgGgGgGgG.",
        "................",
        "................",
    ],
}


def chip(cat: str, label: str, slug: str = "") -> str:
    icon = SPORT_ICONS.get(slug) if cat == "sport" else None
    ts = 2
    if icon:
        h, ds = 36, 1.5                      # 아이콘 24px (16칸 x 1.5)
        tx = 10 + 16 * ds + 8
        mark = pixel_icon(icon, 10, (h - 16 * ds) / 2, ds)
    else:
        h, tx = 32, 30
        mark = rect(12, 12, 8, 8, CHIP_ACCENT.get(cat, WHITE))
    w = tx + text_width(label, ts) + 14
    body = plate(0.5, 0.5, w - 1, h - 1, 8, DEEP, LINE) + mark + pixel_text(label, tx, (h - 14) / 2, ts, WHITE)
    return svg_doc(w, h, label, body)


def tag(slug: str, label: str) -> str:
    h, ts = 26, 1.75
    color = TAG_COLOR.get(slug, WHITE)
    w = 12 + text_width(label, ts) + 12
    body = plate(0.75, 0.75, w - 1.5, h - 1.5, 6, DEEP, color, 1.5) + pixel_text(label, 12, (h - 7 * ts) / 2, ts, color)
    return svg_doc(w, h, label, body)


def label_(label: str) -> str:
    ts = 1.75
    h = 7 * ts
    w = 12 + text_width(label, ts)
    body = rect(0, h / 2 - 3, 6, 6, LIME) + pixel_text(label, 12, 0, ts, MUTED)
    return svg_doc(w, h, label, body)


def btn(label: str) -> str:
    h, ts = 48, 2
    w = 40 + text_width(label, ts) + 22
    body = (
        plate(0.75, 0.75, w - 1.5, h - 1.5, 11, DEEP, LIME, 1.5)
        + pixel_text("▶", 18, (h - 14) / 2, 2, LIME, cls="blink")
        + pixel_text(label, 40, (h - 14) / 2, ts, WHITE)
    )
    return svg_doc(w, h, label, body)


def swatch(color: str) -> str:
    return svg_doc(64, 40, color, plate(0.5, 0.5, 63, 39, 8, color, LINE))


def glyph_sheet() -> str:
    chars = "".join(GLYPHS)
    per_row, s, pad = 24, 3, 24
    rows = [chars[i:i + per_row] for i in range(0, len(chars), per_row)]
    w = pad * 2 + text_width("X" * per_row, s)
    h = pad * 2 + len(rows) * 7 * s + (len(rows) - 1) * 4 * s
    body = plate(0.5, 0.5, w - 1, h - 1, 12, DEEP, LINE)
    for r, line in enumerate(rows):
        body += pixel_text(line, pad, pad + r * 11 * s, s, WHITE)
    return svg_doc(w, h, "pixel font", body)


# ── banner ──────────────────────────────────────────────────────────────
def banner(mobile: bool) -> str:
    if mobile:
        w, h, bar_h, hs = 440, 290, 34, 1.5
        ts, gap, tx, ty, sh = 7, 1.5, 24, 62, 7
        gs, gy = 1.75, 130
        bs, bys, segn, segw, segg, bx = 1.5, (166, 186), 14, 10, 3, 56
        fills = (12, 9)
        cx, cy, cw, chh, cs = 24, 226, 392, 40, 1.75
        stripes = [(330, 30, ORANGE, 1), (370, 10, LIME, 1), (388, 80, CYAN, 0.16)]
        slope, speed_y = 110, (276, 282)
    else:
        w, h, bar_h, hs = 880, 300, 36, 2
        ts, gap, tx, ty, sh = 14, 3, 40, 70, 14
        gs, gy = 2.5, 196
        bs, bys, segn, segw, segg, bx = 2, (236, 260), 20, 11, 3, 84
        fills = (17, 13)
        cx, cy, cw, chh, cs = w - 336, 230, 304, 46, 2
        stripes = [(700, 56, ORANGE, 1), (772, 18, LIME, 1), (806, 120, CYAN, 0.16)]
        slope, speed_y = 130, (284, 291)

    b = BANNER
    parts = [
        '<defs>'
        f'<clipPath id="cut"><polygon points="{n(18)},0 {w},0 {w},{h - 18} {w - 18},{h} 0,{h} 0,18"/></clipPath>'
        '<pattern id="dots" width="16" height="16" patternUnits="userSpaceOnUse">'
        f'<rect width="2" height="2" fill="{WHITE}" fill-opacity=".045"/></pattern>'
        f'<linearGradient id="tg" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="{LIME}"/>'
        f'<stop offset="1" stop-color="{CYAN}"/></linearGradient>'
        '</defs>',
        '<g clip-path="url(#cut)">',
        rect(0, 0, w, h, INK),
        f'<rect width="{w}" height="{h}" fill="url(#dots)"/>',
    ]
    for xt, bw, color, op in stripes:
        pts = f"{n(xt)},{bar_h} {n(xt + bw)},{bar_h} {n(xt + bw - slope)},{h} {n(xt - slope)},{h}"
        parts.append(f'<polygon points="{pts}" fill="{color}" fill-opacity="{op}"/>')
    for i, sy in enumerate(speed_y):
        parts.append(rect(0, sy, 90 - i * 30, 2, WHITE, f' fill-opacity=".22" class="drift" style="animation-delay:{-i * 1.1}s"'))

    # HUD bar
    pw = text_width("P1", hs) + 12
    parts += [
        rect(0, 0, w, bar_h, DEEP),
        rect(0, bar_h - 1, w, 1, LINE),
        plate(16, (bar_h - 20) / 2, pw, 20, 5, LIME),
        pixel_text("P1", 16 + pw / 2, (bar_h - 7 * hs) / 2, hs, INK, anchor="middle"),
        pixel_text(b["hud_left"], 16 + pw + 10, (bar_h - 7 * hs) / 2, hs, LIME, cls="blink"),
        pixel_text(b["hud_right"], w - 16, (bar_h - 7 * hs) / 2, hs, MUTED, anchor="end"),
    ]

    # 아케이드 타이틀: 꽉 찬 픽셀 + 반 칸 오렌지 그림자 + 잉크 외곽 그림자
    parts += [
        f'<g transform="translate({tx} {ty}) skewX(-8)">',
        pixel_text(b["title"], sh, sh, ts, INK),
        pixel_text(b["title"], sh / 2, sh / 2, ts, ORANGE),
        pixel_text(b["title"], 0, 0, ts, "url(#tg)"),
        "</g>",
    ]

    # tagline + cursor
    line = "> " + b["tagline"]
    parts += [
        pixel_text(">", tx, gy, gs, ORANGE),
        pixel_text(line[1:], tx + 6 * gs, gy, gs, WHITE),
        rect(tx + text_width(line, gs) + 2 * gs, gy, 4 * gs, 7 * gs, LIME, ' class="blink"'),
    ]

    # HP / XP (segmented)
    for (lbl, color, fill_n, delay0), by in zip((("HP", ORANGE, fills[0], 0.2), ("XP", CYAN, fills[1], 1.0)), bys):
        parts.append(pixel_text(lbl, tx, by, bs, color))
        for i in range(segn):
            sx = bx + i * (segw + segg)
            if i < fill_n:
                parts.append(rect(sx, by, segw, 7 * bs, color, f' class="seg" style="animation-delay:{n(delay0 + i * 0.07)}s"'))
            else:
                parts.append(rect(sx, by, segw, 7 * bs, DIM))

    # scoreboard chip
    label = b["chip"]
    if "▲" in label:
        a, _, z = label.partition("▲")
        chip_parts = [(a, WHITE), ("▲", LIME), (z, WHITE)]
    else:
        chip_parts = [(label, WHITE)]
    parts += [
        plate(cx, cy, cw, chh, 10, DEEP, LIME, 1.5),
        rich(chip_parts, cx + cw / 2, cy + (chh - 7 * cs) / 2, cs, anchor="middle"),
        "</g>",
        f'<polygon points="18,0.5 {w - 0.5},0.5 {w - 0.5},{h - 18} {w - 18},{h - 0.5} 0.5,{h - 0.5} 0.5,18" '
        f'fill="none" stroke="{LINE}"/>',
    ]

    return svg_doc(w, h, f'{b["title"]} — {b["tagline"]}', "".join(parts))


# ── build ───────────────────────────────────────────────────────────────
IMG = re.compile(r"<img\b[^>]*>", re.I)


def attr(tag_html: str, name: str) -> str | None:
    m = re.search(rf'\b{name}="([^"]*)"', tag_html)
    return m.group(1) if m else None


def make(name: str, alt: str) -> str:
    if m := re.fullmatch(r"title-(\d+)-[a-z0-9-]+", name):
        return title(m.group(1), check(alt, name))
    if m := re.fullmatch(r"chip-(lang|front|back|sport|tool)-([a-z0-9-]+)", name):
        return chip(m.group(1), check(alt, name), m.group(2))
    if m := re.fullmatch(r"tag-([a-z0-9-]+)", name):
        return tag(m.group(1), check(alt, name))
    if re.fullmatch(r"label-[a-z0-9-]+", name):
        return label_(check(alt, name))
    if re.fullmatch(r"btn-[a-z0-9-]+", name):
        return btn(check(alt, name))
    sys.exit(f"[kit] 알 수 없는 키트 이름: {name}")


def main():
    KIT.mkdir(parents=True, exist_ok=True)
    wanted: dict[str, tuple[str, str]] = {}
    for md in sorted((ROOT / "sections").glob("*.md")):
        for tag_html in IMG.findall(md.read_text(encoding="utf-8")):
            src = attr(tag_html, "src") or ""
            m = re.fullmatch(r"\./assets/kit/([a-z0-9-]+)\.svg", src)
            if not m:
                continue
            alt = attr(tag_html, "alt")
            if not alt:
                sys.exit(f"[kit] {md.name}: {src} 에 alt 가 없음")
            wanted.setdefault(m.group(1), (alt, md.name))

    for name, (alt, _) in wanted.items():
        svg = make(name, alt)
        (KIT / f"{name}.svg").write_text(svg, encoding="utf-8")
        if "animation:" in svg.split("</style>")[0].split("@media")[0] and name.startswith("btn-"):
            (KIT / f"{name}-still.svg").write_text(still(svg), encoding="utf-8")   # 움직임 줄이기용
    for old in KIT.glob("*.svg"):
        base = old.stem.removesuffix("-still")
        if base not in wanted and not old.stem.startswith("_"):
            old.unlink()

    # 토큰 견본 + 글리프 시트
    swatches = {"ink": INK, "lime": LIME, "orange": ORANGE, "cyan": CYAN, "white": WHITE, "muted": MUTED}
    for k, v in swatches.items():
        (KIT / f"_swatch-{k}.svg").write_text(swatch(v), encoding="utf-8")
    (KIT / "_glyphs.svg").write_text(glyph_sheet(), encoding="utf-8")

    for mobile, sfx in ((False, ""), (True, "-m")):
        svg = banner(mobile)
        (ROOT / "assets" / f"header{sfx}.svg").write_text(svg, encoding="utf-8")
        (ROOT / "assets" / f"header{sfx}-still.svg").write_text(still(svg), encoding="utf-8")
    write_catalog(wanted, swatches)
    print(f"[kit] {len(wanted)} components + banner + DESIGN.md")


def write_catalog(wanted, swatches):
    groups = [("title-", "Section title"), ("chip-", "Chip"), ("tag-", "Status tag"),
              ("label-", "Table label"), ("btn-", "Button")]
    lines = [
        "<!-- 자동 생성 파일: scripts/kit.py 가 만든다. 직접 고치지 말 것 -->",
        "# DEXTERITZ Design System",
        "",
        "대문(README)에 쓰이는 에셋 키트. 모든 에셋은 `scripts/design.py` 의 토큰과 픽셀 폰트로 자동 생성된다.",
        "",
        "## Tokens",
        "",
        "| | name | hex |",
        "|---|---|---|",
    ]
    for k, v in swatches.items():
        lines.append(f'| <img src="./assets/kit/_swatch-{k}.svg" alt="{k}" width="40"> | `{k}` | `{v}` |')
    lines += [
        "",
        "- 모서리: 둥근 모서리 없음. 45° 컷 코너만 사용",
        "- 글자: 직접 정의한 5×7 픽셀 폰트 (아래). 시스템 폰트·이모지 사용 안 함",
        "",
        "## Pixel font",
        "",
        '<img src="./assets/kit/_glyphs.svg" alt="pixel font glyphs">',
        "",
        "## Components",
        "",
        "섹션 파일에 `<img src=\"./assets/kit/<파일명>.svg\" alt=\"표시할 글자\">` 를 쓰고 `./build.sh` 하면 자동 생성.",
        "",
    ]
    for prefix, title_ in groups:
        items = [(k, v[0]) for k, v in sorted(wanted.items()) if k.startswith(prefix)]
        if not items:
            continue
        lines += [f"### {title_}", "", "| preview | file | alt |", "|---|---|---|"]
        for k, alt in items:
            lines.append(f'| <img src="./assets/kit/{k}.svg" alt="{html.escape(alt)}"> | `{k}.svg` | {html.escape(alt)} |')
        lines.append("")
    lines += [
        "### Banner",
        "",
        '<img src="./assets/header.svg" alt="banner" width="100%">',
        "",
        "문구는 `scripts/kit.py` 의 `BANNER` 에서 수정.",
        "",
    ]
    (ROOT / "DESIGN.md").write_text("\n".join(lines), encoding="utf-8")


if __name__ == "__main__":
    main()
