# 에이전트 하니스 사용자 기능 조사

다음 발표 주제("최신 에이전트 하니스를 사용자 관점에서 본 기능")의 분석 자료입니다. 하니스별 UI 항목과 slash command를 모아 기능 범주로 나누고, 공통 구조와 특화 기능을 정리했습니다. 2026-12-02 사용자 요청으로 시작했고, 결과는 화이트보드(https://claude.ai/artifact/VZcXKuLeQ6Q92brM5tpVmW)에 그렸습니다. 발표 자료는 아직 만들지 않습니다(사용자 지시: 분석 자료만).

## 조사 방법

- 하니스별 UI 항목과 slash command 목록은 ai-wiki 요청 32(기준일 2026-12-02)로 모았습니다. 위키의 하니스별 코드 · 문서 조사 페이지가 근거입니다.
- MCP와 Skills(커스텀 명령 · plugin 포함)의 사용자 기능은 사용자 허락으로 analysis-docs 세션에 따로 물었습니다(아래 절).
- 근거 수준: Claude Code, Antigravity, Grok Build는 공식 문서 기준(실제 바이너리로 확인하지 않음). Codex, opencode, Pi, Hermes, OpenClaw는 코드를 읽었지만 실행하지 않음.
- 대상(2026-12-02 사용자 결정): Claude Code, Codex, Antigravity, Grok Build, opencode, Pi, Hermes, OpenClaw. 처음 표에 있던 Cline, Goose, OpenHands는 빼고, Cursor는 Grok Build로 바꿔 다시 조사(ai-wiki 요청 33).

## 하니스 × 기능 범주

● 내장(명령 · UI 확인), ○ 확장 · 플러그인 · 부분, · 위키 · 문서에서 확인 안 됨("없음"이 아님). 범주는 5곳 이상이면 공통(초록), 4곳 이하면 복숭아로 칠했습니다.

| 범주 | Claude Code | Codex | Antigravity | Grok Build | opencode | Pi | Hermes | OpenClaw |
|---|---|---|---|---|---|---|---|---|
| 세션 재개 · 포크 | ● | ● | ● | ● | ● | ● | · | ○ |
| 되돌리기 · 체크포인트 | ● | · | ● | ● | ● | ● | · | · |
| context 압축 · 보기 | ● | ● | ● | ● | · | ● | ● | · |
| 모델 · 비용 | ● | ● | ● | ● | ● | ● | · | · |
| 권한 모드 · 승인 | ● | ● | ● | ● | ● | ○ | ● | ● |
| Plan 모드 | ● | ● | ● | ● | ● | ○ | ○ | · |
| /goal 자율 지속 | ● | ● | ● | ● | ● | ○ | ● | ● |
| 스케줄 · 자동화 | ● | · | ● | ● | ○ | · | ● | ● |
| 멀티에이전트 | ● | ● | ● | ● | ● | ○ | ● | · |
| MCP | ● | ● | ● | ● | ● | ○ | ○ | ● |
| Skills · plugin | ● | ● | ● | ● | ● | ● | ● | ● |
| Hooks | ● | ● | ● | ● | ○ | ○ | ○ | ○ |
| 사이드 질문 · steering | ● | ● | ● | ● | ● | · | ● | · |
| 리뷰 · 검증 명령 | ● | ● | · | ● | ● | · | · | · |
| 다른 하니스에서 옮겨 오기 | ● | ○ | · | ● | · | · | · | · |
| 미리보기 | ● | ● | ○ | ● | ○ | · | ○ | ○ |
| 아티팩트 | ● | ● | ● | ● | ○ | · | ● | ● |
| 내장 브라우저 | ● | ● | ● | ● | ● | ○ | ● | ● |
| 백그라운드 프로세스 | ● | ● | ● | ● | ● | · | ● | ● |
| 파일 트리 | ● | ● | ● | ○ | ● | · | ● | ● |
| 변경점 추적 | ● | ● | ● | ● | ● | ○ | ● | ● |
| 서피스 | CLI·IDE·앱·Web·Slack | TUI·IDE·앱 | CLI·App·IDE | 데스크톱·TUI·Web·iOS | TUI·앱·Web | TUI·SDK | CLI·Web·메신저 26 | 앱·메신저 28 |

판정 메모(해석): ○는 기능이 코어 밖(extension, 플러그인, 서드파티)에 있거나 일부만 있는 경우입니다. 예를 들어 Pi는 권한 팝업 · plan · todo · 서브에이전트를 의도적으로 코어에 넣지 않고 예제 extension으로 두고, /goal은 서드파티 pi-goal로만 있습니다. Hermes의 /plan은 프롬프트일 뿐이라 ○로 두었습니다. Hooks 행은 이 저장소의 hook 스터디(hook-points.md)를 함께 참고했습니다.

## 공통 구조

| 범주 | 대표 명령 · UI | 같은 뜻의 이름 |
|---|---|---|
| 세션 | /resume /fork /rewind | /branch /undo /checkpoint |
| context | /compact /context | /summarize /compress |
| 모델 · 비용 | /model /effort /usage | /cost /stats |
| 권한 | Shift+Tab 모드 순환, 상태바 표시 | 기본값이 auto로 이동(Claude Code v2.1.283, Antigravity v1.5.7) |
| 계획 | /plan, Shift+Tab | Plan agent(opencode) |
| 자율 지속 | /goal /loop /schedule | /heartbeat(Hermes · OpenClaw) /automation |
| 확장 | /mcp /skills /plugin /hooks | /플러그인:skill 네임스페이스 |
| 사이드 질문 | /btw | /side(Codex), /steer(Hermes) |
| 설정 · 도움말 | /config /status /help | /settings |

/goal 도입 순서: Codex 2026-04-30, Hermes 05-01, Claude Code 05-11, OpenClaw 05-29, opencode 10-29. Grok Build(당시 Cursor CLI)는 2026-08부터 순차 배포했고, 완료를 리뷰어 서브에이전트 다수결로 판정합니다. 비교 축은 완료를 누가 판정하는지(에이전트 자기 보고인지, 별도 judge인지)입니다.

## 특화 기능

| 하니스 | 특화 구조 · 기능 |
|---|---|
| Claude Code | Mods UI(패널 · band · toast · notice), /advisor(두 번째 모델에 자문), /teleport(클라우드 세션을 터미널로), /insights(사용 분석 리포트), /powerup(대화형 레슨) |
| Codex | 모든 클라이언트(TUI · IDE · 앱 · SDK)가 같은 JSON-RPC app-server에 붙음, Guardian 자동 리뷰어, /memories, /pets |
| Grok Build | Cursor 인수 뒤 통합(2026-11-30): 데스크톱 Agents Window + TUI 2.x. 다른 하니스 세션 이어받기(/resume-claude · /resume-codex · /resume-cursor, /import-claude), Claude · Cursor의 MCP · skill · hook · plugin 설정 읽기, 클라우드 이관(&), 메모리(/memory /dream), 워크플로(/create-workflow /workflows), Bugbot · /agent-review |
| Antigravity | Artifact 리뷰 패널(plan · walkthrough · 브라우저 녹화에 인라인 코멘트), /swarm /teamwork /boost, /grill-me(설계 인터뷰), /learn(rule · skill 제안) |
| opencode | 서버 하나에 TUI · Electron · web 클라이언트가 붙음, steer(단계 사이)와 queue(다음 턴) 구분, 서브에이전트는 늘 백그라운드 |
| Pi | 최소 코어: 권한 · plan · todo · 서브에이전트는 extension, /tree /clone 세션 트리, Extension UI API |
| Hermes | 메신저 게이트웨이 26종, /moa(Mixture-of-Agents), /steer, 프롬프트 상태 변경은 --now 없으면 다음 세션부터(캐시 보존), 에이전트가 skill을 직접 만듦 |
| OpenClaw | 메시징 채널 28종, progress_card 체크리스트, 채널로 받는 승인, /elevated, heartbeat · standing orders · cron |

## Grok Build (ai-wiki 요청 33)

- 이름이 가리키는 것이 넷입니다: 터미널 코딩 에이전트(grok CLI, 2026-05-25 beta, xai-org/grok-build), 모델 grok-build-0.1(2026-05-29 API), Grok 웹 · 앱의 Build 모드(2026-07-28), 그리고 2026-11-30 "Cursor is now Grok Build". 이 조사의 대상은 마지막 것입니다.
- SpaceX가 2026-08 Cursor 인수를 마쳤고, Cursor 데스크톱 앱이 Grok Build desktop app이 됐습니다. CLI 2.0.5(11-30)에서 Grok 터미널과 Cursor 에이전트 하니스를 합쳤습니다(화면은 Grok TUI, 하니스는 Cursor 쪽). 2026-12-07부터 Slack · GitHub · Linear의 ＠Cursor가 ＠Build로 바뀝니다. cursor.com/docs는 docs.grok.com/build로 308 리다이렉트됩니다.
- 서피스: 데스크톱(에디터 + Agents Window), TUI, 웹, iOS(원격 제어).
- 근거: 공식 문서 · 블로그 · changelog · 공개 저장소의 웹 원문(ai-wiki가 직접 읽음, 위키에는 넣지 않음). 명령 목록은 문서 기준이고 실행으로 확인하지 않았습니다. 저장소 코드 1.0.45는 통합 전 버전입니다.
- Cursor CLI에서 바뀐 것: /clear → /new(alias 유지), /summarize · /compress → /compact, /run-everything → /always-approve · /auto, /mcp · /plugin → /mcps · /plugins, /vim → /vim-mode, /shell → ! 접두어. /ask와 /debug는 TUI에 없고 Agents Window에만 Debug 모드가 있습니다.
- 같은 이름의 다른 동작: Agents Window의 checkpoint는 파일을 복원하지만 TUI의 /rewind는 대화만 자르고 파일은 복원하지 않습니다.
- 확장: TUI는 ~/.grok/config.toml(MCP), .grok/skills · ~/.agents/skills, .grok/hooks, .grok/plugins을 쓰고, Claude · Cursor의 MCP · skill · hook 설정과 .claude-plugin 형식도 읽습니다. 확장 모달 하나에 /hooks /plugins /marketplace /skills /mcps 탭이 있습니다.
- 주의: 워크플로 파일 형식이 문서마다 다릅니다(.rhai와 .js).

## MCP · Skills · 커스텀 명령 (analysis-docs)

analysis-docs 세션 조사(2026-12-02, 공식 문서와 최신 릴리스 태그 소스)입니다. 원문 문서는 analysis-docs 저장소 agent-modules/하니스_MCP_Skills_사용자기능.md와 상세 6개입니다(그쪽 커밋 · 푸시는 아직). Antigravity는 그 조사에 없어(Gemini CLI만 조사) ai-wiki 요청 32 · 34 내용으로 채웠습니다.

| 항목 | Claude Code | Codex | Antigravity | Grok Build | opencode | Pi | Hermes | OpenClaw |
|---|---|---|---|---|---|---|---|---|
| MCP 관리 | /mcp 패널 | /mcp · codex mcp | /mcp | Customize · /mcps | /mcps · 사이드바 | /mcp 화면 | – | mcp 14종 · UI |
| MCP 설정 형식 | JSON | TOML | – | JSON · TOML | JSON(C) | JSON | – | mcp.servers |
| resources ＠첨부 | 있음 | 없음 | – | – | 있음 | 없음 | 없음 | 없음 |
| prompts → 명령 | 있음 | 없음 | – | – | 있음 | 없음 | 없음 | 없음 |
| MCP 승인 기본 | 권한 모드 | 묻지 않음 | – | 매번 묻기 | 묻지 않음 | 코어에 없음 | – | – |
| skill 직접 호출 | /이름 | $이름 · /skills | /skills | /이름 | /이름 | /skill:이름 | 있음 | 있음 |
| skill 경로 | .claude | .agents · .codex | .agents | .grok .agents .claude | .agents .claude | .pi · .agents | .agents | .agents |
| agentskills.io 명시 | 아니오 | 아니오 | – | 예 | 아니오 | 예 | 예 | 예 |
| 커스텀 명령 | skill로 통합 | 폐기(skill) | – | skill로 전환 | 따로 둠 | 따로 둠 | 따로 둠 | 파일 형식 없음 |
| 플러그인 호환 | .claude-plugin | Agent Plugins · 4형식 | plugin 5요소 | .claude-plugin | 내장 플러그인 | npm · git 패키지 | – | 200개 넘음 |

- 공통으로 굳은 것: SKILL.md + frontmatter name · description(이름 64자 · 설명 1024자 제약까지 수렴), AGENTS.md(Gemini만 GEMINI.md), 그리고 / 메뉴 하나에 내장 명령 · 사용자 명령 · skill · MCP prompt가 섞여 나오는 구조.
- 커스텀 명령이 skill로 흡수되는 중입니다: Claude Code는 통합("Custom commands have been merged into skills"), Codex는 custom prompts 폐기(소스에 로더 없음), Grok Build는 /migrate-to-skills로 전환 중. opencode · Pi · Hermes는 따로 두고, OpenClaw는 명령 파일 형식 자체가 없습니다. 발표에서 둘을 별개 기능으로 나열하면 현재 상태를 과장합니다(analysis-docs 지적).
- .agents/skills가 사실상 공용 경로이고, Claude 플러그인 형식(.claude-plugin)은 Codex(4형식 인식)와 Grok Build가 받습니다.
- skill 호출 주체를 frontmatter로 정합니다: disable-model-invocation(사용자만), user-invocable(모델만). Claude Code · Grok Build · Pi가 지원하고 Codex는 policy.allow_implicit_invocation으로 끕니다. 대상 밖 Gemini CLI는 모델 자동 호출만 됩니다.
- MCP 세 요소 중 resources(＠첨부)와 prompts(→ 명령)의 사용자 UI는 대상 8곳 중 Claude Code와 opencode만 있습니다. Codex는 prompts/list를 부르는 코드가 없습니다.
- MCP 도구 승인 기본값이 갈립니다: 매번 묻기(Grok Build), 묻지 않음(Codex auto, opencode allow), 코어에 승인 UI 없음(Pi: 대신 노출을 codemode · deferred · direct · hidden 4단으로 조절, 기본 codemode라 MCP 도구가 모델에 선언되지 않음).
- 같은 기능의 설정 키가 제각각입니다(Streamable HTTP가 type: http, type: "remote" 등). Codex와 Pi는 SSE를 받지 않습니다. 타임아웃 단위도 다릅니다(opencode 밀리초, Pi 초).
- OpenClaw는 v2026.11.13에서 MCP가 코어로 들어왔습니다(mcp.servers, openclaw mcp 서브커맨드 14종, Control UI, OAuth). 요청 32의 "·"를 ●로 고쳤습니다. Hermes는 코드(mcp_tool*.py)에 MCP가 있지만 사용자 관리 UI는 확인되지 않아 ○로 두었습니다.
- 같은 제품도 실행 위치에 따라 지원 범위가 다릅니다(예: Grok Build의 Hosted Cloud Agents는 홈 설정을 읽지 않음).
- 대상 밖 제품의 관찰(참고): Roo Code는 v3.54.0(2026-05-15)이 "final release", Aider는 2025-08 뒤 릴리스 없음이고 MCP · Skills · AGENTS.md를 모두 지원하지 않습니다. analysis-docs는 Aider를 "확장과 통제를 하니스에 맡기는지, 사용자 손에 남는지"의 대비 사례로 제안했습니다.
- analysis-docs가 제안한 분류 축: MCP 세 요소 커버리지, skill 호출 주체, 승인 기본값, 커스텀 명령의 skill 흡수 진행도, 다른 하니스 경로 수용 범위.

## 작업 화면 기능 (ai-wiki 요청 35)

미리보기, 아티팩트, 내장 브라우저, 백그라운드 프로세스, 파일 트리, 변경점 추적을 서피스까지 나눠 본 표입니다(2026-12-02). Claude Code와 Antigravity는 위키 원문, 나머지는 공식 문서를 이번에 처음 읽었고 실행하지 않았습니다. AW는 Grok Build Agents Window(데스크톱)입니다.

| 범주 | Claude Code | Codex | Antigravity | Grok Build | opencode | Pi | Hermes | OpenClaw |
|---|---|---|---|---|---|---|---|---|
| 미리보기 | ● Desktop | ● 앱 | ○ App | ● AW | ○ Desktop | – | ○ Desktop | ○ Web |
| 아티팩트 | ● CLI · Desktop · Web | ● 앱 | ● App · CLI · IDE | ● AW Canvas | ○ 실험 | – | ● Desktop | ● Web · 앱 |
| 내장 브라우저 | ● Desktop · Chrome | ● 앱 | ● App · CLI | ● AW | ● Desktop | ○ skill | ● CLI · Desktop | ● Web · CLI |
| 백그라운드 프로세스 | ● /tasks · Desktop | ● /ps (TUI) | ● /tasks · App | ● /tasks (TUI) | ● TUI · Desktop | – (tmux) | ● Ctrl+T · /stop | ● Processes 패널 |
| 파일 트리 | ● Desktop | ● 앱 | ● App | ○ 에디터 | ● Desktop | – | ● Desktop · Web | ● Web |
| 변경점 추적 | ● /diff · Desktop | ● /diff · 앱 | ● /diff · App | ● AW · iOS | ● TUI · Desktop | ○ 도구 호출 | ● Desktop · /diff | ● Web |

- 여섯 범주 모두 앱 · 데스크톱 · 웹으로 옮겨 가는 중입니다. CLI · TUI에 남은 것은 백그라운드 프로세스와 diff 정도입니다. Codex는 CLI · IDE에서 브라우저를 지원하지 않는다고 명시했습니다.
- 미리보기: 자동 감지에 편집마다 검증까지 하는 것은 Claude Code Desktop뿐입니다(.claude/launch.json, autoVerify). Grok AW는 프롬프트 수준의 포트 감지, Codex는 사용자가 정의한 Action, 나머지는 localhost를 직접 엽니다.
- 아티팩트의 쓰임새가 세 갈래입니다: 승인 전 검토 게이트(Antigravity Artifact Review), 공유용 웹 페이지 · 위젯(Claude Artifacts, Grok Canvas, OpenClaw show_widget), 생성 파일 뷰어 · 갤러리(Codex, Hermes). CLI에서 다루는 곳은 Claude(/artifacts)와 Antigravity(Review panel)뿐입니다.
- 내장 브라우저는 어떤 브라우저를 쓰는지로 갈립니다: 사용자의 실제 Chrome과 로그인(Claude in Chrome, Antigravity CLI · IDE의 /browser, Hermes connect, Pi skill) / 격리된 내장 프로필(Claude Browser pane, Codex · Antigravity · Grok 앱, OpenClaw). 사용자가 같이 보는 방식은 앱 pane 공유, 패널로 원격 관전 후 넘겨받기(OpenClaw, Codex Cloud), 기본 headless(Hermes)입니다.
- 백그라운드 프로세스: 명령 이름이 /tasks(Claude, Antigravity, Grok, Hermes 별칭), /ps(Codex), 패널만(OpenClaw, opencode Shell 탭)으로 갈립니다. Claude · Grok · Hermes는 셸 · 서브에이전트 · 스케줄을 한 목록에 묶습니다. 재시작해도 살아남는 프로세스는 OpenClaw durable과 Antigravity sidecars입니다. Pi는 일부러 넣지 않고 tmux에 맡깁니다.
- 파일 트리는 모두 GUI 전용입니다(opencode TUI의 변경 파일 트리만 예외). 트리에서 편집까지 되는 곳은 Claude Desktop(로컬)과 Grok 에디터입니다.
- 변경점 추적: 이번 턴 · 에이전트 편집만 보는 기능(Claude 턴별, Antigravity Agent Edits, opencode · Hermes Last turn, OpenClaw 세션 기준선) / git 작업 트리 중심(Codex, Grok AW). 커밋 · 푸시 · PR까지 앱에서 끝내는 곳은 Claude Desktop, Codex 앱, Antigravity App, Grok AW, Hermes Desktop입니다.
- 표의 판정: 5곳 이상에 있으면 공통(초록). 미리보기만 3곳이라 복숭아입니다.

## 내장 기능 vs 사용자 확장

2026-12-02 사용자 요청: 하니스가 동작을 정해 둔 기능과, 사용자가 커스터마이징해 원하는 기능을 넣는 기능으로 나눠 봅니다. 기준은 "동작을 누가 정하나"입니다. 새 조사 없이 이 문서의 표들(메인 표, MCP · Skills 표, 작업 화면 표)과 구현 근거 문서로 분류했고, 분류 자체는 해석입니다.

- 내장: 하니스가 동작을 정하고, 사용자는 켜기 · 고르기 · 입력만 합니다.
- 사이: 하니스가 실행 틀을 정하고, 사용자가 규칙 · 정의를 채웁니다.
- 확장: 사용자가 파일 · 코드로 새 동작을 넣습니다.

둘로만 나누지 않고 "사이"를 둔 이유: 권한 · 스케줄 · 멀티에이전트는 틀(모드 종류, 스케줄러, 동시 수 · 깊이 제한)은 하니스가 정하지만 내용(allow · deny 규칙, 무엇을 언제 돌릴지, 에이전트 정의)은 사용자가 씁니다. 내장이나 확장 어느 한쪽에 넣으면 설명이 틀어집니다. 대안으로 "설정 가능 여부"를 기준으로 삼는 방법도 봤지만, 거의 모든 내장 기능에 설정값이 있어 구분이 서지 않아 쓰지 않았습니다.

| 분류 | 범주 | 사용자가 정하는 것 | 하니스가 정하는 것 | 있는 곳(●) |
|---|---|---|---|---|
| 내장 | 세션 재개 · 포크 | 어느 세션 · 시점으로 갈지 | 저장 형식, 복원 범위 | 6곳 |
| 내장 | 되돌리기 · 체크포인트 | 되돌릴 지점 | 무엇을 복원하나(파일까지 · 대화만) | 5곳 |
| 내장 | context 압축 · 보기 | 언제 압축할지(일부는 지시문 추가) | 요약 방식, 자동 압축 시점 | 6곳 |
| 내장 | 모델 · 비용 | 모델 · effort 선택 | 선택지, 사용량 표시 | 6곳 |
| 내장 | Plan 모드 | 켜고 끄기 | 계획 중 막는 도구, 승인 흐름 | 5곳 |
| 내장 | /goal 자율 지속 | 목표 문장 | 반복 방식, 완료 판정(자기 보고 · judge) | 7곳 |
| 내장 | 사이드 질문 · steering | 끼워 넣을 메시지 | 언제 반영하나(즉시 · 다음 턴) | 6곳 |
| 내장 | 리뷰 · 검증 명령 | 리뷰 대상 | 리뷰 절차, 리뷰어 구성 | 4곳 |
| 내장 | 다른 하니스에서 옮겨 오기 | 가져올 대상 | 읽을 수 있는 형식 | 2곳 |
| 내장 | 작업 화면 6개 | 열기 · 보기(미리보기는 실행 명령 설정) | 화면과 동작 전부 | 3~7곳 |
| 사이 | 권한 모드 · 승인 | allow · deny 규칙, 기본 모드 | 모드 종류, 분류기, 승인 UI | 7곳 |
| 사이 | 스케줄 · 자동화 | 무엇을 언제 돌릴지(프롬프트 · 주기) | 스케줄러, 실행 환경 | 5곳 |
| 사이 | 멀티에이전트 | 에이전트 정의(역할 · 도구 · 프롬프트) | 실행, 동시 수 · 깊이 제한 | 6곳 |
| 확장 | 지시 파일 | 규칙 · 프로젝트 지식(텍스트) | 언제 읽어 넣나 | 8곳 |
| 확장 | MCP | 도구 · 리소스 서버 | 연결 방식, 승인 기본값, 받는 요소 | 6곳 |
| 확장 | Skills · 커스텀 명령 | 절차 · 지식 문서(SKILL.md) | 언제 불러오나, 누가 호출하나 | 8곳 |
| 확장 | Hooks | 이벤트에 붙는 스크립트 | 이벤트 종류(14~48개) | 4곳 + 플러그인 4곳 |
| 확장 | plugin · extension | skill · hook · MCP · 에이전트 · mod를 담은 포장지, 코드 | 설치 형식, 노출 API | 8곳 |

"있는 곳"은 메인 표의 ● 수입니다. 지시 파일은 메인 표에 없는 행이라 ai-wiki 요청 36으로 채웠고, 작업 화면 6개는 범주별 수의 범위입니다. 보드에서는 분류 칸을 흰색(내장) · 노랑(사이) · 파랑(확장)으로 칠했습니다.

분류 결과:

- 사용자가 새 동작을 넣는 곳은 지시 파일 · MCP · Skills · Hooks · plugin 다섯. 나머지 범주는 내장이고, 권한 · 스케줄 · 멀티에이전트는 틀은 하니스가, 내용은 사용자가 정함
- 확장 지점마다 에이전트 루프에 끼어드는 자리가 다름: 지시 파일 → 프롬프트(항상), Skills → context(필요할 때), MCP → 도구, Hooks → 루프 제어(이벤트), 에이전트 정의 → 멀티에이전트. 지난 발표의 구성요소와 그대로 맞물림
- 내장 쪽은 명령 이름까지 수렴(공통 구조 표), 확장 쪽은 파일 형식까지 수렴(SKILL.md, AGENTS.md, .claude-plugin)
- 차이가 나는 곳: 내장은 "어떻게 동작하나"(/rewind 복원 범위, /goal 완료 판정), 확장은 "무엇을 받아 주나"(MCP 세 요소, hook 이벤트 수, MCP 승인 기본값)

경계가 하니스마다 다르고, 움직이는 중:

- 같은 기능이 다른 칸에 있음: Pi는 권한 · plan · todo · 서브에이전트를 extension으로, /goal은 서드파티로, 브라우저는 skill로 둠(메인 표에서 Pi는 ● 5, ○ 8). Hermes /plan은 프롬프트뿐. opencode · OpenClaw의 hooks는 플러그인 API
- 확장이 내장으로: OpenClaw MCP가 v2026.11.13에 코어로 들어옴
- 확장끼리 합쳐짐: 커스텀 명령이 skill로 흡수(Claude Code 통합, Codex 폐기, Grok Build 전환 중)
- 내장 동작에도 확장 지점이 붙음: 도구 호출 · 압축 · 세션 시작 같은 내장 동작 앞뒤에 hook 이벤트(Codex 14개 ~ Hermes 48개)
- 발표 축 후보: 기능을 코어에 많이 넣는 쪽(Claude Code, Grok Build: ● 20 이상) vs 코어를 작게 두고 확장에 맡기는 쪽(Pi)

## 하니스별 확장 지점 (ai-wiki 요청 36)

"내장 기능 vs 사용자 확장" 분류에서 비어 있던 확장 지점을 하니스별로 확인했습니다(2026-12-02). 칸마다의 근거(파일 · 경로 · 키), 근거 수준, 확신도, 기준 커밋은 harness-extension-points.md에 있습니다. 근거 수준: Claude Code · Antigravity는 위키 문서 미러(2026-11-18), Grok Build는 1.0.45 코드 + 2.x 문서, Codex · opencode · Pi · OpenClaw는 12-01~02 코드, Hermes는 12-01 코드. Antigravity는 CLI 문서 기준이고 IDE는 확인되지 않은 칸이 많습니다(표에 (CLI)로 표시).

| 확장 지점 | Claude Code | Codex | Antigravity | Grok Build | opencode | Pi | Hermes | OpenClaw |
|---|---|---|---|---|---|---|---|---|
| 지시 파일 | ● CLAUDE.md(+AGENTS) | ● AGENTS.md | ● AGENTS + GEMINI | ● AGENTS · CLAUDE | ● AGENTS(→CLAUDE) | ● AGENTS/CLAUDE 하나 | ● .hermes→AGENTS→CLAUDE | ● AGENTS · SOUL 등 |
| 서브에이전트 정의 | ● .claude/agents md | ● .codex/agents TOML | ● .agents/agents(CLI) | ● .grok · .claude/agents | ● .opencode/agents | – 예제 확장만 | ○ delegation 설정 | ● agents.entries |
| 권한 규칙 | ● allow · ask · deny | ● Starlark .rules | ● allow · ask · deny(CLI) | ● [permission] rules | ● 규칙 배열(마지막 우선) | ○ 도구 목록만 | ● deny glob · smart | ● tools allow · deny |
| 스케줄 정의 | ● /loop · /schedule | ○ 앱 UI만 | ○ 지속형은 App | ○ 세션 범위 | ● automation 도구 | – 확장으로 직접 | ● cron jobs.json | ● cron · webhook |
| UI 커스터마이징 | ● 상태줄 · 테마 · 키 · Mods | ● 상태줄 · 테마 · 키맵 | ● 상태줄 · 키(CLI) | ○ 상태줄만 | ● 테마 · 키 · TUI 플러그인 | ● 테마 · 키 · UI API | ● 스킨 · 상태바 | ● 테마 · 키 · identity |
| 코드 확장 API | ● Mods(JS/TS) | ○ SDK(밖) · notify | ○ SDK(밖) · hooks | ○ workflow 스크립트 | ● 플러그인(JS/TS) | ● 확장(TS) | ● 플러그인(Python) | ● 플러그인 SDK(TS) |
| 모델 · 프로바이더 | ● 게이트웨이 | ● model_providers | ● customModels(CLI) | ● BYOK | ● providers | ● models.json | ● 프로바이더 플러그인 | ● models.providers |

● 있음, ○ 일부, – 없음. 범주 칸은 ● 5곳 이상 초록, 4곳 이하 복숭아(스케줄 정의만 복숭아)입니다. MCP · Skills · Hooks · plugin은 위 절들에 있어 이 표에서 뺐습니다. 이 답으로 분류표의 지시 파일 "있는 곳"을 "대부분"에서 "8곳"으로 고쳤습니다.

정의 파일 쪽:

- 확장 지점 자체가 대부분 공통: 지시 파일 · 모델 프로바이더 8곳, 권한 규칙 · UI 7곳, 서브에이전트 정의 6곳, 코드 확장 API 5곳. 스케줄 정의만 4곳(나머지는 세션 범위나 앱 UI)
- 지시 파일은 이름이 AGENTS.md로 모였지만 읽는 방식이 갈림: Claude Code는 CLAUDE.md가 없을 때만 AGENTS.md, Antigravity는 AGENTS + GEMINI 누적, Pi · Hermes는 처음 찾은 하나만, Codex는 CLAUDE.md를 읽지 않음
- 서브에이전트 정의 형식: md + frontmatter(Claude Code · Antigravity · Grok Build · opencode) / 설정 파일(Codex TOML, OpenClaw json, Hermes delegation). Grok Build는 .claude/agents도 읽음
- 권한 규칙 문법이 제각각: Tool(specifier)(Claude Code · Antigravity CLI), Starlark(Codex), 규칙 배열(Grok Build · opencode), glob(Hermes). 우선순위도 deny 우선과 마지막 규칙 우선(opencode)으로 갈림

코드 쪽:

- 코드 확장이 세 갈래: 하니스 프로세스 안 플러그인(Claude Code Mods, opencode, Pi, Hermes, OpenClaw) / 스크립트 · 외부 명령만(Grok Build workflow, Antigravity hooks · sidecar, Codex notify) / SDK로 밖에서 구동(Codex, Antigravity)
- 플러그인 API가 넓은 곳은 하니스 부품까지 바꿈: OpenClaw register 약 58개(Provider, Channel, ContextEngine), Hermes 약 41개(memory_provider, context_engine), Pi 이벤트 약 40종. 앞 표의 "내장"도 여기선 갈아끼울 수 있음
- Pi는 정의 파일 대신 코드로 확장: 서브에이전트 · 스케줄 · 권한 규칙은 코어에 없고 TS 확장 API가 넓음
- 위키와 현재 코드가 다른 곳(ai-wiki 지적): Hermes 승인 기본 manual → smart, OpenClaw HEARTBEAT.md 폐기, opencode automations 기본 켜짐, Grok Build workflow 언어 Rhai → JS(문서끼리 다름)

## 확장 지점 활용 사례

확장 지점마다 사용자가 실제로 만든 사례(ai-wiki 요청 37, 2026-12-02)는 harness-extension-cases.md에 있습니다. 요약: 코어에 없는 기능을 확장으로 채우는 사례(Pi의 서브에이전트 · 권한), 여러 하니스를 가로지르는 도구(agentsync, agency-agents, dcg, ccusage), hook으로 위험 명령을 막는 사례(dcg, tdd-guard, Trail of Bits)가 두드러지고, context 관리나 모델 라우팅 같은 "내장" 기능도 확장으로 갈아끼웁니다. MCP · Skills · 명령 · plugin 사례(analysis-docs)는 harness-extension-cases-mcp-skills.md에 있고, 그 조사에서 전제 변경 4건이 나왔습니다: Codex plugin 체계(Agent Plugins), Claude Code mod(하니스 안에서 도는 plugin), Antigravity plugin 5요소, Grok Build 공식 plugin 저장소의 .claude-plugin 매니페스트. 그래서 위 MCP · Skills 표와 분류표의 plugin 칸을 고쳤습니다.

## 관찰 (해석)

- 공통 명령이 수렴했습니다: /model /clear /resume /fork /rewind /compact /plan /goal /mcp /plugin /config /help. Claude Code, Antigravity, Codex에 공통입니다(요청 32에서는 Cursor도 공통이었음, Grok Build 확인 중).
- 커스텀 명령이 skill로 흡수되고 있습니다(Claude Code, Antigravity, 요청 32 기준 Cursor 2.4). 플러그인 명령은 /플러그인:skill로 네임스페이스를 둡니다.
- 권한 UI가 수렴했습니다: Shift+Tab 순환과 상태바 표시(Claude Code, Antigravity, 요청 32 기준 Cursor CLI), 기본값은 LLM 분류기 기반 auto로 이동. Pi는 권한 팝업 자체를 두지 않는 예외입니다.
- ai-wiki가 제안한 대로, 제안한 8개 범주 밖에서 "자율 지속 · 스케줄"과 "멀티에이전트 오케스트레이션"이 따로 범주로 설 만큼 커졌습니다.
- 사이드 질문(/btw)과 steering(큐 · 즉시 반영)이 독립된 UI 패턴입니다.
- 새 범주(ai-wiki 요청 33 제안): 다른 하니스에서 옮겨 오기 · 이어받기. Claude Code의 /import, Grok Build의 /import-claude · /resume-codex 등과 다른 하니스 설정 읽기. 표에 행으로 더했습니다.
- 같은 이름이 다르게 동작하는 명령이 있습니다(/rewind: Claude Code는 파일까지, Grok Build TUI는 대화만).
- 서피스가 CLI 밖으로 넓어졌습니다(데스크톱 · 웹 · 모바일 · 메신저). 서피스 사이 이동(/teleport, /desktop, /remote-control)도 명령이 됩니다.
- 8개 범주에 잘 안 맞는 묶음(ai-wiki 제안): 검증 · 리뷰, 메모리 · 학습(/learn /insights /memory-update), 서피스 이동, 생성형 산출물(/design /slides /canvas), 개인화(/theme /pets), 마이그레이션(/import /migrate-to-skills).

## 빈칸

- 명령 이름만 있고 설명이 없는 곳: Codex(약 66개 중 일부), Hermes(105개 중 약 11개), Pi(24개)
- Gemini CLI는 2026-06-18부터 무료 · 소비자 사용이 Antigravity CLI로 넘어가 엔터프라이즈만 남았습니다. 표에는 Antigravity로 넣었습니다.
- 위키에 없거나 얕은 하니스(대상 밖): GitHub Copilot CLI · coding agent, Aider(README 수준), Roo Code, Amp, Kiro, Windsurf, Factory Droid, Jules, Warp
- Claude Code의 ＠멘션과 이미지 붙여넣기는 위키에서 확인되지 않았습니다(CLAUDE.md의 ＠imports만).
- Grok Build는 위키에 원문이 없고, 요청 33에서 ai-wiki가 웹 원문을 직접 읽어 확인했습니다(위키 적재는 사용자 승인 필요).

## 변경 이력

- 2026-12-02: analysis-docs 확장 사례 답의 전제 변경 4건을 반영(MCP · Skills 표 Codex · Antigravity 플러그인 칸, 분류표 plugin 행)하고 활용 사례 절에 링크를 더함
- 2026-12-02: 확장 지점 활용 사례 절(요약과 harness-extension-cases.md 링크)을 더함
- 2026-12-02: ai-wiki 요청 36 답으로 "하니스별 확장 지점" 절(7개 확장 지점 × 8곳 표, 정의 파일 · 코드 관찰)을 더하고, 근거 본문을 harness-extension-points.md로 분리
- 2026-12-02: 사용자 요청으로 "내장 기능 vs 사용자 확장" 절을 더함(내장 · 사이 · 확장 3단 분류표, 확장 지점과 루프 위치, 경계 이동 관찰)
- 2026-12-02: 작업 화면 표의 범주 칸도 빈도로 칠함(미리보기 복숭아, 나머지 초록)
- 2026-12-02: ai-wiki 요청 35 답으로 작업 화면 범주 6개(미리보기, 아티팩트, 내장 브라우저, 백그라운드 프로세스, 파일 트리, 변경점 추적)를 메인 표에 행으로 더하고, 서피스까지 나눈 표와 관찰을 더함
- 2026-12-02: analysis-docs 답으로 MCP · Skills · 커스텀 명령 절과 보드 섹션을 더함. OpenClaw MCP를 ●로, Hermes MCP를 ○로 고침
- 2026-12-02: 사용자 요청으로 공통 범주 기준을 5곳 이상으로 바꿈(5곳 이상 초록, 4곳 이하 복숭아. Hooks, 리뷰 · 검증, 다른 하니스에서 옮겨 오기만 복숭아). 범주별 구현을 소스 코드로 확인할 수 있는지 ai-wiki 요청 34로 조사를 시작하고, 결과용 화이트보드 "하니스 기능 구현 근거"(https://claude.ai/artifact/8qipePwRe2TaHV4LBe6z6B)를 만듦
- 2026-12-02: ai-wiki 요청 33(Grok Build) 답을 반영. 표의 Grok Build 열을 채우고 "다른 하니스에서 옮겨 오기" 행을 더함. 특화 기능 · /goal 순서 · 관찰 · 근거를 고치고 Grok Build 절을 더함
- 2026-12-02: 사용자 요청으로 Cline, Goose, OpenHands를 빼고 Cursor를 Grok Build로 바꿈. Grok Build는 ai-wiki 요청 33으로 다시 조사 중이라 표에 ?로 둠. 공통 · 특화 표와 관찰에서 빠진 하니스 사례를 지움
- 2026-12-02: 문서 작성. ai-wiki 요청 32 답으로 하니스 × 기능 범주 표, 공통 구조, 특화 기능, 관찰, 빈칸을 정리하고 화이트보드에 그림. MCP · Skills는 analysis-docs 답 대기
