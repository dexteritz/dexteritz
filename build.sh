#!/usr/bin/env bash
# 1) 디자인 키트(배너·칩·태그·라벨·버튼)와 DESIGN.md 를 만들고
# 2) sections/*.md 를 파일명 순서대로 이어붙여 README.md 를 만든다.
# 사용법: ./build.sh
#   - 고칠 때는 sections/ 안의 해당 파일만 수정 (README.md 직접 수정 금지, 덮어써짐)
#   - 새 칩/태그가 필요하면 섹션에 <img src="./assets/kit/<이름>.svg" alt="글자"> 만 쓰면 자동 생성 (DESIGN.md 참고)
#   - 섹션 순서 변경 = 파일명 앞 숫자 변경, 섹션 삭제 = 파일 삭제, 추가 = 새 파일
set -euo pipefail
cd "$(dirname "$0")"

python3 scripts/kit.py

out="README.md"
first=1
: > "$out"
for f in sections/*.md; do
  if [ "$first" -eq 0 ]; then
    printf '\n<br/>\n\n' >> "$out"
  fi
  cat "$f" >> "$out"
  first=0
done
echo "built $out from $(ls sections/*.md | wc -l | tr -d ' ') sections"
