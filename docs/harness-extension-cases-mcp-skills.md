# 하니스 확장 활용 사례: MCP · Skills · 명령 · plugin

MCP, Skills, 커스텀 명령, plugin을 써서 사용자가 실제로 만든 사례입니다. 2026-12-02 사용자 요청으로 analysis-docs 세션에 물었습니다(사용자가 MCP · Skills는 analysis-docs에 물어도 된다고 허락함). 나머지 확장 지점의 사례는 harness-extension-cases.md에 있습니다. 보드: https://claude.ai/artifact/VZcXKuLeQ6Q92brM5tpVmW 의 "MCP · Skills · 명령 · plugin 활용 사례" 섹션.

원문은 analysis-docs 저장소 agent-modules/하니스_확장_실제사례.md(347줄, 사례 25건 · 복합 사례 9건, 사례마다 URL · 날짜 · 근거 수준 · 확신도)입니다. 받을 때 그쪽은 아직 커밋 전이었습니다. 원문이 길어(300줄 넘음) 이 문서에는 옮기지 않고, 고른 사례와 해석만 적습니다.

## 보드에 실은 사례 (인기 순)

harness-extension-cases.md와 같은 기준입니다. 2026-12-02 두 번 다시 골랐습니다. 먼저 사용자 요청("github star가 적은것은 제외해. 최대한 인기를 얻는 사례들을 우선 적용해")으로 스타 1,000 미만 커뮤니티 저장소를 뺐고, 이어서 사용자 요청("Sns를 통해 입소문을 탄 인기있는 것들 포함", "MCP, skill, AGENTS.md(CLAUDE.md, SOUL.md, MEMORY.md 등), hook/plugin/extension 등 포함해서 폭넓게 검토해")으로 ai-wiki 요청 38의 인기 · 화제 사례를 더해 확장 지점마다 인기 순으로 다시 짰습니다. 인기 근거는 GitHub 스타(2026-12-02 `gh api`, 누적값)와 HN 점수(Algolia)입니다. X · Reddit · YouTube 수치는 ai-wiki도 직접 확인하지 못해 넣지 않았습니다. 1,000스타 미만은 HN 반응이 클 때만 남겼습니다. 공식 예제 · 번들은 본 저장소 스타에 "(공식)"을 붙였습니다. 구독 인증을 API로 중계하는 프록시는 스타가 높아도(CLIProxyAPI ★60k 등) 약관 위험이라 뺐습니다. 요청 38 원문과 사건 · 해석은 harness-extension-popular.md에 있습니다.

| 확장 지점 | 사례 | 하니스 | 무엇을 해결했나 | 어떻게 | 인기 | 근거 |
|---|---|---|---|---|---|---|
| MCP | context7 | CC · Cursor 외 | 학습 뒤 바뀐 라이브러리 API를 최신 문서로 | 문서 조각을 찾아 넣는 MCP | ★66k | 문서 |
| MCP | Chrome DevTools MCP | CC · Codex · AG 외 | 에이전트가 만든 화면을 직접 디버깅 | 성능 트레이스 · 콘솔 · 네트워크 도구 | ★60k · HN 604 | 문서 |
| MCP | playwright-mcp | 여러 하니스 | 브라우저 조작 | 접근성 스냅샷 기반. 컨텍스트를 많이 먹는다는 반발 | ★40k | 문서 |
| MCP | blender-mcp | Claude 외 | 3D 저작 도구를 LLM이 조종 | Blender 애드온 + MCP 서버 | ★37k | 코드(메타) |
| MCP | Figma-Context-MCP | Cursor · CC | Figma 디자인을 코드로 | 레이아웃 데이터를 간추려 전달 | ★16k | 문서 |
| MCP | Stripe Toolshed | 자체 하니스(goose 포크) | 에이전트 수백 대에 사내 도구를 한 번에 | 중앙 MCP에 도구 약 500개, 에이전트마다 부분집합만 | 회사 1차 | 글 |
| MCP · Skills | agent-browser | 여러 하니스 | MCP 대신 CLI + skill로 브라우저 조작 | CLI가 자기 버전에 맞는 skill을 함께 줌 | ★55k | 문서 |
| MCP · Skills | playwright-skill | Claude Code | 같은 일을 skill로 해 컨텍스트 절약 | Playwright MCP를 skill + 스크립트로 대체 | ★3.3k · HN 189 | 문서 |
| Skills | superpowers | 10곳 이상 | TDD · 디버깅 같은 개발 방법론 배포 | skill 15개 + 하니스별 매니페스트 10종 | ★331k | 코드 |
| Skills | anthropics/skills | Claude Code(이후 개방 표준) | 문서 · 디자인 · 테스트 작업 표준 skill | docx · pdf · pptx · frontend-design · mcp-builder | ★203k · HN 816 | 코드 |
| Skills | openai/skills | Codex(공식 카탈로그) | 큐레이션 skill 39개 | playwright · sentry는 CLI 스크립트, figma · linear · notion은 MCP | ★29k · HN 304 | 코드 |
| Skills | humanizer | CC · Codex · Pi | AI 글투 제거 | Wikipedia "Signs of AI writing" 기준 | ★76k | 코드 |
| Skills | planning-with-files | Claude Code | 긴 작업에서 계획을 잃지 않음 | Manus 방식으로 계획을 파일에 기록 | ★28k | 문서 |
| Skills | godogen | CC · Codex · AG | Godot 게임을 처음부터 끝까지 | skill 2개 | ★7.5k · HN 337 | 코드 |
| Skills | 하니스 운전 skill | Hermes → CC · Codex · opencode 외 | 다른 하니스를 도구처럼 부림 | 번들 skill, 작성 규칙을 CI 테스트로 강제 | ★268k(공식) | 코드 |
| Skills | Record & Replay | Codex · ChatGPT | 시연으로 skill 만들기(경비 처리, 주차 예약) | 화면 시연 → skill 초안 | 공식 기능 | 문서 |
| 명령 | spec-kit | CC · Copilot · Gemini CLI 외 | 명세부터 쓰게 함 | /specify · /plan · /tasks · /implement | ★153k | 코드 |
| 명령 | Mem0 plugin | opencode | 기억을 명령 · 도구 · hook으로 | 명령 16 + MCP 도구 9 + hook | ★70k | 글 |
| 명령 | skill 명령 · quick command | Hermes | 설치한 skill이 곧 명령, LLM 없이 셸 실행 | skills 폴더 자동 등록 + quick command | ★268k(공식) | 문서 |
| plugin | claude-plugins-official | Claude Code | Anthropic 공식 마켓플레이스 | LSP · code-review · ralph-loop · frontend-design | ★49k | 코드 |
| plugin | wshobson/agents | 7곳 | 한 번 쓰고 7개 하니스용으로 생성 | 어댑터가 하니스별 산출물 생성 | ★43k | 코드 |
| plugin | codex-plugin-cc | Claude Code(OpenAI 공식) | Claude Code 안에서 Codex에 리뷰 · 작업 위임 | OpenAI가 만든 Claude Code 플러그인 | ★36k | 문서 |
| plugin | continual-learning | Grok Build(Cursor) | 대화에서 배운 것을 AGENTS.md에 자동 반영 | stop hook + skill + 서브에이전트 | ★21k(공식) | 코드 |
| plugin | 샘플 mod 3종 | Claude Code | 위험 명령 가로채기, 컨텍스트 예보 | mod가 툴콜을 붙잡아 진행 · 취소 UI | ★1.5k(공식) | 코드 |

1차 선별에서 빠진 사례(스타): grok-build-plugin 29, Oh My Cassette 218, opencode-cache-stats 28, pi-extensions(toolwatch) 27, dodo-agent-plugin 9, envsitter-guard 89, open-plan-annotator 100, godmode 35. 2차에서 인기 사례에 밀려 빠진 것: deja(1.7k), pi-skills(2.7k), superpowers의 plugin 행(Skills 행과 겹침). 넣지 않은 인기 MCP: GhidraMCP ★12k, unity-mcp ★16k, Windows-MCP ★12k, mobile-mcp ★11k, mcp-atlassian ★6.2k, ha-mcp ★8.2k(MCP 칸이 이미 6건이라 요청 38 원문에만 둠).

### 전제 변경 4건(analysis-docs가 1차 자료로 확인)

- Codex에 plugin 체계가 생김: skills · MCP · 브라우저 확장 · hooks를 묶고, ChatGPT와 같은 plugin 디렉터리를 씀(형식 이름 Agent Plugins). 커스텀 프롬프트가 폐기된 자리를 plugin이 메움
- Claude Code mod: plugin의 한 종류지만 핸들러가 하니스 안에서 함수로 돎. 패널 · 툴콜 행 · 스피너를 그리고, 툴콜을 붙잡아 묻고, 모델 턴 없는 /명령을 만듦. /diff도 mod. 샌드박스 밖이라 신뢰 경고
- Antigravity plugin은 다섯 가지를 묶음: Skills, MCP, 서브에이전트, Rules, 라이프사이클 hook
- Grok Build 공식 plugin 저장소(cursor/plugins)가 .cursor-plugin과 .claude-plugin 매니페스트를 함께 둠
→ plugin은 "skill · hook · MCP · 에이전트 · mod를 담는 포장지"로 보는 게 맞음(앞 분류표 plugin 행을 고침)

### 엮는 방식의 분업

- hook = 트리거, skill = 절차, 서브에이전트 = 격리된 실행, MCP = 외부 접근, plugin = 포장지. continual-learning이 가장 작게, wshobson/agents가 가장 크게 보여 줌

### analysis-docs의 해석

- "무엇을 넓혔나"보다 "무엇을 막았나"가 많음: blast-radius(샘플 mod), dcg, safety-net, tdd-guard. 확장이 안전장치 · 검토 지점을 만드는 데 많이 쓰임
- 두 번째 덩이는 컨텍스트 · 기억: claude-mem, continual-learning, planning-with-files, Mem0, 컨텍스트 가지치기. 기본 메모리가 부족하다는 신호
- 하니스끼리 서로를 소비함: Hermes가 다른 하니스를 운전, codex-plugin-cc로 Claude Code 안에서 Codex를 부름. 하니스를 바꾸는 대신 겹쳐 씀
- 크로스 하니스의 실제 비용은 skill 본문이 아니라 진입점: 마크다운은 그대로 옮겨지지만 hook · 명령 · 에이전트 정의는 하니스마다 다시 씀(superpowers, wshobson/agents)
- 배포 단위가 파일에서 마켓플레이스로: CC · Codex · Antigravity · Grok Build 모두 plugin install 이름@마켓플레이스

### MCP vs skill

- 컨텍스트 비용 때문에 MCP를 CLI + skill로 바꾸는 흐름: agent-browser, playwright-skill. Simon Willison은 skill 발표를 "MCP보다 더 큰 일일 수도"라고 평가(HN 738)

### 공백

- "팀 절차를 skill로 만들었다"는 회사 1차 기록은 못 찾음. 발표에서는 "공개 사례가 아직 드묾"이 정확

## 기존 표에 반영한 것

- MCP · Skills 표의 플러그인 호환 행: Codex "4형식" → "Agent Plugins · 4형식", Antigravity "sidecar" → "plugin 5요소".
- 내장 vs 확장 분류표의 plugin · extension 행: "위 것을 묶은 패키지, 코드" → "skill · hook · MCP · 에이전트 · mod를 담은 포장지, 코드". analysis-docs가 "MCP / Skills / 명령 / plugin 네 칸으로 그리면 mod가 어디에도 들어가지 않는다"고 지적해서입니다. 대안으로 mod를 따로 한 칸 두는 방법도 있었지만, 문서상 mod도 plugin의 한 종류라 포장지 안의 구성요소로 넣었습니다.

## 변경 이력

- 2026-12-02: Skills 표에 openai/skills(Codex 공식 카탈로그 ★29k)를 더함. 스크립트 · MCP 세트 사례는 harness-skill-scripts-mcp.md
- 2026-12-02: ai-wiki 요청 38을 더해 인기 순으로 다시 짬(13건 → 23건: context7 · Chrome DevTools MCP · playwright-mcp · Figma MCP · agent-browser · playwright-skill · anthropics/skills · humanizer · planning-with-files · godogen · spec-kit · claude-plugins-official · codex-plugin-cc 추가)
- 2026-12-02: 사용자 요청으로 스타 1,000 미만 커뮤니티 사례를 빼고 인기 사례 위주로 다시 고름(16건 → 13건, blender-mcp · Mem0 추가, 스타 열 추가)
- 2026-12-02: 문서 작성. analysis-docs 답으로 사례 16건 선별, 전제 변경 4건, 해석 5가지, 공백을 정리하고 기존 표 두 칸을 고침
