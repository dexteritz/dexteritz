#!/usr/bin/env python3
"""GitHub 통계 카드 SVG 2장(assets/stats.svg, assets/langs.svg)을 직접 만든다.

외부 서비스 없이 `gh api graphql` 만 쓴다. (로컬: gh 로그인 / Actions: GH_TOKEN)
공개 레포 기준 수치만 사용한다. 사용법: python3 scripts/gen_stats.py [GITHUB_LOGIN]
"""
import html
import json
import subprocess
import sys
from pathlib import Path

LOGIN = sys.argv[1] if len(sys.argv) > 1 else "Dolmaeng"
ROOT = Path(__file__).resolve().parent.parent
DISPLAY_NAME = "Dexter"  # 카드 제목에 보이는 이름
BG, BORDER, TITLE, TEXT, MUTED = "#0a0e1a", "#1f2a48", "#c6ff3d", "#ffffff", "#9ca3af"
FONT = "'Segoe UI', Ubuntu, 'Helvetica Neue', Arial, sans-serif"
# 노트북 출력물 용량 때문에 비율이 왜곡되는 언어는 제외
EXCLUDE_LANGS = {"Jupyter Notebook"}

QUERY = """
query($login: String!) {
  user(login: $login) {
    followers { totalCount }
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


def card(width, height, title, body):
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {width} {height}" role="img" aria-label="{html.escape(title)}">
  <rect x="0.5" y="0.5" width="{width - 1}" height="{height - 1}" rx="8" fill="{BG}" stroke="{BORDER}"/>
  <g font-family="{FONT}">
    <text x="24" y="36" font-size="17" font-weight="700" fill="{TITLE}">{html.escape(title)}</text>
{body}
  </g>
</svg>
"""


def stats_svg(u):
    c = u["contributionsCollection"]
    repos = u["repositories"]["nodes"]
    stars = sum(r["stargazerCount"] for r in repos)
    rows = [
        ("Public Repos", u["repositories"]["totalCount"], "#22d3ee"),
        ("Total Stars", stars, "#c6ff3d"),
        ("Commits (last year)", c["totalCommitContributions"], "#ff6b35"),
        ("Pull Requests", c["totalPullRequestContributions"], "#22d3ee"),
        ("Issues", c["totalIssueContributions"], "#c6ff3d"),
    ]
    body = []
    for i, (label, val, color) in enumerate(rows):
        y = 70 + i * 26
        body.append(f'    <rect x="24" y="{y - 10}" width="10" height="10" rx="2" fill="{color}"/>')
        body.append(f'    <text x="44" y="{y}" font-size="14" fill="{MUTED}">{html.escape(label)}</text>')
        body.append(f'    <text x="376" y="{y}" font-size="14" font-weight="700" fill="{TEXT}" text-anchor="end">{val:,}</text>')
    return card(400, 190, f"{DISPLAY_NAME}'s GitHub Stats", "\n".join(body))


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
    inner_w = 352
    body = [f'    <clipPath id="bar"><rect x="24" y="52" width="{inner_w}" height="10" rx="5"/></clipPath>',
            '    <g clip-path="url(#bar)">']
    x = 24.0
    for name, size in top:
        w = inner_w * size / grand
        body.append(f'      <rect x="{x:.2f}" y="52" width="{w:.2f}" height="10" fill="{colors[name]}"/>')
        x += w
    body.append("    </g>")
    for i, (name, size) in enumerate(top):
        col, row = i % 2, i // 2
        px, py = 24 + col * 180, 90 + row * 24
        body.append(f'    <circle cx="{px + 5}" cy="{py - 5}" r="5" fill="{colors[name]}"/>')
        body.append(f'    <text x="{px + 18}" y="{py}" font-size="13" fill="{TEXT}">{html.escape(name)} '
                    f'<tspan fill="{MUTED}">{100 * size / grand:.1f}%</tspan></text>')
    return card(400, 190, "Top Languages", "\n".join(body))


def main():
    u = fetch()
    assets = ROOT / "assets"
    assets.mkdir(exist_ok=True)
    (assets / "stats.svg").write_text(stats_svg(u), encoding="utf-8")
    (assets / "langs.svg").write_text(langs_svg(u), encoding="utf-8")
    print("wrote assets/stats.svg, assets/langs.svg")


if __name__ == "__main__":
    main()
