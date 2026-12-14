# skill · MCP와 하니스 내장 기능의 연동

skill이나 MCP가 하니스의 미리보기 · 훅 · 승인 · 태스크 · UI 같은 내장 기능과 맞물려 동작하는 사례입니다. 2026-12-02 사용자 요청("skills나 MCP가 하니스의 미리보기나 hook 등의 기능과 연동하여 작동하도록 구성된 사례")으로 analysis-docs 세션에 물었습니다(MCP · Skills는 analysis-docs에 물어도 된다고 사용자가 허락함). 보드(https://claude.ai/artifact/VZcXKuLeQ6Q92brM5tpVmW)의 "skill · MCP와 하니스 내장 기능의 연동" 섹션에 그렸습니다.

원문은 analysis-docs 저장소 agent-modules/하니스_내장기능_연동사례.md(506줄)입니다. 받을 때는 커밋 전이었습니다. 원문이 길어 옮기지 않고, 보드에 실은 것과 근거만 적습니다. 원문은 사례 20건, MCP 프리미티브(MCP Apps · elicitation · channels)별 하니스 차이, Claude Code skill frontmatter 필드, 패턴 5종, 하니스별 개방도를 다룹니다.

## 고른 기준

앞 사례 표와 같이 인기를 우선했습니다. 다만 이번 주제는 대부분 하니스 공식 기능(훅 타입, plugin API, MCP Apps 진입점)이라 스타를 잴 대상이 없어 "공식 문서"로 표시했습니다. 공식 plugin(project-artifact, session-report, receipts)은 claude-plugins-official 저장소 스타(★49k)를 붙였습니다. 커뮤니티 사례는 스타 1,000 미만을 뺐습니다: open-plan-annotator ★100, claude-flightdeck ★366, claude-carbon ★259, opencode-cache-stats ★28. 남은 커뮤니티 사례는 claude-hud(★29k) 하나입니다. open-plan-annotator는 "plan 제출을 가로채 브라우저 주석 UI로 검토받는" 흐름이 B 패턴의 가장 깔끔한 예라, 발표에서 구조 예시로 쓸 만합니다(인기 사례는 아님).

대안으로 인기 기준을 이 섹션에서만 풀어 20건을 다 싣는 방법도 봤지만, 앞 섹션들과 기준이 달라지고 README 수준 근거(3건)가 섞여 쓰지 않았습니다.

## 사례 (패턴 순)

| 패턴 | 사례 | 하니스 | 맞물린 내장 기능 | 어떻게 | 인기 | 근거 |
|---|---|---|---|---|---|---|
| A 확장→내장 | project-artifact plugin | Claude Code | Artifact 도구 | 설명에 "내장 Artifact 도구 필요(claude.ai 로그인)"라고 적음. 같은 설정이면 같은 URL에 다시 배포. Artifact의 CSP 때문에 단일 HTML로 만듦 | ★49k(공식 plugin 저장소) | 코드 |
| A 확장→내장 | 훅에서 내장 도구 호출 | Antigravity | 스케줄 · 서브에이전트 · 태스크 · 질문 | 훅이 schedule · invoke_subagent · manage_task · ask_question을 그대로 부름. MCP 호출도 call_mcp_tool 하나로 추상화 | 공식 문서 | 문서 |
| A 확장→내장 | MCP 앱 호스트 액션 | Antigravity | 사이드 패널 · 새 대화 | toggle-aux-pane으로 내장 패널을 열고, ui/message에 target new를 붙여 백그라운드 대화를 새로 시작 | 공식 문서 | 문서 |
| A 확장→내장 | required_environment_variables | Hermes | 비밀값 입력 프롬프트 | skill을 불러올 때 하니스가 값을 물어 .env에 저장하고 대화에는 넣지 않음 | 공식 문서 | 문서 |
| B 내장→확장 | type: "mcp_tool" 훅 | Codex | 라이프사이클 이벤트 → MCP 도구 | PostToolUse 등에서 연결된 MCP 도구를 직접 부름. 막는 결정을 돌려받을 수 있고, 오류 · 서버 없음은 막지 않음(fail-open) | 공식 문서 | 문서 |
| B 내장→확장 | MCP 호출 자동 백그라운드 + MCP tasks | Claude Code | /tasks · 푸터 | 2분 넘는 MCP 호출은 하니스가 태스크로 감쌈. MCP tasks는 서버가 작업을 갖고 하니스는 표시만 함 | 공식 문서 | 문서 |
| B 내장→확장 | async: true 훅 | Codex | 모델 컨텍스트 | 끝나면 "다음 안전한 지점"에 결과를 넣음. 막거나 승인하거나 고쳐 쓸 수는 없음 | 공식 문서 | 문서 |
| C UI 차용 | claude-hud | Claude Code | 상태줄 | 설치 때 statusLine 설정을 직접 씀. 매 메시지 세션 JSON을 받아 컨텍스트 · 도구 · 에이전트 · todo를 그림. 자기 코드를 node --permission으로 가둠 | ★29k | 코드 |
| C UI 차용 | GUI · TUI plugin part | opencode | 패널 · 슬롯 4곳 · 설정 화면 · 명령 팔레트 | 한 패키지를 server · tui · gui · rpc part로 나눔. 호스트 메뉴 컴포넌트로 그려야 키보드 이동이 맞음 | 공식 문서 | 문서 |
| C UI 차용 | MCP Apps(UI 리소스) | Antigravity · ChatGPT · Codex 데스크톱 | 인라인 카드 · 사이드 · 전체 화면 | 도구가 _meta.ui.resourceUri로 UI를 선언하고 하니스가 iframe에 띄움. Claude Code는 인식만 하고 그리지 않음 | 공식 규격 | 문서 |
| D 대체 · 가로챔 | file 진입점 | Antigravity | 내장 파일 뷰어 | MCP 앱이 맡은 확장자를 열면 내장 뷰어 대신 뜸. 파일 읽기는 하니스가, 그리기는 앱이 함 | 공식 문서 | 문서 |
| D 대체 · 가로챔 | compaction 훅 | opencode | 컨텍스트 압축 | event.result를 채우면 하니스의 요약 호출을 건너뛰고 plugin 요약을 기록. 압축을 넘기는 하니스는 확인한 범위에서 opencode뿐 | 공식 문서 | 문서 |
| D 대체 · 가로챔 | PermissionRequest 훅 | Codex | 승인 프롬프트 | allow면 프롬프트를 띄우지 않음. 여러 훅이 답하면 deny가 이김. mcp_tool 타입으로 쓰면 MCP 서버가 승인권자가 됨 | 공식 문서 | 문서 |
| A · D 양방향 | ctx.permission · push | opencode | 승인 · 휴대폰 알림 | plugin이 승인 프롬프트를 띄우고(assert) 대기 요청에 답함. push.hook("send")로 하니스 자신의 알림을 고치거나 막음 | 공식 문서 | 문서 |
| D 대체 · 가로챔 | 확장이 TUI · 내장 기능 교체 | Pi | 푸터 · 헤더 · MCP · codemode | 내장 기능도 같은 확장 API로 만들어져 있어 끄거나 바꿀 수 있음. 내장과 확장의 경계가 없는 쪽 끝 | 공식 문서 | 문서 |
| E 기록 읽기 | session-report · receipts plugin | Claude Code | 세션 트랜스크립트 | 트랜스크립트로 토큰 · 비용 리포트. receipts는 "개수와 프로젝트 이름만 전송"을 설명에 밝힘 | ★49k(공식 plugin 저장소) | 코드 |

## 연동 패턴 다섯 가지 (analysis-docs 정리)

- A 확장 → 내장 호출: 확장이 Artifact · 승인 프롬프트 · 스케줄 · 알림을 부름. 내장 도구 의존을 선언할 스키마가 없어(Codex dependencies.tools는 MCP만 받음) 설명 문장에 적음. 내장 기능이 없는 곳에서는 조용히 실패
- B 내장 → 확장 트리거: plan 제출 · 도구 호출 · 2분 넘는 MCP 호출 · 매 메시지가 확장을 깨움. 트리거 지점이 곧 권한 지점이라 Codex는 훅 스크립트가 바뀌면 다시 검토를 받게 함
- C 내장 UI 차용: 상태줄 · 패널 · 설정 화면 · MCP Apps. 잘 만든 쪽은 직접 그리지 않고 설정 스키마(userConfig)나 호스트 메뉴 컴포넌트로 하니스에 그리게 맡김. 직접 그리면 테마 · 키보드가 어긋남
- D 내장을 대체 · 가로챔: 파일 뷰어 · 압축 · 승인 프롬프트를 확장이 대신해도 사용자 눈에는 그대로 보임. 사고가 나면 원인을 찾기 가장 어려운 층
- E 하니스 기록 읽기: 트랜스크립트 · 사용량을 읽어 리포트를 만듦. 대화 전문을 읽으니 무엇을 내보내는지 밝혀야 함(receipts가 본보기)

## 하니스마다 열어 둔 자리가 다름

- 제품 형태를 따라감: opencode는 서버 · TUI · GUI · RPC로 나뉜 설계라 UI와 루프를 둘 다 엶. Antigravity는 앱이 먼저라 MCP UI가 가장 넓음. Claude Code는 터미널이 먼저라 mod 페인 · 밴드 · 상태줄은 열고 MCP의 HTML UI는 그리지 않음
- 같은 기능을 다른 층에서 엶: 승인 개입을 Codex는 훅 이벤트로, opencode는 plugin API로, Claude Code는 도구 _meta와 allowed-tools로. 여러 하니스에 그대로 쓰는 승인 plugin은 만들 수 없음
- 가장 깊이 연 자리: opencode는 압축을, Codex는 승인을 확장에 넘김. 둘 다 안전장치를 둠(Codex는 deny 우선 · 스크립트가 바뀌면 재검토, opencode는 정책 plugin을 저장소 설정으로 끌 수 없게 함)
- MCP Apps: OpenAI와 Antigravity 문서가 똑같이 "UI를 못 그리는 클라이언트를 위해 평문 결과도 돌려줘라"고 권함. modelcontextprotocol.io 지원 매트릭스는 커뮤니티가 관리하고 Antigravity가 빠져 있어, 빈칸을 미지원으로 읽으면 안 됨
- skill frontmatter: Claude Code skill은 allowed-tools · hooks · context: fork · paths로 하니스 동작을 바꿈. MCP로 배달된 skill은 이 필드를 무시하므로 로컬 · plugin skill에서만 통함(이식성과 부딪힘)
- 반대 방향: Claude Code channels는 외부 이벤트(CI 결과 · 채팅)를 돌고 있는 세션 안으로 밀어 넣음(리서치 프리뷰)

## 하니스별 개방도

하니스별로 열어 둔 연동 지점(analysis-docs §8 요약). ─ 는 "지원 안 함"이 아니라 "확인한 문서에 없음". Antigravity 승인 개입, OpenClaw 훅 목록, Grok Build UI 삽입은 확인하지 못함

| 하니스 | 훅 이벤트 | 승인 개입 | 압축 개입 | UI 삽입 | MCP UI 렌더 | 내장 기능 교체 |
|---|---|---|---|---|---|---|
| opencode | 서버 part 훅 다수(prompt · context · compaction · title · http) | assert · reply · evaluate 훅 · 세션 규칙 교체 | 압축 대행 | 패널 · 슬롯 4곳 · 설정 화면 · 명령 + TUI | ─ | ─ |
| Codex | 14종 + mcp_tool 타입 + async | PermissionRequest로 허용 · 거부 | 압축 전후만(PreCompact · PostCompact) | plugin에 브라우저 확장 · MCP UI | ChatGPT · 데스크톱 ○, CLI × | ─ |
| Antigravity | 6종, 훅에서 내장 도구 호출 | ─ | ─ | MCP Apps 4표면 + 패널 토글 | ○ 가장 넓음 | file 진입점이 뷰어 교체 |
| Claude Code | 다수 + skill hooks 필드 + Elicitation 훅 | _meta로 프롬프트 강제, allowed-tools 사전 승인 | ─(공개 API 없음) | mod 페인 · 밴드 · 상태줄 + userConfig | 인식만, 그리지 않음 | ─ |
| Pi | 확장 API 하나로 통합 | ─ | ─ | 푸터 · 헤더 · 위젯 · 오버레이 | ─ | MCP · codemode · tool_search까지 |

## 근거와 주의

- 공식 문서는 analysis-docs가 2026-12-02에 직접 받았습니다(Claude Code, Codex, Antigravity, opencode, modelcontextprotocol.io). 비공개 소스 하니스의 내부 구현은 쓰지 않았습니다.
- claude-hud는 ARCHITECTURE.md와 매니페스트까지 읽었고 실행은 하지 않았습니다. 상태줄이 실제로 어떻게 그려지는지는 확인하지 않았습니다.
- Hermes required_environment_variables와 Pi 내장 교체는 analysis-docs가 신뢰도 "중간"으로 표시했습니다.
- MCP 확장 지원 매트릭스(modelcontextprotocol.io/extensions/client-matrix)는 커뮤니티가 관리합니다. Antigravity가 빠져 있으니 빈칸을 미지원으로 읽으면 안 됩니다.
- 스타는 2026-12-02 한 시점의 값입니다.
- 의존 MCP가 없어 skill이 깨진 공개 이슈 조사는 사용자가 보류했습니다.

## 변경 이력

- 2026-12-02: 문서 작성. analysis-docs 답으로 연동 사례 16건(20건 중 스타 1,000 미만 커뮤니티 4건 제외), 패턴 5종, 하니스별 개방도를 정리
