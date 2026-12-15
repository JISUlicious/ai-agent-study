# 발표용 동작 예시 그림

"AI 에이전트 활용" 덱의 주요 사례가 실제로 동작하는 모습을 모은 그림입니다. 그림은 `docs/demo-shots/`에 있습니다. 2026-12-15에 덱 10 · 14 · 18 · 27 · 32쪽에 넣었습니다([skill-mcp-deck.md](skill-mcp-deck.md) "동작 예시 그림 쪽").

## 그림 목록

| 사례 | 파일 | 출처 |
|---|---|---|
| LLM Wiki | `01-llm-wiki.png` | 사용자가 보낸 Obsidian 화면(AI-WIKI 저장소, 파일 목록과 문서 연결 그래프) |
| Archify | `02-archify-jus.png` | `jus` 세션이 Archify Skill로 만든 .jus(adk-cc) 시스템 구조도. finalize 검사 4개 통과. 원본 `../ai-agent-demos/archify/.archify/jus/jus-architecture.html` |
| HyperFrames | `03-hyperframes-frame.png` | 이 작업에서 만든 6초 영상의 5.2초 프레임(덱에서는 아래 강아지 영상으로 교체) |
| HyperFrames | `03b-hyperframes-studio.png` | 강아지 프로젝트를 연 HyperFrames Studio 화면(6초 지점). 덱에는 아래 빈 영역을 잘라 `img/hf-studio.jpg`로 |
| HyperFrames | 덱 `img/dogs.mp4` | 강아지 두 마리(흰색, 짙은 회색)가 산을 배경으로 뛰노는 8초 애니메이션. 프로젝트는 `../ai-agent-demos/hyperframes/dogs` |
| Blender | `04-blender-mcp.png` | MCP for Blender 공식 README 그림(`ahujasid/mcp-for-blender`의 `assets/codex-screenshot.png`, 2026-12-15 받음). Codex 앱 대화창 옆 실시간 뷰포트 |
| n8n | `05-n8n.png` | n8n 공식 GitHub 저장소 README의 화면 그림(`n8n-io/n8n`의 `assets/n8n-screenshot-readme.png`, 2026-12-15 받음). 메일 답장 초안 워크플로 편집 화면 |

## 정한 것과 이유

- 계정이 필요 없는 사례만 다룹니다. Google Workspace CLI, Cloudflare MCP, Figma는 로그인이 필요해 제외했습니다.
- n8n은 사용자 결정으로 직접 구동하지 않고 공식 저장소의 화면 그림을 씁니다. 저장소에 있는 두 그림 중 README에 실린 쪽을 사용자가 골랐습니다. 덱에 넣을 때 출처(n8n GitHub)를 적습니다.
- LLM Wiki는 직접 만든 조회 결과 카드와 그래프 대신 사용자가 보낸 그림을 씁니다.
- Archify는 직접 만든 덱 개념 구조도 대신 `jus` 세션에서 받습니다(사용자 지정).
- Blender는 처음에 game004 `blender-modeling` 세션의 캐릭터 렌더를 골랐습니다. 그 렌더는 MCP가 아니라 Blender 명령줄 실행(`bl.sh`)으로 만든 것이어서 이 장(MCP로 앱 조종)과 맞지 않았고, 사용자 지시로 MCP for Blender 공식 그림으로 바꿨습니다.
- HyperFrames Studio 편집 화면은 미리보기가 뜨지 않아 쓰지 않았습니다.

## 덱에 넣기 전에 확인할 것

- `01-llm-wiki.png`에는 iPad 상태 표시줄과 파일 수("1,590개 파일")가 보입니다. 덱 9쪽에서는 페이지 수를 뺐으므로 넣을 때 잘라낼지 정합니다.

## 설치한 곳

덱 저장소 밖의 `../ai-agent-demos/`에만 설치했고 전역 Claude 설정은 바꾸지 않았습니다.

- Archify: `archify/.claude/skills/archify`
- HyperFrames: `hyperframes/.claude/skills/`(hyperframes, hyperframes-cli), 영상 프로젝트 `hyperframes/video`
- 원격 측정은 환경 변수로 껐습니다. HyperFrames SKILL.md가 요청하는 사용 기록 전송(`hyperframes events`)은 보내지 않았습니다.
- 조회 결과 카드와 그래프 그림은 `llm-wiki/`에 남겨 두었습니다. 조회 때 위키 저장소에는 쓰지 않았습니다. 명령줄 로그인이 만료돼 `claude -p` 대신 작업 세션에서 읽기 전용으로 조회했습니다.

## 강아지 애니메이션 (2026-12-15)

- 요청: 사용자 지시 "흰색과 검은색(짙은 회색) 털복숭이 강아지 둘이 산의 뛰노는 애니메이션".
- 만든 방식: HTML 한 파일(`index.html`)에 SVG 도형으로 배경(먼 산, 가까운 언덕, 꽃밭)과 강아지 두 마리를 그리고, GSAP 타임라인으로 움직임을 작성. 털은 원 여러 개를 겹쳐 표현. 장면 HTML은 스크립트(`gen.py`, 세션 임시 폴더)로 생성.
- 흐름: 흰 강아지가 앞서 달리다 2.2초에 크게 점프, 짙은 회색 강아지가 쫓아와 3초에 점프. 5초 뒤 둘이 멈추고 흰 강아지가 돌아서 놀자는 자세, 꼬리를 흔들며 깡충.
- 검사: `hyperframes check` 오류 0건. 경고 7건은 배경이 화면 밖으로 넘치는 것(시차 이동용, 의도)과 다리 · 꼬리 회전 축 경고(장면 사진으로 확인해 이상 없음), 장면을 하위 구성으로 나누라는 권고. 소리는 넣지 않음(덱에 넣는 짧은 영상이라).
- 렌더: 1920×1080, 30fps, 8초, 2.5MB. 덱에는 1280×720(약 400KB)으로 다시 인코딩해 넣음.
- Studio 화면: `hyperframes preview --background`로 띄우고 찍은 뒤 `--stop`으로 끔. Chrome 명령줄 스크린샷(`--screenshot`)은 Studio가 다 뜨기 전에 찍혀 빈 화면이 나와서, HyperFrames가 내려받아 둔 puppeteer-core로 페이지 로드 후 15초 기다려 찍음. 이때는 원격 측정 끄기 환경 변수를 넣음.
- 주의: 이번 `check` · `snapshot` · `render` 실행에서는 앞서와 달리 원격 측정 끄기 환경 변수(`HYPERFRAMES_NO_TELEMETRY`, `DO_NOT_TRACK`)를 넣지 않았습니다. CLI 기본 원격 측정이 전송됐을 수 있습니다. 사용 기록 전송(`hyperframes events`)은 이번에도 보내지 않았습니다.

## 변경 이력

- 2026-12-15: HyperFrames Studio 화면(`03b-hyperframes-studio.png`) 추가, 덱 18쪽에 영상과 나란히 넣음
- 2026-12-15: 사용자 지시로 강아지 애니메이션을 HyperFrames로 만들어 덱 18쪽 그림을 대체(위 "강아지 애니메이션")
- 2026-12-15: Blender 그림을 공식 README 화면으로 교체(사용자 지시). game004 렌더는 `../ai-agent-demos/04-blender.png`로 옮김.
- 2026-12-15: 다섯 장을 덱에 넣음. 위키 그림의 상태 표시줄 · 파일 수, n8n 그림의 브라우저 테두리를 잘라낸 판을 씀.
- 2026-12-15: 문서 작성. LLM Wiki, HyperFrames, Blender 그림 확보, Archify는 `jus` 세션에서 받은 구조도로 교체(직접 만든 덱 개념 구조도는 `../ai-agent-demos/archify/`로 옮김). n8n 공식 화면 그림 추가.
