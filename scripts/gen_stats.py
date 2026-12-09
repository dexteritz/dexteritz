#!/usr/bin/env python3
"""GitHub 카드 SVG 2장을 직접 만든다.

  assets/stats.svg : "Dexter's GitHub Stats" (숫자 + 최근 1년 잔디를 한 카드에)
  assets/langs.svg : Top Languages

외부 서비스 없이 `gh api graphql` 만 쓴다. (로컬: gh 로그인 / Actions: GH_TOKEN)
사용법: python3 scripts/gen_stats.py [GITHUB_LOGIN]
"""
import html
import json
import subprocess
import sys
from datetime import date
from pathlib import Path

LOGIN = sys.argv[1] if len(sys.argv) > 1 else "Dolmaeng"
ROOT = Path(__file__).resolve().parent.parent
DISPLAY_NAME = "Dexter"  # 카드 제목에 보이는 이름
BG, BORDER, TITLE, TEXT, MUTED = "#0a0e1a", "#1f2a48", "#c6ff3d", "#ffffff", "#9ca3af"
FONT = "'Segoe UI', Ubuntu, 'Helvetica Neue', Arial, sans-serif"
# 노트북 출력물 용량 때문에 비율이 왜곡되는 언어는 제외
EXCLUDE_LANGS = {"Jupyter Notebook"}
# 잔디: 기여 없음 → 많음 (배너의 라임색 계열)
LEVELS = {
    "NONE": "#141b34",
    "FIRST_QUARTILE": "#3b5a1f",
    "SECOND_QUARTILE": "#6c9a25",
    "THIRD_QUARTILE": "#9fd32f",
    "FOURTH_QUARTILE": "#c6ff3d",
}
ORDER = list(LEVELS)
CELL, PITCH = 11, 14
MONTHS = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]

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


def svg(width, height, label, inner):
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" '
        f'viewBox="0 0 {width} {height}" role="img" aria-label="{html.escape(label)}">\n'
        f'  <rect x="0.5" y="0.5" width="{width - 1}" height="{height - 1}" rx="8" fill="{BG}" stroke="{BORDER}"/>\n'
        f'  <g font-family="{FONT}">\n{inner}\n  </g>\n</svg>\n'
    )


def stats_svg(u):
    c = u["contributionsCollection"]
    cal = c["contributionCalendar"]
    weeks = cal["weeks"]
    stars = sum(r["stargazerCount"] for r in u["repositories"]["nodes"])
    items = [
        ("Public Repos", u["repositories"]["totalCount"], "#22d3ee"),
        ("Total Stars", stars, "#c6ff3d"),
        ("Commits (last year)", c["totalCommitContributions"], "#ff6b35"),
        ("Pull Requests", c["totalPullRequestContributions"], "#22d3ee"),
        ("Issues", c["totalIssueContributions"], "#c6ff3d"),
    ]

    left = 24
    width = left * 2 + len(weeks) * PITCH - (PITCH - CELL)
    inner_w = width - left * 2
    col_w = inner_w / len(items)
    parts = [f'    <text x="{left}" y="36" font-size="17" font-weight="700" fill="{TITLE}">'
             f'{html.escape(DISPLAY_NAME)}&#x27;s GitHub Stats</text>']

    # 숫자 5개 (가로 한 줄)
    for i, (label, val, color) in enumerate(items):
        x = left + i * col_w
        parts.append(f'    <rect x="{x:.1f}" y="58" width="22" height="3" rx="1.5" fill="{color}"/>')
        parts.append(f'    <text x="{x:.1f}" y="88" font-size="26" font-weight="700" fill="{TEXT}">{val:,}</text>')
        parts.append(f'    <text x="{x:.1f}" y="108" font-size="12" fill="{MUTED}">{html.escape(label)}</text>')

    parts.append(f'    <line x1="{left}" y1="128" x2="{width - left}" y2="128" stroke="{BORDER}"/>')

    # 잔디
    top = 164
    last_month = None
    for wi, week in enumerate(weeks):
        x = left + wi * PITCH
        first = date.fromisoformat(week["contributionDays"][0]["date"])
        if first.month != last_month:
            if last_month is not None or wi == 0 or first.day <= 7:
                parts.append(f'    <text x="{x}" y="{top - 10}" font-size="11" fill="{MUTED}">{MONTHS[first.month - 1]}</text>')
            last_month = first.month
        for d in week["contributionDays"]:
            y = top + d["weekday"] * PITCH
            parts.append(
                f'    <rect x="{x}" y="{y}" width="{CELL}" height="{CELL}" rx="2" fill="{LEVELS[d["contributionLevel"]]}">'
                f'<title>{d["date"]}: {d["contributionCount"]}</title></rect>'
            )

    grid_h = 7 * PITCH - (PITCH - CELL)
    base = top + grid_h + 28
    parts.append(
        f'    <text x="{left}" y="{base}" font-size="12" fill="{MUTED}">'
        f'<tspan font-weight="700" fill="{TEXT}">{cal["totalContributions"]:,}</tspan> contributions in the last year</text>'
    )
    lx = width - left - (len(ORDER) * PITCH + 62)
    parts.append(f'    <text x="{lx}" y="{base}" font-size="11" fill="{MUTED}">Less</text>')
    for i, lvl in enumerate(ORDER):
        parts.append(f'    <rect x="{lx + 30 + i * PITCH}" y="{base - 10}" width="{CELL}" height="{CELL}" rx="2" fill="{LEVELS[lvl]}"/>')
    parts.append(f'    <text x="{lx + 30 + len(ORDER) * PITCH + 4}" y="{base}" font-size="11" fill="{MUTED}">More</text>')

    return svg(width, base + 22, f"{DISPLAY_NAME}'s GitHub Stats", "\n".join(parts))


def langs_svg(u):
    totals, colors = {}, {}
    for r in u["repositories"]["nodes"]:
        for e in r["languages"]["edges"]:
            n = e["node"]["name"]
            if n in EXCLUDE_LANGS:
                continue
            totals[n] = totals.get(n, 0) + e["size"]
            colors[n] = e["node"]["color"] or "#8b949e"
    grand = sum(totals.values()) or 1
    top = sorted(totals.items(), key=lambda kv: -kv[1])[:8]
    bar_w = 352
    parts = [
        f'    <text x="24" y="36" font-size="17" font-weight="700" fill="{TITLE}">Top Languages</text>',
        f'    <clipPath id="bar"><rect x="24" y="52" width="{bar_w}" height="10" rx="5"/></clipPath>',
        '    <g clip-path="url(#bar)">',
    ]
    x = 24.0
    for name, size in top:
        w = bar_w * size / grand
        parts.append(f'      <rect x="{x:.2f}" y="52" width="{w:.2f}" height="10" fill="{colors[name]}"/>')
        x += w
    parts.append("    </g>")
    for i, (name, size) in enumerate(top):
        col, row = i % 2, i // 2
        px, py = 24 + col * 180, 90 + row * 24
        parts.append(f'    <circle cx="{px + 5}" cy="{py - 5}" r="5" fill="{colors[name]}"/>')
        parts.append(f'    <text x="{px + 18}" y="{py}" font-size="13" fill="{TEXT}">{html.escape(name)} '
                     f'<tspan fill="{MUTED}">{100 * size / grand:.1f}%</tspan></text>')
    return svg(400, 190, "Top Languages", "\n".join(parts))


def main():
    u = fetch()
    assets = ROOT / "assets"
    assets.mkdir(exist_ok=True)
    (assets / "stats.svg").write_text(stats_svg(u), encoding="utf-8")
    (assets / "langs.svg").write_text(langs_svg(u), encoding="utf-8")
    print("wrote assets/stats.svg, assets/langs.svg")


if __name__ == "__main__":
    main()
