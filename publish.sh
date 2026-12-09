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
git pull --rebase -q   # 자동 갱신 봇 커밋이 먼저 올라가 있어도 안전하게
git push -q
echo "배포 완료: https://github.com/Dolmaeng"
