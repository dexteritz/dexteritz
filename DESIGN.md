<!-- 자동 생성 파일: scripts/kit.py 가 만든다. 직접 고치지 말 것 -->
# DEXTERITZ Design System

대문(README)에 쓰이는 에셋 키트. 모든 에셋은 `scripts/design.py` 의 토큰과 픽셀 폰트로 자동 생성된다.

## Tokens

| | name | hex |
|---|---|---|
| <img src="./assets/kit/_swatch-ink.svg" alt="ink" width="40"> | `ink` | `#0a0e1a` |
| <img src="./assets/kit/_swatch-lime.svg" alt="lime" width="40"> | `lime` | `#c6ff3d` |
| <img src="./assets/kit/_swatch-orange.svg" alt="orange" width="40"> | `orange` | `#ff6b35` |
| <img src="./assets/kit/_swatch-cyan.svg" alt="cyan" width="40"> | `cyan` | `#22d3ee` |
| <img src="./assets/kit/_swatch-white.svg" alt="white" width="40"> | `white` | `#f4f6fb` |
| <img src="./assets/kit/_swatch-muted.svg" alt="muted" width="40"> | `muted` | `#8a93ad` |

- 모서리: 둥근 모서리 없음. 45° 컷 코너만 사용
- 글자: 직접 정의한 5×7 픽셀 폰트 (아래). 시스템 폰트·이모지 사용 안 함

## Character

<img src="./assets/kit/_dexter.svg" alt="DEXTER minimi" width="200">

덱스터 미니미 16×21 도트. 고글 비니 · 윙크 + 메롱 · 하프집 트랙탑 · 와이드 팬츠 · 스케보. 격자는 `scripts/design.py` 의 `DEXTER`.

## Pixel font

<img src="./assets/kit/_glyphs.svg" alt="pixel font glyphs">

## Components

섹션 파일에 `<img src="./assets/kit/<파일명>.svg" alt="표시할 글자">` 를 쓰고 `./build.sh` 하면 자동 생성.

### Section title

| preview | file | alt |
|---|---|---|
| <img src="./assets/kit/title-02-player-card.svg" alt="PLAYER CARD"> | `title-02-player-card.svg` | PLAYER CARD |
| <img src="./assets/kit/title-04-loadout.svg" alt="LOADOUT"> | `title-04-loadout.svg` | LOADOUT |
| <img src="./assets/kit/title-05-quest-log.svg" alt="QUEST LOG"> | `title-05-quest-log.svg` | QUEST LOG |
| <img src="./assets/kit/title-06-training-log.svg" alt="TRAINING LOG"> | `title-06-training-log.svg` | TRAINING LOG |

### Chip

| preview | file | alt |
|---|---|---|
| <img src="./assets/kit/chip-back-spring.svg" alt="Spring"> | `chip-back-spring.svg` | Spring |
| <img src="./assets/kit/chip-back-supabase.svg" alt="Supabase"> | `chip-back-supabase.svg` | Supabase |
| <img src="./assets/kit/chip-front-flutter.svg" alt="Flutter"> | `chip-front-flutter.svg` | Flutter |
| <img src="./assets/kit/chip-front-nextjs.svg" alt="Next.js"> | `chip-front-nextjs.svg` | Next.js |
| <img src="./assets/kit/chip-front-react.svg" alt="React"> | `chip-front-react.svg` | React |
| <img src="./assets/kit/chip-front-tailwind.svg" alt="Tailwind"> | `chip-front-tailwind.svg` | Tailwind |
| <img src="./assets/kit/chip-lang-dart.svg" alt="Dart"> | `chip-lang-dart.svg` | Dart |
| <img src="./assets/kit/chip-lang-java.svg" alt="Java"> | `chip-lang-java.svg` | Java |
| <img src="./assets/kit/chip-lang-python.svg" alt="Python"> | `chip-lang-python.svg` | Python |
| <img src="./assets/kit/chip-lang-typescript.svg" alt="TypeScript"> | `chip-lang-typescript.svg` | TypeScript |
| <img src="./assets/kit/chip-sport-running.svg" alt="Running"> | `chip-sport-running.svg` | Running |
| <img src="./assets/kit/chip-sport-skateboarding.svg" alt="Skateboarding"> | `chip-sport-skateboarding.svg` | Skateboarding |
| <img src="./assets/kit/chip-sport-surfing.svg" alt="Surfing"> | `chip-sport-surfing.svg` | Surfing |
| <img src="./assets/kit/chip-sport-swimming.svg" alt="Swimming"> | `chip-sport-swimming.svg` | Swimming |

### Status tag

| preview | file | alt |
|---|---|---|
| <img src="./assets/kit/tag-clear.svg" alt="CLEAR"> | `tag-clear.svg` | CLEAR |
| <img src="./assets/kit/tag-in-progress.svg" alt="IN PROGRESS"> | `tag-in-progress.svg` | IN PROGRESS |
| <img src="./assets/kit/tag-playable.svg" alt="PLAYABLE"> | `tag-playable.svg` | PLAYABLE |
| <img src="./assets/kit/tag-private.svg" alt="PRIVATE"> | `tag-private.svg` | PRIVATE |

### Table label

| preview | file | alt |
|---|---|---|
| <img src="./assets/kit/label-backend-db.svg" alt="BACKEND / DB"> | `label-backend-db.svg` | BACKEND / DB |
| <img src="./assets/kit/label-class.svg" alt="CLASS"> | `label-class.svg` | CLASS |
| <img src="./assets/kit/label-frontend.svg" alt="FRONTEND"> | `label-frontend.svg` | FRONTEND |
| <img src="./assets/kit/label-home-base.svg" alt="HOME BASE"> | `label-home-base.svg` | HOME BASE |
| <img src="./assets/kit/label-info.svg" alt="INFO"> | `label-info.svg` | INFO |
| <img src="./assets/kit/label-languages.svg" alt="LANGUAGES"> | `label-languages.svg` | LANGUAGES |
| <img src="./assets/kit/label-main-quest.svg" alt="MAIN QUEST"> | `label-main-quest.svg` | MAIN QUEST |
| <img src="./assets/kit/label-name.svg" alt="NAME"> | `label-name.svg` | NAME |
| <img src="./assets/kit/label-quest.svg" alt="QUEST"> | `label-quest.svg` | QUEST |
| <img src="./assets/kit/label-side-quest.svg" alt="SIDE QUEST"> | `label-side-quest.svg` | SIDE QUEST |
| <img src="./assets/kit/label-status.svg" alt="STATUS"> | `label-status.svg` | STATUS |

### Button

| preview | file | alt |
|---|---|---|
| <img src="./assets/kit/btn-press-start-to-collab.svg" alt="PRESS START TO COLLAB"> | `btn-press-start-to-collab.svg` | PRESS START TO COLLAB |

### Banner

<img src="./assets/header.svg" alt="banner" width="100%">

문구는 `scripts/kit.py` 의 `BANNER` 에서 수정.
