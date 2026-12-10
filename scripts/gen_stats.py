#!/usr/bin/env python3
"""GitHub 데이터 카드 (디자인 시스템: scripts/design.py)

  assets/stats.svg / stats-m.svg : DEXTER'S GITHUB STATS (숫자 + 최근 잔디)
  assets/langs.svg / langs-m.svg : TOP LANGUAGES

외부 서비스 없이 `gh api graphql` 만 쓴다. (로컬: gh 로그인 / Actions: GH_TOKEN)
사용법: python3 scripts/gen_stats.py [GITHUB_LOGIN]
"""
from __future__ import annotations

import json
import subprocess
import sys
from datetime import date
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from design import (CYAN, DIM, LIME, LINE, MUTED, ORANGE, WHITE, header_bar, n, panel,  # noqa: E402
                    pixel_text, rect, still, svg_doc, text_width)

LOGIN = sys.argv[1] if len(sys.argv) > 1 else "dexteritz"
ROOT = Path(__file__).resolve().parent.parent
DISPLAY_NAME = "DEXTER"  # 카드 제목에 보이는 이름
EXCLUDE_LANGS = {
    "Jupyter Notebook",  # 노트북 출력물 용량 때문에 비율이 왜곡됨
    # Flutter 가 자동 생성하는 플랫폼 설정 코드 (직접 짠 코드가 아님)
    "C", "C++", "CMake", "Ruby", "Swift", "Objective-C", "Kotlin",
}
LEVEL_COLORS = {
    "NONE": DIM,
    "FIRST_QUARTILE": "#3b5a1f",
    "SECOND_QUARTILE": "#6c9a25",
    "THIRD_QUARTILE": "#9fd32f",
    "FOURTH_QUARTILE": LIME,
}
MONTHS = ["JAN", "FEB", "MAR", "APR", "MAY", "JUN", "JUL", "AUG", "SEP", "OCT", "NOV", "DEC"]

QUERY = """
query($login: String!) {
  user(login: $login) {
    repositories(first: 100, ownerAffiliations: OWNER, privacy: PUBLIC, isFork: false) {
      totalCount
      nodes {
        stargazerCount
        languages(first: 10, orderBy: {field: SIZE, direction: DESC}) {
          edges { size node { name color } }
        }
      }
    }
    contributionsCollection {
      totalCommitContributions
      totalPullRequestContributions
      totalIssueContributions
      contributionCalendar {
        totalContributions
        weeks { contributionDays { date weekday contributionCount contributionLevel } }
      }
    }
  }
}
"""


def fetch():
    out = subprocess.run(
        ["gh", "api", "graphql", "-f", f"query={QUERY}", "-F", f"login={LOGIN}"],
        check=True, capture_output=True, text=True,
    ).stdout
    return json.loads(out)["data"]["user"]


def dashed(x1, x2, y):
    return f'<line x1="{n(x1)}" y1="{n(y)}" x2="{n(x2)}" y2="{n(y)}" stroke="{LINE}" stroke-width="2" stroke-dasharray="4 4"/>'


# ── stats + contribution grid ───────────────────────────────────────────
def stats_svg(u, mobile: bool) -> str:
    c = u["contributionsCollection"]
    cal = c["contributionCalendar"]
    stars = sum(r["stargazerCount"] for r in u["repositories"]["nodes"])
    items = [
        ("PUBLIC REPOS", u["repositories"]["totalCount"], CYAN),
        ("STARS", stars, LIME),
        ("COMMITS 1Y", c["totalCommitContributions"], ORANGE),
        ("PULL REQS", c["totalPullRequestContributions"], CYAN),
        ("ISSUES", c["totalIssueContributions"], LIME),
    ]
    title = f"{DISPLAY_NAME}'S GITHUB STATS"

    if mobile:
        w, cols, num_s, lab_s = 440, 3, 4.5, 1.25
        rows_y = (78, 160)
        div_y, mon_y, top, pitch, cell = 234, 252, 268, 14, 11
        weeks = cal["weeks"][-26:]
        foot_s = 1.5
        parts = [header_bar(w, "01", title, None, 2)]
    else:
        w, cols, num_s, lab_s = 880, 5, 6, 1.5
        rows_y = (80,)
        div_y, mon_y, top, pitch, cell = 176, 196, 212, 15, 12
        weeks = cal["weeks"]
        foot_s = 2
        parts = [header_bar(w, "01", title, "LAST 365 DAYS")]

    inner = w - 48
    colw = inner / cols
    for i, (label, val, color) in enumerate(items):
        r, cidx = divmod(i, cols)
        x, y = 24 + cidx * colw, rows_y[r]
        parts += [
            rect(x, y, 28, 4, color),
            pixel_text(f"{val:,}", x, y + 16, num_s, WHITE),
            pixel_text(label, x, y + 16 + 7 * num_s + 10, lab_s, MUTED),
        ]
    parts.append(dashed(24, w - 24, div_y))

    gw = len(weeks) * pitch - (pitch - cell)
    left = (w - gw) / 2
    last = None
    for wi, week in enumerate(weeks):
        x = left + wi * pitch
        first = date.fromisoformat(week["contributionDays"][0]["date"])
        if first.month != last:
            if last is not None or first.day <= 7:
                parts.append(pixel_text(MONTHS[first.month - 1], x, mon_y, 1.25 if mobile else 1.5, MUTED))
            last = first.month
        for d in week["contributionDays"]:
            parts.append(
                f'<rect x="{n(x)}" y="{n(top + d["weekday"] * pitch)}" width="{cell}" height="{cell}" '
                f'fill="{LEVEL_COLORS[d["contributionLevel"]]}"><title>{d["date"]}: {d["contributionCount"]}</title></rect>'
            )

    base = top + 7 * pitch - (pitch - cell) + 22
    total = f'{cal["totalContributions"]:,}'
    parts += [
        pixel_text(total, left, base, foot_s, WHITE),
        pixel_text(" CONTRIBUTIONS", left + text_width(total, foot_s), base, foot_s, MUTED),
    ]
    ls = 1.25 if mobile else 1.5
    legend_w = text_width("LESS", ls) + 8 + 5 * pitch + 6 + text_width("MORE", ls)
    lx = left + gw - legend_w
    ly = base + (7 * foot_s - 7 * ls) / 2
    parts.append(pixel_text("LESS", lx, ly, ls, MUTED))
    sx = lx + text_width("LESS", ls) + 8
    for i, col in enumerate(LEVEL_COLORS.values()):
        parts.append(rect(sx + i * pitch, ly + 7 * ls / 2 - cell / 2, cell, cell, col))
    parts.append(pixel_text("MORE", sx + 5 * pitch + 6 - (pitch - cell), ly, ls, MUTED))

    h = base + 7 * foot_s + 26
    return svg_doc(w, h, f"{DISPLAY_NAME}'s GitHub Stats", panel(w, h) + "".join(parts))


# ── languages ───────────────────────────────────────────────────────────
def lang_totals(u):
    totals, colors = {}, {}
    for r in u["repositories"]["nodes"]:
        for e in r["languages"]["edges"]:
            name = e["node"]["name"]
            if name in EXCLUDE_LANGS:
                continue
            totals[name] = totals.get(name, 0) + e["size"]
            colors[name] = e["node"]["color"] or MUTED
    grand = sum(totals.values()) or 1
    top = sorted(totals.items(), key=lambda kv: -kv[1])[:8]
    return [(name, size / grand, colors[name]) for name, size in top]


def allocate(shares, slots):
    """비율을 칸 수로 (최대 잔여 방식)."""
    raw = [s * slots for s in shares]
    got = [int(r) for r in raw]
    for i in sorted(range(len(raw)), key=lambda i: raw[i] - got[i], reverse=True)[: slots - sum(got)]:
        got[i] += 1
    return got


def langs_svg(u, mobile: bool) -> str:
    langs = lang_totals(u)
    other = max(0.0, 1 - sum(p for _, p, _ in langs))
    if mobile:
        w, segs, cols, ns, ps, row_h, list_y = 440, 24, 2, 1.5, 1.25, 30, 110
        parts = [header_bar(w, "03", "TOP LANGUAGES", None, 2)]
    else:
        w, segs, cols, ns, ps, row_h, list_y = 880, 44, 4, 1.75, 1.5, 34, 116
        parts = [header_bar(w, "03", "TOP LANGUAGES", "PUBLIC REPOS")]

    inner = w - 48
    gap = 2
    sw = (inner - (segs - 1) * gap) / segs
    counts = allocate([p for _, p, _ in langs] + [other], segs)
    colors = [col for _, _, col in langs] + [DIM]
    i = 0
    for k, cnt in enumerate(counts):
        for _ in range(cnt):
            parts.append(rect(24 + i * (sw + gap), 72, sw, 16, colors[k],
                              f' class="seg" style="animation-delay:{n(0.1 + i * 0.03)}s"'))
            i += 1

    colw = inner / cols
    for idx, (name, pct, col) in enumerate(langs):
        r, cidx = divmod(idx, cols)
        x, y = 24 + cidx * colw, list_y + r * row_h
        parts += [
            rect(x, y + (7 * ns - 10) / 2, 10, 10, col),
            pixel_text(name, x + 18, y, ns, WHITE),
            pixel_text(f"{100 * pct:.1f}%", x + colw - 18, y + (7 * ns - 7 * ps) / 2, ps, MUTED, anchor="end"),
        ]
    rows = (len(langs) + cols - 1) // cols
    h = list_y + rows * row_h + 14
    return svg_doc(w, h, "Top Languages", panel(w, h) + "".join(parts))


def main():
    u = fetch()
    assets = ROOT / "assets"
    assets.mkdir(exist_ok=True)
    for mobile, suffix in ((False, ""), (True, "-m")):
        (assets / f"stats{suffix}.svg").write_text(stats_svg(u, mobile), encoding="utf-8")
        langs = langs_svg(u, mobile)
        (assets / f"langs{suffix}.svg").write_text(langs, encoding="utf-8")
        (assets / f"langs{suffix}-still.svg").write_text(still(langs), encoding="utf-8")
    print("wrote assets/stats(-m).svg, assets/langs(-m)(-still).svg")


if __name__ == "__main__":
    main()
