#!/usr/bin/env bash
# 수정 → 빌드 → 커밋 → push 를 한 번에. (push 되면 프로필에 바로 반영)
# 사용법: ./publish.sh "커밋 메시지"
set -euo pipefail
cd "$(dirname "$0")"

msg="${1:-update profile}"
./build.sh
git add -A
if git diff --cached --quiet; then
  echo "바뀐 게 없어요."
  exit 0
fi
git commit -q -m "$msg"
# 자동 갱신 봇이 먼저 커밋해 둔 생성 파일(SVG 등)과 겹치면 내 수정 쪽을 우선
# (생성 파일은 push 후 Actions 가 다시 만들어 주므로 안전)
git pull --rebase -X theirs -q
git push -q
echo "배포 완료: https://github.com/dexteritz"
