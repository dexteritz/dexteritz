#!/usr/bin/env python3
"""최근 1년 기여 잔디 SVG(assets/contrib.svg)를 직접 만든다.

외부 서비스 없이 `gh api graphql` 만 쓴다. (로컬: gh 로그인 / Actions: GH_TOKEN)
사용법: python3 scripts/gen_contrib.py [GITHUB_LOGIN]
"""
import json
import subprocess
import sys
from datetime import date
from pathlib import Path

LOGIN = sys.argv[1] if len(sys.argv) > 1 else "Dolmaeng"
ROOT = Path(__file__).resolve().parent.parent
BG, BORDER, TEXT, MUTED = "#0a0e1a", "#1f2a48", "#ffffff", "#9ca3af"
FONT = "'Segoe UI', Ubuntu, 'Helvetica Neue', Arial, sans-serif"
# 기여 없음 → 많음 (배너의 라임색 계열)
LEVELS = {
    "NONE": "#141b34",
    "FIRST_QUARTILE": "#3b5a1f",
    "SECOND_QUARTILE": "#6c9a25",
    "THIRD_QUARTILE": "#9fd32f",
    "FOURTH_QUARTILE": "#c6ff3d",
}
ORDER = list(LEVELS)
CELL, PITCH = 11, 14
LEFT, TOP = 24, 34
MONTHS = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]

QUERY = """
query($login: String!) {
  user(login: $login) {
    contributionsCollection {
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
    return json.loads(out)["data"]["user"]["contributionsCollection"]["contributionCalendar"]


def build(cal):
    weeks = cal["weeks"]
    width = LEFT * 2 + len(weeks) * PITCH - (PITCH - CELL)
    grid_h = 7 * PITCH - (PITCH - CELL)
    height = TOP + grid_h + 44
    parts = []

    last_month = None
    for wi, week in enumerate(weeks):
        x = LEFT + wi * PITCH
        first = date.fromisoformat(week["contributionDays"][0]["date"])
        if first.month != last_month:
            # 월 라벨은 그 달 첫 주 위에만, 앞 라벨과 겹칠 만큼 가까우면 생략
            if last_month is not None or wi == 0 or first.day <= 7:
                parts.append(f'  <text x="{x}" y="{TOP - 12}" font-size="11" fill="{MUTED}">{MONTHS[first.month - 1]}</text>')
            last_month = first.month
        for d in week["contributionDays"]:
            y = TOP + d["weekday"] * PITCH
            parts.append(
                f'  <rect x="{x}" y="{y}" width="{CELL}" height="{CELL}" rx="2" fill="{LEVELS[d["contributionLevel"]]}">'
                f'<title>{d["date"]}: {d["contributionCount"]}</title></rect>'
            )

    base = TOP + grid_h + 28
    parts.append(
        f'  <text x="{LEFT}" y="{base}" font-size="12" fill="{MUTED}">'
        f'<tspan font-weight="700" fill="{TEXT}">{cal["totalContributions"]:,}</tspan> contributions in the last year</text>'
    )
    # 범례 (오른쪽 정렬)
    lx = width - LEFT - (len(ORDER) * PITCH + 62)
    parts.append(f'  <text x="{lx}" y="{base}" font-size="11" fill="{MUTED}">Less</text>')
    for i, lvl in enumerate(ORDER):
        parts.append(f'  <rect x="{lx + 30 + i * PITCH}" y="{base - 10}" width="{CELL}" height="{CELL}" rx="2" fill="{LEVELS[lvl]}"/>')
    parts.append(f'  <text x="{lx + 30 + len(ORDER) * PITCH + 4}" y="{base}" font-size="11" fill="{MUTED}">More</text>')

    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {width} {height}" '
        f'role="img" aria-label="GitHub contributions in the last year">\n'
        f'  <rect x="0.5" y="0.5" width="{width - 1}" height="{height - 1}" rx="8" fill="{BG}" stroke="{BORDER}"/>\n'
        f'  <g font-family="{FONT}">\n' + "\n".join(parts) + "\n  </g>\n</svg>\n"
    )


def main():
    cal = fetch()
    out = ROOT / "assets" / "contrib.svg"
    out.parent.mkdir(exist_ok=True)
    out.write_text(build(cal), encoding="utf-8")
    print(f"wrote assets/contrib.svg ({cal['totalContributions']} contributions)")


if __name__ == "__main__":
    main()
