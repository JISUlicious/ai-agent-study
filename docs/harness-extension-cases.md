# 하니스 확장 지점 활용 사례

확장 지점을 써서 기능을 넓히거나 사용자만의 use-case를 구현한 실제 사례입니다. 2026-12-02 사용자 요청("각 확장 지점/범주를 활용하여 기능을 확장하거나, 사용자만의 특별한 use-case를 구현한 사례를 조사해서 예시로 삼아보자")으로 조사했습니다. 결과는 화이트보드(https://claude.ai/artifact/VZcXKuLeQ6Q92brM5tpVmW)의 "확장 지점 활용 사례" 섹션에 그렸습니다.

## 조사 방법

- 지시 파일, 서브에이전트 정의, 권한 규칙, 스케줄, UI, 코드 확장 API, Hooks, 모델 · 프로바이더는 ai-wiki 요청 37로 물었습니다. 사실 확인은 ai-wiki에 묻는다는 규칙을 따랐고, 이번에는 커뮤니티 사례가 목적이라 웹 원문을 읽어도 된다고 했습니다.
- MCP, Skills, 커스텀 명령, plugin 사례는 사용자가 허락한 대로 analysis-docs 세션에 따로 물었고, harness-extension-cases-mcp-skills.md에 정리했습니다.
- 요청 기준: 평범한 설정 예시보다 사용자가 자기 문제를 풀려고 만든 사례를 우선하고, 커뮤니티 저장소를 공식 예제보다 앞에 둡니다. 출처 성격, 근거 수준, 확신도를 사례마다 적게 했습니다.
- ai-wiki는 대부분 저장소를 얕게 클론해 파일을 읽었고(실행 안 함), 일부는 글만 확인했습니다.

## 보드에 실은 사례 (인기 순)

2026-12-02 두 번 다시 골랐습니다. 먼저 사용자 요청("github star가 적은것은 제외해. 최대한 인기를 얻는 사례들을 우선 적용해")으로 스타 1,000 미만 커뮤니티 저장소를 뺐고, 이어서 사용자 요청("Sns를 통해 입소문을 탄 인기있는 것들 포함", "MCP, skill, AGENTS.md(CLAUDE.md, SOUL.md, MEMORY.md 등), hook/plugin/extension 등 포함해서 폭넓게 검토해")으로 ai-wiki 요청 38의 인기 · 화제 사례를 더해 확장 지점마다 인기 순으로 다시 짰습니다. 인기 근거는 GitHub 스타(2026-12-02 `gh api`, 누적값)와 HN 점수(Algolia)입니다. X · Reddit · YouTube 수치는 ai-wiki도 직접 확인하지 못해 넣지 않았습니다. 1,000스타 미만은 HN 반응이 클 때만 남겼습니다. 공식 예제 · 번들은 본 저장소 스타에 "(공식)"을 붙였습니다. 구독 인증을 API로 중계하는 프록시는 스타가 높아도(CLIProxyAPI ★60k 등) 약관 위험이라 뺐습니다. 요청 38 원문과 사건 · 해석은 harness-extension-popular.md에 있습니다.

| 확장 지점 | 사례 | 하니스 | 무엇을 해결했나 | 어떻게 | 인기 | 근거 |
|---|---|---|---|---|---|---|
| 지시 · 기억 파일 | andrej-karpathy-skills | Claude Code | Karpathy가 X에 쓴 "LLM 코딩 실수"를 원칙으로 | CLAUDE.md 한 파일(원칙 4개) | ★238k | 코드 |
| 지시 · 기억 파일 | claude-code-best-practice | Claude Code | CLAUDE.md · 설정 실천법 모음 | 템플릿과 예시 | ★70k | 문서 |
| 지시 · 기억 파일 | agents.md | 공용 | 하니스마다 다른 지시 파일을 하나의 표준으로 | AGENTS.md 사양 | ★26k · HN 837 | 문서 |
| 지시 · 기억 파일 | awesome-openclaw-agents | OpenClaw | 페르소나를 파일로 바꿔 끼움 | SOUL.md 197종(24개 분류) | ★4.1k | 문서 |
| 서브에이전트 | agency-agents | Codex · OpenClaw · Hermes 외 | 에이전트 정의 하나를 여러 하니스에 배포 | convert.sh가 TOML · 워크스페이스 · 라우터 플러그인 생성 | ★173k | 코드 |
| 서브에이전트 | oh-my-openagent | opencode | 오케스트레이터 아래 전문가 팀 | librarian · explore · Momus(계획 리뷰어) | ★71k | 코드 |
| 서브에이전트 | awesome-claude-code-subagents | Claude Code | 역할별 서브에이전트를 골라 씀 | 서브에이전트 정의 100여 개 | ★27k | 문서 |
| 서브에이전트 | pi-subagents | Pi | 코어에 없는 서브에이전트 추가 | Codex · CC CLI를 하위 에이전트로, Watchdog 리뷰 | ★4.3k | 코드 |
| 권한 규칙 | Trail of Bits config | Claude Code | 사내 기본값으로 파괴 명령 · 비밀 파일 차단 | deny 31개: rm -rf, push --force, ~/.ssh | ★2.2k | 코드 |
| 권한 규칙 | OWID rules | Codex | 읽기 전용 DB 조회만 승인 없이 | prefix_rule + match · not_match로 규칙 테스트 | ★1.6k(프로젝트) | 코드 |
| 권한 규칙 | fence | Claude Code 등 | 컨테이너 없이 네트워크 · 파일 접근을 가둠 | CLI 샌드박스 | ★1k · HN 78 | 문서 |
| 권한 규칙 | permission-gate 예제 | Pi | 코어에 없는 권한 게이트 | tool_call 이벤트로 막는 공식 예제 | ★125k(공식) | 코드 |
| 스케줄 | Ralph 루프(ralph-loop) | Claude Code | PRD를 끝까지 반복 실행 | bash while 루프 → Anthropic 공식 플러그인 /ralph-loop | 언론 보도 · ★49k(공식 마켓) | 코드 |
| 스케줄 | snarktank/ralph | Claude Code · Amp | Ralph 파생: PRD 항목을 끝까지 처리 | prompt.md + 루프 | ★22k | 문서 |
| 스케줄 | continuous-claude | Claude Code | 자는 동안 PR 단위로 작업 | 루프 → PR → 체크 → merge | HN 170 · ★1.4k | 문서 |
| 스케줄 | Automation Blueprints | Hermes | 야간 백로그 트리아지, 의존성 감사 | frontmatter에 schedule이 있는 skill | ★268k(공식) | 문서 |
| UI | caveman | CC 외 30곳 이상 | "원시인 말투" 출력으로 토큰 절약 | 출력 스타일 skill · plugin, 하니스별 매니페스트 | ★124k · HN 904 | 코드 |
| UI | ccusage | CC + Codex | 상태줄에 비용 · 5시간 블록 잔여 | CC statusLine, Codex MCP status_line_provider | ★20k | 코드 |
| UI | ccstatusline | Claude Code | 모델 · 컨텍스트 · git · 사용량 위젯 | stdin JSON을 읽어 그리는 상태줄 | ★14k | 코드 |
| UI | peon-ping | CC(다른 하니스는 어댑터) | 입력 대기 · 완료를 게임 음성으로 알림 | Stop · Notification hook + 오버레이 | ★5.1k | 코드 |
| 코드 확장 | claude-mem | CC · Codex · Grok · OpenClaw · Hermes · Pi · opencode | 세션이 바뀌어도 작업 기억 유지 | 세션 hook이 기록 · 압축해 다음 세션에 넣음, 매니페스트 7종 | ★121k | 코드 |
| 코드 확장 | Graft(Trail) | CC · Codex · Pi | 코드 그래프 컨텍스트 주입, 편집 영향 범위 표시 | 프롬프트마다 hook으로 주입 | ★12k | 문서 |
| 코드 확장 | lossless-claw | OpenClaw | 압축된 이력을 다시 검색 · 펼침 | registerContextEngine + lcm_grep 도구 | ★4.9k | 코드 |
| 코드 확장 | dynamic-context-pruning | opencode | 대화 컨텍스트를 동적으로 잘라 토큰 절약 | messages.transform 훅 + compress 도구 | ★4.6k | 코드 |
| Hooks | dcg | 7곳 이상 | 파괴적 셸 · git · 인프라 명령 차단 | 바이너리 하나를 각 하니스 hook으로 설치 | ★6.4k | 코드 |
| Hooks | tdd-guard | CC · Codex | 실패하는 테스트 없이 구현하면 막음 | PreToolUse hook + 검증 모델 | ★2.4k | 코드 |
| Hooks | Trail of Bits hook | Claude Code | pnpm 프로젝트의 npm, main 직접 push 차단 | PreToolUse 스크립트가 exit 2로 막음 | ★2.2k | 코드 |
| Hooks | claude-code-safety-net | CC 외 14곳 | 홈 디렉터리 삭제 사고 다음 날 공개된 가드 | PreToolUse로 파괴적 git · rm 차단 | ★2.1k · HN 61 | 문서 |
| 모델 | claude-code-router | Claude Code | 비용 1/10, 계정 없이 사용 | BASE_URL 프록시, 역할별 라우팅 | ★38k | 코드 |
| 모델 | workweave/router | CC · Codex · Cursor | 프롬프트마다 모델을 골라 비용 절감 | 엔드포인트만 바꾸는 라우터 | ★5.7k · HN 216 | 문서 |
| 모델 | claude-code-proxy | Claude Code | Gemini · OpenAI 모델로 Claude Code 사용 | LiteLLM 기반 프록시 | ★3.8k | 문서 |
| 모델 | deepclaude | Claude Code | DeepSeek · OpenRouter로 교체(17배 저렴 주장) | Anthropic 호환 백엔드 전환 | ★2.3k · HN 678 | 문서 |

1차 선별에서 빠진 사례(스타): agentsync 84, gemini-superpowers-antigravity 860, famous-souls 1, Altinn 170, pi-permission-system 177, opencode-scheduler 521, nightshift 0, pi-powerline-footer 483, hermes-skins 637, cache-tax 479, hermes-proactive-radar 27, opencode-notifier 868, hellogrok 34, claude-code-damage-control 478. 2차에서 인기 사례에 밀려 빠진 것: OpenClaw 아침 브리핑 runbook(1.1k, 화제 근거 없음), token-weather(공식 샘플 mod, UI 칸), Pi 공식 예제의 코드 확장 행(권한 행의 permission-gate로만 남김).

### 여러 확장 지점을 엮은 사례

- claude-mem: 세션 hook + 압축 + plugin. 매니페스트 7종으로 CC · Codex · Grok · OpenClaw · Hermes · Pi · opencode에 배포
- Ralph 루프: 반복 실행 아이디어가 bash 루프 → 커뮤니티 저장소 → Anthropic 공식 플러그인(명령 + Stop hook)으로 올라감
- caveman: 출력 스타일 skill + plugin. .claude-plugin · .codex-plugin · .cursor-plugin · gemini-extension을 함께 둠
- Trail of Bits(CC): 권한 deny 규칙 + PreToolUse hook으로 이중 방어
- oh-my-openagent(opencode): 서브에이전트 팀 + 파일을 읽을 때 위쪽 폴더의 AGENTS.md를 hook으로 넣음
- agency-agents: 정의 하나에서 Codex TOML, OpenClaw 지시 파일 워크스페이스, Hermes 라우터 플러그인을 만듦

### 사례에서 보이는 패턴

- 코어에 없는 기능을 확장으로 채움: Pi의 서브에이전트(pi-subagents) · 권한 게이트(공식 예제)
- 하니스를 가로지르는 도구가 인기: agency-agents, claude-mem, caveman, dcg, ccusage. 같은 기능을 하니스마다 다른 확장 지점에 맞춰 설치
- "내장" 기능도 갈아끼움: 기억 · context(claude-mem, lossless-claw, dynamic-context-pruning), 모델 라우팅(claude-code-router, workweave/router)

### 주의

- 우회 경로: opencode tool.execute.before는 서브에이전트(task) 호출을 못 잡음(이슈 #5894). CC Read deny는 Bash cat으로 우회될 수 있음
- 인기 사례 대부분이 Claude Code 중심. Grok Build · Hermes는 화제 사례 없음, Antigravity는 공용 skill이나 사고로만 등장
- 에이전트가 기억 파일을 스스로 고치는 방식은 화제 근거를 못 찾음("Self-Improving Claude.md" HN 2점)

## ai-wiki 요청 37 원문

아래는 ai-wiki 답 본문입니다. 원본은 ai-wiki 세션 scratchpad에 있어 지워질 수 있어 그대로 옮겼습니다(제목 수준만 한 단계 내림).

### 표기
- **출처 성격**
  - 공식: 공식 예제·문서
  - 커뮤니티: 커뮤니티 저장소
  - 글: 블로그·글
- **근거 수준**
  - 코드 확인: `git clone --depth 1` 또는 `gh api`로 저장소 파일을 직접 읽었다. 실행은 하지 않았다.
  - 문서: 공식 문서나 README로 확인했다.
  - 글만: 글 본문으로만 확인했다.
- **날짜**
  - 커밋: 마지막 커밋일
  - 게시: 글을 올린 날
  - 수집: 위키에 수집한 날
- **복합**: 확장 지점 두 개 이상을 엮은 사례다. 맨 아래에 따로 모았다.
- **조사 범위**: MCP, Skills, 커스텀 명령, plugin 배포 사례는 제외했다.
- **저장소 위치**: 클론한 저장소는 `scratchpad/req37/` 아래에 있다.

### 1. 지시 파일

| 하니스 | 무엇을 해결했나 | 어떻게 | 출처 | URL | 날짜 | 근거 | 확신 |
|---|---|---|---|---|---|---|---|
| 공용(CC·Codex·Gemini/AG·opencode·Copilot) | 하니스마다 지시 파일이 따로 놀아 내용이 어긋난다 | `.agents/agentsync.toml`에 하니스별 대상을 적는다. AGENTS.md 하나를 CLAUDE.md, `.codex/AGENTS.md`, GEMINI.md로 symlink한다. skills와 MCP 설정까지 생성한다 | 커뮤니티 (Rust CLI) | https://github.com/dallay/agentsync | 커밋 2026-11-29 | 코드 확인 | 강 |
| 공용 | 리팩터 뒤 CLAUDE.md만 고쳐져서 Claude와 Codex가 서로 다른 지시를 따랐다 | 실제 파일은 AGENTS.md 하나만 두고 나머지는 symlink한다. CLAUDE.md는 AGENTS.md를 import하는 얇은 파일로 둔다 | 커뮤니티 + 글 | https://github.com/snapsynapse/agentlink · https://dev.to/snapsynapse/one-agentsmd-every-tool-how-i-stopped-copy-pasting-claudemd-everywhere-8d3 | 커밋 2026-11-30, 글 날짜 확인 안 됨 | 글만 | 중 |
| OpenClaw | 파일만 바꿔 끼워 에이전트 페르소나를 바꾼다 | `souls/<이름>/SOUL.md` 11종을 워크스페이스에 복사한 뒤 재시작한다 | 커뮤니티 | https://github.com/goncaloreis/famous-souls | 커밋 2026-04-20 | 코드 확인 | 강 |
| Antigravity | AI가 계획 없이 바로 코딩하는 것을 막는다 ("plan gate") | Always-On 규칙 `.agent/rules/superpowers.md`가 구현을 금지한다. 브레인스토밍, 계획, 사용자 승인을 거친 뒤 `/superpowers-execute-plan`으로만 구현한다. 검증 명령과 리뷰가 필수다. obra/superpowers를 이식했다 | 커뮤니티 | https://github.com/anthonylee991/gemini-superpowers-antigravity | 커밋 2026-01-18 | 코드 확인 | 강 |
| Antigravity | 세션 사이에 맥락이 사라진다 | 규칙이 `memory-bank/` 아래 파일 6개를 매 세션 읽게 한다. 에이전트가 "update memory bank"로 직접 갱신한다. README는 공식 규칙 경로가 아닌 `.antigravityrules`를 안내한다 | 커뮤니티 (README만) | https://github.com/prosman/antigravity-memory-bank | 커밋 2026-05-19 | 문서 | 중 |
| Claude Code | 대화에서 배운 규칙과 함정을 CLAUDE.md에 쌓는다 | `update-claudemd.md` 프롬프트로 git log/diff에서 배운 점을 뽑는다. CLAUDE.md를 300줄 이하로 유지하며 갱신하고, 오래된 내용은 정리한다 | 커뮤니티 (gist) | https://gist.github.com/SilenNaihin/916e4f2cbcd96f487b2845edaed469a3 | gist 수정 2026-02-06 | 코드 확인 | 중 |

### 2. 커스텀 서브에이전트

| 하니스 | 무엇을 해결했나 | 어떻게 | 출처 | URL | 날짜 | 근거 | 확신 |
|---|---|---|---|---|---|---|---|
| Pi | 코어에 없는 서브에이전트를 추가한다. 리뷰, 정찰, 구현을 분업하고 다른 하니스를 하위 에이전트로 부른다 | `pi install npm:pi-subagents`로 설치한다. 정의는 frontmatter가 있는 `agents/*.md`다. `runner.type: external-cli`로 Codex와 Claude Code CLI를 서브에이전트로 돌린다. 루프는 clarify→scout→worker→reviewers이고, 적대적 리뷰어 "Watchdog"이 있다 | 커뮤니티 (★약 4.3k) | https://github.com/nicobailon/pi-subagents | 커밋 2026-11-28 | 코드 확인 | 강 |
| opencode | 오케스트레이터(Sisyphus) 아래에 전문가 팀을 둔다 | `src/agents/`에 librarian, explore, metis, Momus(계획 리뷰어, `.omo/plans/*.md`만 검토)가 있다. 모델별 프롬프트 변형(GPT/Kimi/Opus)을 둔다 | 커뮤니티 (oh-my-opencode에서 oh-my-openagent로 이름 변경, ★약 71k) | https://github.com/code-yeongyu/oh-my-openagent | 커밋 2026-12-02 | 코드 확인 | 강 |
| Codex·OpenClaw·Hermes 외 15개 이상 | 전문가 에이전트 정의 하나를 여러 하니스에 배포한다 | `convert.sh --tool codex`가 `~/.codex/agents/<slug>.toml`을 만든다. OpenClaw용은 SOUL·AGENTS·IDENTITY 워크스페이스를 만든다. Hermes용은 282개를 라우터 플러그인으로 묶고, `agency_agents_search/load/delegate` 도구로 필요할 때만 불러온다 | 커뮤니티 (★약 172k) | https://github.com/msitarzewski/agency-agents | 커밋 2026-11-08 | 코드 확인 | 강 |
| Hermes | 스펙 기반 3역할 개발팀 | 역할마다 `profiles/{morfeo,supervisor,implementer}/SOUL.md`를 둔다. Supervisor가 작업 계약(Objective Contract)을 쪼개 병렬 Implementer에게 git worktree로 맡기고 리뷰한다. hook은 비밀정보와 파괴적 작업만 막는다 | 커뮤니티 | https://github.com/DarkArty07/Aether-Agents | 커밋 2026-10-03 | 코드 확인 | 강 |
| Claude Code | 메인 컨텍스트를 지키면서 비판과 검증을 분리한다 | 플러그인 `agents/*.md`에 critic, risk-assessor, validator, security-auditor, librarian이 있다. librarian이 파일을 대신 읽고 요약만 돌려준다. "ultrawork" 키워드로 병렬 실행한다 | 커뮤니티 (위키 원문: `sources/oh-my-claude-ultrawork-2026.md`) | https://github.com/TechDufus/oh-my-claude | 커밋 2026-07-13 | 코드 확인 | 강 |
| Grok Build | 내장 서브에이전트를 바꾸거나 추가하고, 말투(persona)를 따로 둔다 | 에이전트는 `.grok/agents/`, persona는 `.grok/personas/*.toml`에 둔다. 관리는 `/agents`와 `/personas`로 한다 | 공식 문서 | https://docs.grok.com/build/features/subagents | 날짜 확인 안 됨 | 문서 | 약 (사용자 사례 없음) |

### 3. 권한 규칙

| 하니스 | 무엇을 해결했나 | 어떻게 | 출처 | URL | 날짜 | 근거 | 확신 |
|---|---|---|---|---|---|---|---|
| Claude Code | 보안 회사(Trail of Bits)가 사내 기본값으로 파괴적 명령과 비밀 파일 접근을 막는다 | `settings.json`에 deny 규칙 31개를 둔다: `Bash(rm -rf *)`, `Bash(git push --force*)`, `Read(~/.ssh/**)`, `Read(~/.aws/**)`, `Edit(~/.zshrc)` 등 | 커뮤니티 (회사 공개 설정) | https://github.com/trailofbits/claude-code-config | 커밋 2026-08-24 | 코드 확인 | 강 |
| Codex | 팀 저장소에 읽기 전용 명령 허용 목록을 공유 프리셋으로 둔다 | `.codex/rules/default.rules`에서 cat, rg, `git diff/status/log`, `gh pr view`에 `prefix_rule(..., decision="allow")`를 준다 | 커뮤니티 (Altinn, 노르웨이 공공 플랫폼) | https://github.com/Altinn/altinn-studio/blob/main/.codex/rules/default.rules | 파일 커밋 2026-02-16 | 코드 확인 | 강 |
| Codex | 저장소 전용 읽기 전용 DB 조회 명령만 승인 없이 실행한다 | `prefix_rule(pattern=["yarn","query"], allow, justification=…)`. 규칙 안의 `match`/`not_match`로 규칙 자체를 검증한다(`yarn createDbMigration`은 제외) | 커뮤니티 (Our World in Data) | https://github.com/owid/owid-grapher/blob/master/.codex/rules/default.rules | 파일 커밋 2026-05-04 | 코드 확인 | 강 |
| OpenClaw | 개발 머신과 운영 서버에 서로 다른 실행 승인 정책을 쓴다 | `~/.openclaw/exec-approvals.json`. 개발 머신은 allowlist + on-miss, 운영 서버는 allowlist + always. `/approve allow-always`로 목록을 늘린다 | 글 (dev.to) | https://dev.to/hex_agent/openclaw-exec-approvals-controlling-what-your-ai-agent-can-run-32fn | 게시 4월 7일(연도 표기 없음, 2026 추정) | 글만 | 중 |
| Pi | 코어에 권한 시스템이 없어서 opencode식 allow/deny/ask를 옮겨 온다 | `pi.on("tool_call")`에서 도구, bash, MCP 호출을 판정한다. 에이전트 md frontmatter에 `permission:`과 경로 규칙을 두고, 마지막으로 맞는 규칙을 적용한다 | 커뮤니티 | https://github.com/MasuRii/pi-permission-system | 커밋 2026-07-03 | 코드 확인 | 강 |

### 4. 스케줄 · 자동화

| 하니스 | 무엇을 해결했나 | 어떻게 | 출처 | URL | 날짜 | 근거 | 확신 |
|---|---|---|---|---|---|---|---|
| opencode | opencode를 닫아도 정기 작업이 돈다. 예: 매일 9시 중고 매물 검색 후 Telegram 전송, 사이트 다운 감시 | 플러그인 `tool()`로 스케줄 도구를 등록한다. 작업은 launchd/systemd/schtasks/cron에 `opencode run`으로 건다. 작업 폴더별로 범위를 나누고, 실행이 겹치지 않게 막고, 시간 제한을 둔다 | 커뮤니티 (★521) | https://github.com/different-ai/opencode-scheduler | 커밋 2026-02-23 | 코드 확인 | 강 |
| OpenClaw | 아침 브리핑(날씨, 24시간 일정, 밀린 작업)을 채널로 보낸다 | `openclaw cron add --cron "30 7 * * *" --timezone … --session isolated --message …`로 등록하고 `cron run <id> --wait`로 시험한다 | 커뮤니티 (비공식 runbook, ★1.1k) | https://github.com/digitalknk/openclaw-runbook (`showcases/daily-brief.md`) | 커밋 2026-05-26 | 코드 확인(문서·명령) | 강 |
| Claude Code | 밤사이 코드베이스를 개선한다: 의존성 PR, 보안·죽은 코드 감사, 라벨 붙은 이슈 해결 | 플러그인 명령 `/nightshift:setup-project`가 GitHub Actions 워크플로 `nightshift-*.yml` 6개를 설치한다. 모두 `claude-code-action`을 쓰고 cron은 03:00 UTC다 | 커뮤니티 (★0) | https://github.com/klefix/nightshift | 커밋 2026-03-18 | 코드 확인 | 중 (실사용 규모 불명) |
| Codex | 매일 이슈 분류, 주간 아키텍처 드리프트 리뷰, 빌드 실패 시 수정 제안 | `openai/codex-action@v1`를 cron `0 21 * * *`로 돌린다. `codex exec --output-schema`로 구조화된 요약을 만들고, `workflow_run`으로 실패 시 댓글을 단다 | 글 (Daniel Vaughan) | https://codex.danielvaughan.com/2026/07/19/codex-automations-lightweight-ci-scheduled-agents-codex-exec-github-actions/ | 게시 2026-07-19 | 글만 | 중 |
| Antigravity | 평일 08:00 lockfile CVE 점검 후 요약 PR, 월요일 트리아지 브리프 | `/schedule` cron 타이머가 대화 범위에서 에이전트를 깨운다. 세션이 끝나도 계속 돌리려면 sidecar나 `/automation`(App 전용)을 써야 한다 | 글 (출처 불명 튜토리얼) + 공식 문서 | https://neurals.ca/tech/gemini/antigravity/schedule-command/ · https://antigravity.google/docs/commands/schedule/ | 날짜 확인 안 됨 | 글만 | 약 |
| Hermes | 공식 Automation Blueprints: 야간 백로그 트리아지, 의존성 보안 감사, Stripe 감시, AI 뉴스 다이제스트 | frontmatter에 `metadata.hermes.blueprint.schedule`이 있는 스킬 | 공식 (위키 원문: `sources/hermes-automation-blueprints-doc.md`) | https://github.com/NousResearch/hermes-agent/blob/main/website/docs/guides/automation-blueprints.md | 날짜 확인 안 됨 | 문서 | 중 |

### 5. UI 커스터마이징

| 하니스 | 무엇을 해결했나 | 어떻게 | 출처 | URL | 날짜 | 근거 | 확신 |
|---|---|---|---|---|---|---|---|
| Claude Code + Codex | 상태줄에 세션·당일 비용, 5시간 블록 잔여, 소진 속도를 보여 준다 | CC: `statusLine.command = "bun x ccusage statusline"`. Codex(0.171+, 실험 기능): `[tui] status_line_provider`가 ccusage MCP 서버의 `ccusage_codex_statusline` 도구를 가리킨다 | 커뮤니티 (★19.7k) | https://github.com/ccusage/ccusage (`docs/guide/statusline.md`) | 커밋 2026-12-02 | 코드 확인(문서) | 강 |
| Claude Code | 위젯형 파워라인 상태줄: 모델, 컨텍스트, git, 사용량, 테마 | stdin으로 받은 JSON에서 `transcript_path`와 `context_window`를 읽는다. 사용량 이력을 미리 가져오고, TUI 설정기가 있다 | 커뮤니티 (★13.7k) | https://github.com/sirmalloc/ccstatusline | 커밋 2026-11-30 | 코드 확인 | 강 |
| Pi | 파워라인 footer(비용을 원화 등으로 환산), 웰컴 오버레이, AI가 만든 테마 로딩 문구(`/vibe star trek`) | `pi.on("session_start"/"tool_result"/"model_select")`로 정보를 모으고, `ctx.ui.setFooter`, `setWidget`, `setStatus`로 그린다 | 커뮤니티 (★483) | https://github.com/nicobailon/pi-powerline-footer | 커밋 2026-10-29 | 코드 확인 | 강 |
| Hermes | 스킨 15종 이상(Pirate, Catppuccin, Vault-Tec, Lain 등)과 검증·스크린샷 스크립트 | `~/.hermes/skins/<name>.yaml`의 `colors.*`에 색을 정하고, 빠진 키는 기본값을 따른다. `/skin <name>`으로 바꾼다 | 커뮤니티 (★637) | https://github.com/joeynyc/hermes-skins | 커밋 2026-10-22 | 코드 확인 | 강 |
| opencode | 컨텍스트 가지치기 상태를 TUI 패널로 본다 | `tui.tsx`가 `/dcp` 명령과 `openPanelModal`을 등록한다. 서버 플러그인과 한 모듈이다 | 커뮤니티 (★4.5k) | https://github.com/Tarquinen/opencode-dynamic-context-pruning | 커밋 2026-11-16 | 코드 확인 | 중 (UI는 부가 기능) |
| Claude Code | "Token weather": 컨텍스트 사용량을 프롬프트 위에 한 줄 예보로 보여 준다 | Mods의 `turn.complete` 이벤트에서 값을 `$.state`에 저장하고 `ui.render`로 그린다 | 공식 예제 (위키 원문: `sources/claude-code-mods-gallery-2026.md`) | https://claude.dev/mods/ | 수집 2026-10-02 | 문서 | 중 |

### 6. 코드 확장 API

| 하니스 | 무엇을 해결했나 | 어떻게 | 출처 | URL | 날짜 | 근거 | 확신 |
|---|---|---|---|---|---|---|---|
| Claude Code | 쉬는 동안 프롬프트 캐시를 데워 둔다. 캐시가 식은 뒤 첫 요청은 예상 비용을 보여 주고 한 번 막는다 | Mods `register.ts`에서 `session.start`, `prompt.submit`, `turn.complete`, `ui.render`, `/keepwarm` 명령을 쓴다. 캐시는 `$.model.fork({prompt: PING})`로 데운다 | 커뮤니티 | https://github.com/karanb192/cache-tax | 커밋 2026-12-01 | 코드 확인 | 강 |
| Claude Code | 컨텍스트, 비용, 권한 확인, 서브에이전트를 실시간 대시보드로 보여 준다 | `session.usage`, `session.measure`, `turn.step` 이벤트와 `ui.open`, `ui.status`를 쓴다 | 커뮤니티 | https://github.com/scasella/claude-flightdeck | 커밋 2026-11-18 | 코드 확인(이벤트만 확인) | 중 |
| opencode | 대화 컨텍스트를 동적으로 잘라 토큰을 아낀다 | `experimental.chat.system/messages.transform` 훅, `compress` 도구, `config` 훅으로 권한 조정, TUI 모듈 | 커뮤니티 (★4.5k) | https://github.com/Tarquinen/opencode-dynamic-context-pruning | 커밋 2026-11-16 | 코드 확인 | 강 |
| Pi | 코어가 일부러 뺀 권한 게이트, plan mode, todo, 서브에이전트, 마이크로VM 샌드박스를 확장으로 붙인다 | `examples/extensions/` 79개: `permission-gate.ts`(`tool_call`을 막음), `plan-mode/`, `subagent/`, `gondolin/` | 공식 예제 (위키 원문: `sources/pi-codebase-study-2026-11-18.md`) | https://github.com/earendil-works/pi | 위키 코드 확인 2026-11-18 | 코드 확인 | 강 |
| Hermes | 에이전트를 능동형으로 바꾼다. 메일, 캘린더, GitHub를 지켜보다가 소유자에게 먼저 메시지를 보낸다 | Python `register(ctx)`. `ctx.llm.acomplete_structured`로 플러그인 전용 보조 모델 슬롯을 쓰고, 게이트웨이로 발신하며, FastAPI 대시보드가 있다 | 커뮤니티 (★27, 위키 원문: `sources/hermes-proactive-radar-codebase-study-2026-12-01.md`) | https://github.com/Naroh091/hermes-proactive-radar | 커밋 2026-11-17 | 코드 확인 | 강 |
| OpenClaw | 컨텍스트를 잃지 않고 관리한다(LCM). 압축된 이력을 다시 검색하고 펼칠 수 있다 | 매니페스트에 `kind: "context-engine"`을 선언한다. `api.registerContextEngine("lossless-claw")`로 엔진을, `lcm_grep`, `lcm_expand` 등을 도구로 등록하고, `/lcm` 명령과 Control UI 항목을 둔다 | 커뮤니티 (★4.9k, 공식 community 페이지 등재) | https://github.com/Martian-Engineering/lossless-claw | 커밋 2026-11-28 | 코드 확인 | 강 |
| OpenClaw | 에이전트의 trace, 비용, 오류를 Opik으로 내보낸다 | 플러그인 SDK (설명만 확인) | 벤더 (Comet) | https://github.com/comet-ml/opik-openclaw | 커밋 2026-11-23 | 글만 | 약 |

### 7. Hooks

| 하니스 | 무엇을 해결했나 | 어떻게 | 출처 | URL | 날짜 | 근거 | 확신 |
|---|---|---|---|---|---|---|---|
| 다수(CC·Codex·AG CLI·Grok·Hermes·opencode·Cursor) | 파괴적인 셸, git, 인프라 명령을 바이너리 하나로 여러 하니스에서 막는다 | Rust 바이너리 `dcg`를 각 하니스 hook으로 설치한다: `~/.codex/hooks.json`, `~/.gemini/config/hooks.json`, `~/.grok/hooks/*.json`, opencode용 `dcg-guard.js`. k8s, terraform, DB 팩 50개 이상. 어느 하니스인지는 환경변수로 판별한다 | 커뮤니티 (★6.4k) | https://github.com/Dicklesworthstone/destructive_command_guard | 커밋 2026-12-02 | 코드 확인 | 강 |
| CC·Codex(Copilot CLI) | TDD를 강제한다. 실패하는 테스트 없이 구현 코드를 쓰면 막는다 | PreToolUse hook이 편집을 가로채고, 테스트 결과와 대조하는 검증 모델이 판정한다 | 커뮤니티 (★2.4k) | https://github.com/nizos/tdd-guard | 커밋 2026-11-03 | 코드 확인(README·docs) | 강 |
| Claude Code | 프로젝트 관례를 강제한다. pnpm 프로젝트에서 npm 사용과 main 직접 push를 막는다 | `hooks/enforce-package-manager.sh`: `pnpm-lock.yaml`이 있는데 명령이 `npm`으로 시작하면 exit 2로 막는다 | 커뮤니티 (Trail of Bits) | https://github.com/trailofbits/claude-code-config | 커밋 2026-08-24 | 코드 확인 | 강 |
| opencode | 권한 요청, 작업 완료, 오류를 소리와 OS 알림으로 알린다. 터미널이 여럿이어도 알림이 겹치지 않는다 | 플러그인 `event`에서 `permission.asked`, `session.idle`, `session.error`를 받고 `permission.ask` 훅을 쓴다. 중복 claim 로직이 있다 | 커뮤니티 (★868) | https://github.com/mohak34/opencode-notifier | 커밋 2026-12-01 | 코드 확인 | 강 |
| Hermes | 모든 도구 호출을 감사 로그로 남기고, 민감 경로 쓰기를 막고, 서브에이전트 종료를 알린다 | config `shell_hooks`: `pre_tool_call`(ndjson 로그, `/.ssh/` 쓰기는 exit 1), `subagent_stop` | 글 (튜토리얼) | https://hermes-tutorials.dev/blog/hermes-shell-hooks-build-log/ | 게시 2026-07-10 | 글만 | 중 (설정 키가 공식과 다를 수 있음) |
| Claude Code | "Blast Radius": 위험 명령을 실행하기 전에 멈추고 영향받는 파일을 보여 준 뒤 진행할지 고르게 한다 | Mods `tool.call` 이벤트에서 `$.ui.open()`으로 창을 띄우고, 취소하면 `return { deny }`. 글은 안전망일 뿐이니 권한 규칙과 같이 쓰라고 한다 | 공식 블로그 (Addy Osmani, 위키 원문: `sources/getting-started-with-claude-code-mods-osmani-2026.md`) | https://claude.dev/blog/getting-started-with-claude-code-mods/ | 게시 2026-10-01 | 문서 | 강 |

### 8. 모델 · 프로바이더

| 하니스 | 무엇을 해결했나 | 어떻게 | 출처 | URL | 날짜 | 근거 | 확신 |
|---|---|---|---|---|---|---|---|
| Claude Code | Anthropic 계정 없이 Claude Code를 쓰고 비용을 1/10 아래로 낮춘다. 중국 본토 사용자가 동기다 | `ANTHROPIC_BASE_URL`을 Express 프록시로 돌리고 `/v1/messages` 형식으로 변환한다. 역할별로 라우팅한다: 기본 DeepSeek-V3, background는 로컬 Ollama, think는 R1, 32K를 넘으면 longContext 모델 | 커뮤니티 + 작성자 블로그 (★38k) | https://github.com/musistudio/claude-code-router | 커밋 2026-11-21 | 코드 확인 | 강 |
| Grok Build | Kimi, DeepSeek, GLM을 Grok Build에서 바꿔 쓴다. 도구 이름 불일치와 빈 `finish_reason` 같은 문제를 고친다 | Go 프록시가 실행 중에 `~/.grok/config.toml`의 `api_backend`와 `model`을 바꾸고, 멈추면 원래대로 돌린다. 응답 API 형식과 SSE를 변환한다 | 커뮤니티 (★34) | https://github.com/hellowind777/hellogrok | 커밋 2026-09-20 | 코드 확인(README·파일) | 중 |
| Codex | gpt-oss와 Qwen3-Coder를 로컬에서 돌려 코드 유출과 비용을 피하고, 클라우드와 로컬을 오간다 | `~/.codex/config.toml`에 `[model_providers]`로 ollama, lm_studio, mlx를 두고 `--profile`로 고른다 | 글 (dev.to) | https://dev.to/shashikant86/codex-cli-running-gpt-oss-and-local-coding-models-with-ollama-lm-studio-and-mlx-403g | 게시 2025-09-01 | 글만 | 중 |
| Hermes | 무거운 작업은 NVIDIA 호스팅 모델, 편집과 대량 분석은 로컬 Ollama로 나눈다. 호스팅 장애 때는 로컬로 넘어간다 | `provider: custom`, `base_url: http://localhost:11434/v1`. 작성자는 오래된 `base_url`이 설정을 조용히 덮어쓴다고 경고한다 | 글 (dev.to) | https://dev.to/avinash431/running-hermes-agent-with-nvidia-hosted-models-and-local-ollama-214j | 게시 5월 9일(연도 확인 안 됨) | 글만 | 중 |
| OpenClaw | 30분마다 도는 heartbeat를 로컬 모델로 보내 API 비용을 없앤다 | `heartbeat: { every: "30m", model: "ollama/llama3.2:3b" }`. 프로바이더 항목에 `contextWindow`와 `num_ctx`를 둔다. HEARTBEAT 기능은 현재 폐기되는 중이다(요청 36 참고) | 글 (제3자, 홍보 포함) | https://www.getopenclaw.ai/blog/openclaw-heartbeat-ollama-free | 게시 2026-03-17 | 글만 | 약~중 |

### 복합 사례 (확장 지점 여러 개를 엮은 것)

1. **oh-my-openagent (opencode)**
   - 엮은 확장 지점: 서브에이전트 + Hooks + 지시 파일
   - 서브에이전트 팀을 둔다.
   - 플러그인 hook `directory-agents-injector`가 `tool.execute.after`에서 읽은 파일 위쪽 폴더의 AGENTS.md를 찾아 넣는다. 모노레포의 폴더별 지시 파일을 hook으로 만든 셈이다.
   - 근거: 코드 확인
2. **Trail of Bits claude-code-config (Claude Code)**
   - 엮은 확장 지점: 권한 + Hooks
   - deny 규칙과 PreToolUse hook으로 이중 방어한다. hook은 정규식으로 `rm -rf` 변형을 잡고 main push를 막는다.
3. **disler/claude-code-damage-control (Claude Code)**
   - 엮은 확장 지점: 권한 + Hooks
   - `patterns.yaml`에 권한 계층(zeroAccess, readOnly, noDelete, ASK)을 정의하고, 실제 집행은 PreToolUse hook이 한다. 권한 체계를 hook으로 다시 만든 사례다.
   - URL: https://github.com/disler/claude-code-damage-control
   - 날짜: 커밋 2026-01-04
4. **pi-permission-system (Pi)**
   - 엮은 확장 지점: 권한 + 코드 확장 + 서브에이전트 frontmatter
   - 권한 규칙을 `tool_call` 확장으로 집행한다.
5. **pi-subagents (Pi)**
   - 엮은 확장 지점: 코드 확장 + 서브에이전트 + 다른 하니스 CLI
   - 확장 패키지, 에이전트 정의, 단축 명령(`/parallel-review`, `/review-loop`), Watchdog, 외부 CLI 러너를 묶었다.
6. **agency-agents**
   - 엮은 확장 지점: 서브에이전트 + 지시 파일 + 코드 확장
   - 정의 하나에서 Codex TOML, OpenClaw SOUL/AGENTS/IDENTITY, Hermes 라우터 플러그인을 만든다.
7. **Aether-Agents (Hermes)**
   - 엮은 확장 지점: 지시 파일 + 서브에이전트 + Hooks
   - 역할별 SOUL.md, profile 위임, 보호용 hook, worktree를 쓴다.
8. **Hermes Proactive Radar**
   - 엮은 확장 지점: 코드 확장 + 스케줄 + UI + 모델
   - 플러그인이 60초 ticker로 돌고, 반복 작업을 발견하면 `cron.create`로 등록을 제안한다. 등록 전에 소유자에게 묻는다.
   - 대시보드 패널이 있고, 플러그인 전용 보조 모델 슬롯을 쓴다.
9. **ccusage**
   - 엮은 확장 지점: UI × 하니스 2곳
   - CC 상태줄 스크립트와 Codex의 MCP 기반 statusline provider에 같은 집계를 붙인다.
10. **Simon Alford 알림 설정 (Codex + Claude Code)**
    - 엮은 확장 지점: Hooks + 권한 상태
    - Codex의 `notify`와 `tui.notifications`, CC의 `Stop`과 `PermissionRequest` hook으로 승인 대기를 iTerm2와 VS Code 알림으로 받는다.
    - URL: https://simonalford.substack.com/p/my-setup-for-claude-code-codex-notifications
    - 날짜: 게시 2026-03-04
    - 근거: 글만
11. **cache-tax (Claude Code)**
    - 엮은 확장 지점: 코드 확장 + 모델 호출 + UI
12. **nightshift (Claude Code)**
    - 엮은 확장 지점: 플러그인 명령 + GitHub Actions 스케줄
13. **gemini-superpowers-antigravity**
    - 엮은 확장 지점: 지시 파일 + workflows + skills
14. **opencode-openai-codex-auth (opencode)**
    - 엮은 확장 지점: 플러그인 + 프로바이더
    - ChatGPT 구독 OAuth로 Codex 모델을 쓴다.
    - URL: https://github.com/numman-ali/opencode-openai-codex-auth
    - 날짜: 커밋 2026-01-09
    - 근거: 코드 확인
    - 구독 인증 우회 성격이라 약관 문제가 있을 수 있다. 이는 조사자의 판단이다.

### 공백 · 주의

#### 사례를 못 찾은 곳
- **Grok Build**: `/loop`, 워크플로, UI, 코드 확장 사례가 없다. 서브에이전트는 공식 문서뿐이다. dcg가 Grok hook에 설치된다는 것만 코드로 확인했다.
- **Antigravity**: 커뮤니티 사례가 적고, 스케줄 사례는 출처가 약하다.
- **기타**: Codex 권한 프로필, opencode 권한 설정 자체, OpenClaw identity·테마, Pi `models.json`은 커뮤니티 사례를 찾지 못했다.

#### 우회 경로
- opencode `tool.execute.before`로 막아도 task 도구로 띄운 서브에이전트 호출은 잡지 못한다(이슈 #5894).
- Claude Code의 Read deny도 Bash `cat`은 막지 못한다는 지적이 여러 글에 있다. 그래서 sandbox나 hook을 같이 쓴다.

#### 열 수 없던 저장소
- mtskf/gemini-agent-configs: 404라서 제외했다.

## 변경 이력

- 2026-12-02: ai-wiki 요청 38(인기 · SNS 화제 사례)을 더해 확장 지점마다 인기 순으로 다시 짬(20건 → 32건, 인기 열에 ★ · HN). 원문은 harness-extension-popular.md
- 2026-12-02: 사용자 요청으로 스타 1,000 미만 커뮤니티 사례를 빼고 인기 사례 위주로 다시 고름(25건 → 20건, 스타 열 추가). 복합 사례 · 패턴 · 주의도 남은 사례로 고침
- 2026-12-02: MCP · Skills · plugin 사례는 harness-extension-cases-mcp-skills.md로 나눠 정리했다고 적음
- 2026-12-02: 문서 작성. ai-wiki 요청 37 답으로 확장 지점 8개의 사례 표(25건 선별), 복합 사례, 패턴 · 주의를 정리하고 원문을 옮김. MCP · Skills · plugin 사례는 analysis-docs 답 대기
