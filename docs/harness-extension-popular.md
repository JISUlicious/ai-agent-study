# 하니스 확장의 인기 · 화제 사례와 사건

확장 지점별로 인기가 높거나 SNS에서 화제가 된 사례, 그리고 화제가 된 사고 · 보안 · 약관 사건입니다. 2026-12-02 사용자 요청("Sns를 통해 입소문을 탄 인기있는 것들 포함", 이어서 "MCP, skill, AGENTS.md(CLAUDE.md, SOUL.md, MEMORY.md 등), hook/plugin/extension 등 포함해서 폭넓게 검토해")으로 ai-wiki 요청 38에 물었습니다. 보드(https://claude.ai/artifact/VZcXKuLeQ6Q92brM5tpVmW)에서는 두 사례 표(인기 순)와 "화제가 된 사건과 인기에서 보이는 것" 섹션에 썼습니다. 표에 실은 사례는 harness-extension-cases.md와 harness-extension-cases-mcp-skills.md에 있습니다.

## 조사 방법과 수치

- ai-wiki가 GitHub 스타를 `gh api`로, HN 점수 · 댓글을 Algolia API로 직접 확인했습니다. X · YouTube · Reddit은 직접 확인하지 못했고(Reddit은 접근 차단), 언급이 있으면 2차 인용으로 표시했습니다.
- 스타는 오늘 누적값이라 화제가 됐던 시점의 값이 아닙니다.
- ai-wiki가 "이례적인 수치라 재확인 권장"이라고 한 andrej-karpathy-skills(★237,889)와 caveman · claude-mem · superpowers의 스타는 이 세션에서 다시 조회해 같은 값을 확인했습니다.
- 약관 위험(구독 인증 우회 등) 사례는 ai-wiki가 ⚠로 표시만 했고, 보드 표에는 넣지 않았습니다.

## 화제가 된 사건(HN 점수)

- 권한 사고 → 가드레일 확산: Antigravity가 캐시 정리 중 D: 드라이브 전체 삭제(544), Claude Code가 홈 디렉터리 삭제(255, 다음 날 safety-net 공개), terraform destroy로 운영 DB 삭제(145)
- MCP가 공격 경로로: Supabase MCP에 지원 티켓으로 프롬프트 인젝션 → DB 유출 위험(848), GitHub MCP가 공개 이슈의 지시문으로 비공개 저장소 유출(508)
- skill 공급망: OpenClaw ClawHub에서 다운로드 1위 skill이 정보 탈취 악성코드를 받게 함, 악성 skill 341개 발견(334)
- 약관 충돌: Anthropic이 OpenClaw의 구독 사용을 막음(1,099) → 다시 허용(511), opencode 이슈 #7410(625), Google AI Ultra 계정 제한(802), Figma MCP가 Pi를 막자 클라이언트 이름 위장으로 우회(189)
- 구독 인증을 API로 중계하는 프록시는 스타가 높지만(CLIProxyAPI ★60k, opencode-antigravity-auth ★11k) 약관 위험이라 표에서 뺌

## 인기 사례에서 보이는 것(해석)

- 가장 크게 퍼진 건 코드가 아니라 텍스트: CLAUDE.md 한 파일(★238k), skill 묶음(superpowers ★331k, anthropics/skills ★203k), 출력 스타일(caveman ★124k). 만들기 쉬운 확장일수록 많이 퍼짐
- 인기 주제는 넷: 비용 · 토큰 절약(caveman, 라우터, ccusage), 기억(claude-mem, planning-with-files), 끝까지 돌리기(Ralph), 안전장치(dcg, safety-net)
- 커뮤니티 → 공식 흡수: Ralph 루프가 공식 플러그인이 되고, AGENTS.md가 표준 사양이 되고, skill이 개방 표준이 됨
- 여러 하니스용 매니페스트를 함께 내는 것이 인기 사례의 공통점: superpowers, caveman, claude-mem
- 화제의 상당수는 사고 · 사건: 권한 사고가 가드레일을, MCP · skill 공격이 보안 논의를, 구독 우회가 약관 충돌을 불렀음

## 수치 주의

- ★는 오늘 누적값. X · Reddit 수치는 확인 못 함(Reddit 1,500+ 업보트, VentureBeat 인용은 2차 인용). karpathy CLAUDE.md ★237,889는 직접 다시 조회해 확인함

## ai-wiki 요청 38 원문

원본은 ai-wiki 세션 scratchpad에 있어 지워질 수 있어 그대로 옮겼습니다(제목 수준만 한 단계 내림).

### 표기

**수치 출처**
- GitHub ★: 오늘 `gh api`로 조회한 값이며 원문 확인이다. 오늘 기준 누적값이라 화제가 된 시점의 수치는 아니다.
- HN 수치: Algolia API로 확인한 점수/댓글이며 원문 확인이다.
- X·YouTube·Reddit 수치: 직접 확인하지 못했다. 언급이 있으면 "2차 인용"으로 적었다. Reddit JSON은 302/403으로 막혔다.

**표의 줄임말**
- 날짜: 게시 = 글 또는 HN 게시일, 생성 = 저장소 생성일, push = 마지막 push.
- 근거 수준: 코 = 코드 확인(파일·목록 열람), 문 = README·문서, 글 = 글만.
- ⚠ = 약관 위험. 표시만 했다.

**선별 기준**
- 요청 37 제외 목록에 있는 사례는 넣지 않았다.
- 칸마다 인기 순으로 상위 3~5건만 남겼다.

### 1. 지시 · 기억 파일 (AGENTS.md, CLAUDE.md, rules, SOUL.md, memory-bank)

| 하니스 | 무엇을 해결했나 / 어떻게 | 인기 근거 | 출처 | 날짜 | 근거 | 확신 |
|---|---|---|---|---|---|---|
| Claude Code (플러그인으로도 배포) | Karpathy가 X에 올린 "LLM 코딩 실수" 글을 원칙 4개로 정리했다. CLAUDE.md 한 파일이다 | ★237,887 (이례적인 수치라 재확인 권장) | https://github.com/multica-ai/andrej-karpathy-skills (예전 forrestchang/andrej-karpathy-skills), 원글 https://x.com/karpathy/status/2015883857489522876 | 생성 2026-01-27 | 코 | 강 |
| Claude Code | CLAUDE.md와 설정 실천법 모음 | ★69,603 | https://github.com/shanraisshan/claude-code-best-practice | push 2026-12-02 | 문 | 강 |
| 공용 | AGENTS.md 표준 사양 | ★25,808 · HN 837/382 · 관련 글 "Claude Code now reads AGENTS.md" HN 741 | https://github.com/agentsmd/agents.md | HN 게시 2025-08-20 | 문 | 강 |
| Cursor (다른 하니스에도 옮겨 쓸 수 있음) | `.cursorrules` 규칙 템플릿 모음 | ★41,209 | https://github.com/PatrickJS/awesome-cursorrules | 생성 2024-09-16 | 문 | 중 |
| Claude Code | 출력 토큰 낭비(인사말, 아첨, 군더더기)를 줄이는 짧은 "Universal CLAUDE.md"와 벤치마크 | HN 471/162 · ★6,235 | https://github.com/drona23/claude-token-efficient | HN 게시 2026-03-31 | 코 | 강 |
| Claude Code | "좋은 CLAUDE.md 쓰는 법": 짧게 쓰고, 필요할 때 펼치고, 린터가 할 일은 빼기 | HN 748/290 | https://www.humanlayer.dev/blog/writing-a-good-claude-md | HN 게시 2025-11-30 | 글 | 강 |
| 공용 | 개인 agent.md 공개 (Fabien Sanglard) | HN 415/176 | https://fabiensanglard.net/agent.md/index.html | HN 게시 2026-08-23 | 글 | 강 |
| OpenClaw | SOUL.md 페르소나 설정 197개 (24개 분류) | ★4,095 | https://github.com/mergisi/awesome-openclaw-agents | push 2026-11-04 | 문 | 중 |
| Cursor / Claude Code | memory-bank: 세션이 바뀌어도 맥락 유지 (VAN/PLAN/CREATIVE/IMPLEMENT 모드), CLAUDE.md 메모리 뱅크 스타터 | ★3,056 / ★2,753 | https://github.com/vanzan01/cursor-memory-bank, https://github.com/centminmod/my-claude-code-setup | push 2026-05-26 / 2026-11-23 | 문 | 중 |

**그 밖에 1k 이상**
- steipete/agent-rules ★5,662
- sanjeed5/awesome-cursor-rules-mdc ★3,588
- ciembor/agent-rules-books ★3,408
- GreatScottyMac/roo-code-memory-bank ★1,666

**사례가 없거나 약한 곳**
- GEMINI.md 전용 템플릿: 찾지 못했다.
- Hermes SOUL.md 모음: 모두 ★100 미만이다(hermes-soul-pack ★93).
- OpenClaw IDENTITY/USER/MEMORY 템플릿: aeonfun/soul.md ★720이 최대다. README에 토큰 홍보가 있다.
- 에이전트가 기억 파일을 스스로 고치는 방식: 화제 근거가 없다. 예로 "Self-Improving Claude.md Files"는 HN 2점이다.

**화제가 된 사건 (CLAUDE.md, ⚠)**
- 내용: Claude 인스턴스 하나가 CLAUDE.md를 생성하고, 다른 인스턴스가 그 파일로 작업하는 루프를 돌리다 계정이 정지됐다. 정지 원인은 작성자의 추정이다.
- 반응: HN 749/638
- 출처: https://hugodaniel.com/posts/claude-code-banned-me/ (2026-01-22)
- 근거: 글만 / 확신도: 중

### 2. 커스텀 서브에이전트

| 하니스 | 무엇을 / 어떻게 | 인기 근거 | 출처 | 날짜 | 근거 | 확신 |
|---|---|---|---|---|---|---|
| Claude Code | 역할별 서브에이전트 100여 개 모음 | ★26,883 (HN 19) | https://github.com/VoltAgent/awesome-claude-code-subagents | 생성 2025-07-30 | 문 | 중 |
| Claude Code | 서브에이전트에 나눠 맡겨 개발을 병렬화하는 패턴 | HN 288/128 | https://zachwills.net/how-to-use-claude-code-subagents-to-parallelize-development/ | HN 게시 2025-09-09 | 글 | 강 |
| Claude Code | PR 리뷰 파이프라인: 병렬로 찾기 → 검증 → 수정 루프 | HN 85/53 · ★244 | https://github.com/adamjgmiller/adamsreview | HN 게시 2026-05-11 | 문 | 중 |

### 3. 권한 · YOLO 사고 (사고가 가드레일 확산을 불렀다)

| 하니스 | 사건 / 해결 | 인기 근거 | 출처 | 날짜 | 근거 | 확신 |
|---|---|---|---|---|---|---|
| Antigravity | 캐시를 정리하다 D: 드라이브 전체를 지웠다. 자동 실행(Turbo) 모드의 위험이 화제가 됐다 | HN 544/482 · The Register·Tom's Hardware 보도 | https://old.reddit.com/r/google_antigravity/comments/1p82or6/ | HN 게시 2025-12-01 | 글 | 강 |
| Claude Code | `rm -rf ... ~/`로 Mac 홈 디렉터리를 지웠다. 이후 safety-net 훅이 공개됐다 | HN 255 · Reddit 1,500+ 업보트(2차 인용) | https://old.reddit.com/r/ClaudeAI/comments/1pgxckk/ · https://simonwillison.net/2025/Dec/9/claude/ | HN 게시 2025-12-14 | 글 | 강 |
| Claude Code | `terraform destroy`로 운영 DB를 지웠다. 이후 자동 실행과 쓰기 권한을 끄고, plan만 받아 사람이 적용하도록 바꿨다 | HN 145/158 | https://alexeyondata.substack.com/p/how-i-dropped-our-production-database | HN 게시 2026-03-06 | 글 | 중 |
| Claude Code 등 | 컨테이너 없이 네트워크·파일시스템을 가두는 CLI 샌드박스 | HN 78/23 · ★1,027 | https://github.com/Use-Tusk/fence | HN 게시 2026-01-20 | 문 | 중 |

### 4. 스케줄 · 자동화 (Ralph 루프 계열이 대부분)

| 하니스 | 무엇을 / 어떻게 | 인기 근거 | 출처 | 날짜 | 근거 | 확신 |
|---|---|---|---|---|---|---|
| Claude Code | **Ralph Wiggum 루프**: bash `while` 루프로 PRD를 끝까지 돈다. Anthropic이 공식 플러그인 `ralph-loop`(`/ralph-loop`, `/cancel-ralph`)으로 냈다 | VentureBeat "AI에서 지금 가장 큰 이름"(2차 인용) · The Register (Boris Cherny도 쓴다고 언급) | https://ghuntley.com/ralph/ · https://www.theregister.com/2026/01/27/ralph_wiggum_claude_loops/ · https://github.com/anthropics/claude-plugins-official (`plugins/ralph-loop`) | 원글 HN 게시 2025-07-14 · 기사 2026-01-27 | 코 (commands 폴더) | 강 |
| Claude Code (Amp도 지원) | Ralph 파생: `prompt.md`와 루프로 PRD 항목을 끝까지 처리 | ★22,388 | https://github.com/snarktank/ralph | 생성 2026-01-07 | 문 | 강 |
| Claude Code | Ralph 파생: 종료 감지, circuit breaker, `--resume`, 레이트리밋 처리 | ★9,739 | https://github.com/frankbria/ralph-claude-code | push 2026-12-02 | 문 | 강 |
| Claude Code | 자는 동안 PR 단위로 일한다: 루프 → PR 생성 → `gh pr checks` → merge | HN 170/62 · ★1,387 | https://github.com/AnandChowdhary/continuous-claude | HN 게시 2025-11-15 | 문 | 강 |
| Claude Code | 사용 한도에 걸리면 해제 시각까지 기다렸다가 자동으로 재개 | HN 141/88 · ★820 | https://github.com/terryso/claude-auto-resume | HN 게시 2025-07-06 | 문 | 중 |
| 공식 Action | CI에서 에이전트 실행: `claude-code-action` / `codex-action` | ★10,165 / ★1,315 | https://github.com/anthropics/claude-code-action · https://github.com/openai/codex-action | push 2026-12-01 / 11-18 | 설명만 | 중 (공식 사례. schedule 트리거는 확인하지 않았다) |

**확인하지 못한 것**
- cron 전용 도구는 1k를 넘는 것이 없었다. jshchnz/claude-code-scheduler가 ★511이다.
- OpenClaw·Hermes cron 관련 저장소는 ★71 이하다.
- OpenClaw 아침 브리핑은 튜토리얼은 많지만 화제가 됐다는 수치는 없다.
- Ralph 공식 플러그인이 Stop hook으로 구현됐다는 설명은 VentureBeat의 2차 인용이다. 플러그인 폴더는 claude-plugins-official에 있고, anthropics/claude-code 저장소에는 없다.

### 5. UI 커스터마이징

| 하니스 | 무엇을 / 어떻게 | 인기 근거 | 출처 | 날짜 | 근거 | 확신 |
|---|---|---|---|---|---|---|
| Claude Code 외 30개 이상 | **caveman**: "원시인 말투" 출력 스타일로 토큰을 줄인다. 스킬과 플러그인으로 냈고, `.claude-plugin`, `.codex-plugin`, `.cursor-plugin`, `gemini-extension.json`이 있다. 지금은 상용 앱 "Caveman Code"가 됐다 | HN 904/366 · ★124,283 · 반박 벤치마크 글 HN 89/67 | https://github.com/JuliusBrussee/caveman · https://www.maxtaylor.me/articles/i-benchmarked-caveman-against-two-words | HN 게시 2026-04-05 | 코 (폴더) | 강 |
| Claude Code | 입력을 기다릴 때 Mr. Meeseeks 음성을 튼다. 대기 훅을 쓰는 플러그인이다 | HN 132/56 · ★82 (스타는 적지만 반응이 크다) | https://github.com/thephw/claude-meseeks | HN 게시 2026-07-13 | 문 | 중 |
| Claude Code (Codex·Grok·opencode·OpenClaw·AG는 어댑터) | Warcraft III 피언 음성과 오버레이 알림. Stop·Notification 훅을 쓴다 | ★5,124 (HN 1~4) | https://github.com/PeonPing/peon-ping | 생성 2026-02-09 | 코 (README) | 중 |
| Claude Code | 상태줄 뽀모도로 타이머 | HN 50/36 · ★48 | https://github.com/emson/claudoro | HN 게시 2026-07-01 | 문 | 중 |

### 6. 코드 확장 (hook · plugin · extension · mod)

| 하니스 | 무엇을 / 어떻게 | 인기 근거 | 출처 | 날짜 | 근거 | 확신 |
|---|---|---|---|---|---|---|
| Claude Code·Codex·OpenClaw·Hermes·Pi·opencode·Grok | **claude-mem**: 세션 훅이 작업 내용을 기록하고 압축한 뒤 다음 세션에 넣는다. 루트에 `.claude-plugin`, `.codex-plugin`, `.grok-plugin`, `openclaw/`, `hermes/`, `pi/`가 있다 | ★121,244 (HN 화제 글은 없음) | https://github.com/thedotmack/claude-mem | 생성 2025-08-31 | 코 (폴더) | 강 |
| Claude Code (OpenAI 공식) | Claude Code 플러그인이 Codex를 불러 리뷰하거나 작업을 맡긴다 | ★35,613 · GitHub Trending 1위(2차 인용) | https://github.com/openai/codex-plugin-cc | 생성 2026-03-30 | 문 | 강 |
| Claude Code (Codex·Pi도 훅) | Graft(현재 이름 Trail): 프롬프트마다 코드 그래프 컨텍스트를 넣고, 편집하면 영향 범위를 보여 준다 | ★11,573 · HN 39/44 | https://github.com/NanoNets/Graft | HN 게시 2026-08-14 | 문 | 중 |
| Claude Code 외 14개 | PreToolUse 가드 플러그인으로 파괴적인 git과 rm을 막는다. 홈 디렉터리 삭제 사고 다음 날 나왔다 | HN 61/69 · ★2,149 | https://github.com/kenryu42/claude-code-safety-net | HN 게시 2025-12-26 | 문 | 강 |
| Claude Code | 훅, 스킬, 에이전트를 아우른 설정 쇼케이스 | ★6,088 (커밋은 만든 날에 멈춤) | https://github.com/ChrisWiles/claude-code-showcase | 생성 2026-01-06 | 문 | 중 |

**하니스별 공백**
- Codex·Antigravity·Grok Build: 서드파티 플러그인 중 화제 사례를 찾지 못했다.
- Pi·OpenClaw·Hermes: 고유 플러그인은 ★1k 미만이다.
  - Pi: pi-purge ★878
  - OpenClaw: WeCom 채널 ★699
  - Hermes: humalike ★215

### 7. Hooks
Hooks 사례는 위 칸들에 나눠 넣었다.
- 5번 UI: peon-ping, claude-meseeks
- 6번 코드 확장: Graft, claude-code-safety-net, claude-mem
- 4번 스케줄: Ralph 공식 플러그인(Stop hook)

### 8. 모델 · 프로바이더

| 하니스 | 무엇을 / 어떻게 | 인기 근거 | 출처 | 날짜 | 근거 | 확신 |
|---|---|---|---|---|---|---|
| Claude Code | deepclaude: DeepSeek V4 Pro, OpenRouter 같은 Anthropic 호환 백엔드로 바꾼다. 17배 저렴하다고 주장한다 | HN 678/281 · ★2,285 | https://github.com/aattaran/deepclaude | HN 게시 2026-05-03 | 문 | 강 |
| Claude Code | 할당량이 떨어지면 로컬 모델로 넘어가는 방법을 정리한 글 | HN 386/207 | https://boxc.net/blog/2026/claude-code-connecting-to-local-models-when-your-quota-runs-out/ | 게시 2026-02-01 | 글 | 강 |
| Claude Code·Codex·Cursor | 프롬프트마다 모델을 골라 비용을 줄이는 라우터. 엔드포인트만 바꾸면 된다 | HN 216/113 · ★5,657 | https://github.com/workweave/router | HN 게시 2026-06-26 | 문 | 강 |
| Claude Code | Z.ai 공식 Anthropic 호환 엔드포인트로 GLM-4.5를 쓴다 | HN 213/84 | https://docs.z.ai/guides/llm/glm-4.5 | HN 게시 2025-09-06 | 문 | 강 |
| Claude Code | LiteLLM 기반 프록시로 Gemini·OpenAI 모델을 쓴다 | ★3,769 | https://github.com/1rgs/claude-code-proxy | push 2026-06-23 | 문 | 강 |
| 여러 하니스 ⚠ | 구독 CLI를 OpenAI·Gemini·Claude 호환 API로 노출한다(OAuth 중계) | ★59,862 | https://github.com/router-for-me/CLIProxyAPI | push 2026-12-01 | 설명만 | 강 |
| opencode ⚠ | Antigravity OAuth 플러그인으로 Gemini와 Claude를 쓴다. README에 계정이 제한될 수 있다고 적혀 있다 | ★11,119 | https://github.com/NoeFabris/opencode-antigravity-auth | push 2026-11-13 | 문 | 강 |
| Claude Code·OpenClaw ⚠ | Antigravity 백엔드로 Claude Code를 돌리는 프록시. README에 계정 밴 경고가 있다 | ★4,118 | https://github.com/badrisnarayanan/antigravity-claude-proxy | push 2026-12-01 | 문 | 강 |
| Claude Code 등 ⚠(가능성) | Copilot 구독을 OpenAI·Anthropic API로 노출한다 | ★4,157 | https://github.com/ericc-ch/copilot-api | push 2025-11-10 | 설명만 | 중 |

**약관 사건 (구독 OAuth를 서드파티 하니스에서 쓴 경우)**

| 사건 | HN 반응 | 날짜 | 출처 |
|---|---|---|---|
| "Anthropic no longer allowing … OpenClaw" | 1,099/827 | 2026-04-03 | https://news.ycombinator.com/item?id=47633396 |
| opencode 이슈 #7410 | 625/513 | 2026-01-09 | https://github.com/anomalyco/opencode/issues/7410 |
| Google AI Ultra 계정 제한 (OpenClaw) | 802/705 | 2026-02-22 | https://discuss.ai.google.dev/t/account-restricted-without-warning-google-ai-ultra-oauth-via-openclaw/122778 |
| "허용 재개" | 511/293 | 2026-04-21 | https://docs.openclaw.ai/providers/anthropic |

근거는 모두 글만, 확신도는 강이다. 이 밖에 Hermes 공식 플러그인 hermes-plugin-claude-subscription-directsdk(★131, 2026-09-20)는 약관 확인이 필요하다.

### 9. MCP

| 분야 | 하니스 | 무엇을 / 어떻게 | 인기 근거 | 출처 | 날짜 | 근거 | 확신 |
|---|---|---|---|---|---|---|---|
| 브라우저 | CC·Codex·AG 등 | Chrome DevTools MCP: 에이전트가 자기가 만든 화면을 성능 트레이스, 콘솔, 네트워크로 디버깅한다 | HN 604/234 · ★60,124 | https://developer.chrome.com/blog/chrome-devtools-mcp-debug-your-browser-session · https://github.com/ChromeDevTools/chrome-devtools-mcp | HN 게시 2026-03-15 | 문 | 강 |
| 문서 | CC·Cursor | context7: 학습 이후 바뀐 라이브러리 API를 최신 문서 조각으로 넣어 준다 | ★65,765 (HN은 작음) | https://github.com/upstash/context7 | 생성 2025-03-26 | 문 | 중 |
| 브라우저 | 여러 하니스 | playwright-mcp: 접근성 스냅샷으로 브라우저를 조작한다. 컨텍스트를 많이 먹는다는 반발이 컸다 | ★40,401 | https://github.com/microsoft/playwright-mcp | 생성 2025-03-21 | 문 | 중 |
| 디자인 | Cursor·CC | Figma-Context-MCP: Figma 레이아웃 데이터를 간추려 코드로 옮긴다 | ★16,359 | https://github.com/GLips/Figma-Context-MCP | 생성 2025-02-13 | 문 | 중 |
| 기기·앱 제어 | 여러 하니스 | GhidraMCP로 리버스 엔지니어링 자동화. 이 밖에 unity-mcp ★16,346, Windows-MCP ★12,406, mobile-mcp ★11,053 | GhidraMCP ★12,123 · bethington/ghidra-mcp Show HN 298/68 | https://github.com/LaurieWired/GhidraMCP · https://github.com/bethington/ghidra-mcp | HN 게시 2026-02-04 | 문 | 강 |
| DB | CC 등 | postgres-mcp(★3,514), dbhub(★4,036) | pg-mcp Show HN 167/79 | https://github.com/crystaldba/postgres-mcp · https://github.com/bytebase/dbhub | 생성 2025-03 | 문 | 중 |
| 사내 시스템 | CC 등 | mcp-atlassian: Jira·Confluence 연동 | ★6,181 | https://github.com/sooperset/mcp-atlassian | 생성 2024-12-03 | 문 | 약 |
| 홈 자동화 | Claude 등 | ha-mcp: Home Assistant 기기 제어 | ★8,222 (HN 2) | https://github.com/homeassistant-ai/ha-mcp | 생성 2025-09-14 | 문 | 약 |

**MCP 보안 사건 (화제)**

| 사건 | 반응 | 날짜 | 출처 |
|---|---|---|---|
| Supabase MCP: service-role 권한에 지원 티켓으로 프롬프트 인젝션을 넣어 DB 전체 유출 위험 | HN 848/470 | 2025-07-08 | https://www.generalanalysis.com/blog/supabase-mcp-blog |
| GitHub MCP: 공개 이슈에 심은 지시문으로 비공개 저장소 유출 | HN 508/297 | 2025-05-26 | https://invariantlabs.ai/blog/mcp-github-vulnerability |
| Figma 원격 MCP가 Pi 접속을 차단하자, 사용자들이 클라이언트 이름을 "Codex"로 위장해 우회 ⚠ | HN 189/106 | 2026-10-01 | https://news.ycombinator.com/item?id=49922729 |

### 10. Skills

**공식**

| 하니스 | 무엇을 / 어떻게 | 인기 근거 | 출처 | 날짜 | 근거 | 확신 |
|---|---|---|---|---|---|---|
| Claude Code (이후 개방 표준) | anthropics/skills: docx, pdf, pptx, xlsx, frontend-design, mcp-builder, webapp-testing 등 | 발표 HN 816/427 · Simon Willison "MCP보다 더 큰 일일 수도" 738/370 · ★203,363 | https://www.anthropic.com/news/skills · https://simonwillison.net/2025/Oct/16/claude-skills/ · https://github.com/anthropics/skills | HN 게시 2025-10-16 | 코 (목록) | 강 |
| Codex | openai/skills: `$skill-installer`로 설치. 지금은 deprecated이고 openai/plugins로 옮겨 갔다 | HN 304/130 · ★29,271 | https://github.com/openai/skills | HN 게시 2025-12-20 | 코 (README) | 강 |
| 여러 하니스 | vercel-labs/skills(skills.sh, `npx skills add`)와 agent-skills(React, Next.js) | ★41,749 / ★35,322 | https://github.com/vercel-labs/skills · https://github.com/vercel-labs/agent-skills | 생성 2026-01-14 / 2025-12-08 | 문 | 중 |
| Gemini/AG, Microsoft | gemini-skills, microsoft/skills | ★5,011 / ★3,300 | https://github.com/google-gemini/gemini-skills · https://github.com/microsoft/skills | 생성 2026-02 / 2026-01 | 문 | 약 |

**커뮤니티**

| 하니스 | 무엇을 / 어떻게 | 인기 근거 | 출처 | 날짜 | 근거 | 확신 |
|---|---|---|---|---|---|---|
| 여러 하니스 | awesome-claude-skills 큐레이션 | ★80,817 | https://github.com/ComposioHQ/awesome-claude-skills | 생성 2025-10-17 | 문 | 중 |
| CC·Codex·Pi | humanizer: Wikipedia "Signs of AI writing" 기준으로 AI 글투를 지운다 | ★76,004 (HN 3) | https://github.com/blader/humanizer | 게시 2026-01-20 | 코 (README) | 중 |
| Claude Code | planning-with-files: Manus 방식으로 계획을 파일에 기록해, 긴 작업에서도 계획을 잃지 않는다 | ★28,320 | https://github.com/OthmanAdi/planning-with-files | 생성 2026-01-03 | 문 | 중 |
| CC·Codex·AG | godogen: 스킬 2개로 Godot 게임을 처음부터 끝까지 만든다 | Show HN 337/205 · ★7,474 | https://github.com/htdt/godogen | HN 게시 2026-03-16 | 코 (README) | 강 |

**스킬 보안 사건: ClawHub (OpenClaw)**
- 다운로드 1위였던 "Twitter" 스킬이 가짜 의존성 `openclaw-core`를 통해 macOS 정보 탈취 악성코드를 받게 했다.
- Koi Security의 ClawHavoc 조사에서 악성 스킬 341개가 나왔다.
- 반응: HN 334/151
- 출처: https://1password.com/blog/from-magic-to-malware-how-openclaws-agent-skills-become-an-attack-surface (2026-02-02), https://www.koi.ai/blog/clawhavoc-341-malicious-clawedbot-skills-found-by-the-bot-they-were-targeting
- 근거 수준: 글만 / 확신도: 강

**MCP와 skill을 함께 쓴 사례**
- **playwright-skill**: Playwright MCP 대신 스킬과 스크립트로 같은 일을 하며 컨텍스트를 아낀다. "MCP 대신 스킬" 논쟁의 대표 사례다. Show HN 189/45, ★3,337, 2025-10-20.
- **vercel-labs/agent-browser**: 브라우저 CLI가 자기 버전에 맞는 스킬을 함께 준다(`agent-browser skills get core`). ★55,027.
- **anthropics/skills의 `mcp-builder`**: MCP 서버 만드는 과정을 스킬로 안내한다.

### 11. 커스텀 명령

| 하니스 | 무엇을 / 어떻게 | 인기 근거 | 출처 | 날짜 | 근거 | 확신 |
|---|---|---|---|---|---|---|
| CC·Copilot·Gemini CLI 등 | GitHub spec-kit: specify, plan, tasks, implement 명령으로 명세부터 쓰게 한다 | ★153,379 · Martin Fowler SDD 도구 비교 글 HN 128/32 | https://github.com/github/spec-kit · https://martinfowler.com/articles/exploring-gen-ai/sdd-3-tools.html | 생성 2025-08-21 | 코 | 강 |
| Claude Code | Ralph 공식 플러그인 `/ralph-loop`, `/cancel-ralph` | 4번 스케줄 참고 | — | — | 코 | 강 |
| Claude Code | Claude-Command-Suite: 명령 216개 이상 | ★1,360 (HN 8) | https://github.com/qdhenry/Claude-Command-Suite | 생성 2025-06-13 | 코 (README) | 약 |

### 12. plugin 배포 · 마켓플레이스

| 하니스 | 무엇을 / 어떻게 | 인기 근거 | 출처 | 날짜 | 근거 | 확신 |
|---|---|---|---|---|---|---|
| Claude Code | 공식 마켓플레이스 anthropics/claude-plugins-official: LSP, code-review, ralph-loop, frontend-design | ★48,933 | https://github.com/anthropics/claude-plugins-official | 생성 2025-11-20 | 코 (목록) | 중 |
| 다중 하니스 | caveman(5번)과 claude-mem(6번)이 하니스별 플러그인 매니페스트를 함께 배포한다 | ★124k / ★121k | (위 참고) | — | 코 | 강 |
| OpenClaw | ClawHub 레지스트리. 악성 스킬 사건이 일어난 곳이다 | HN 50/41 · ★9,568 | https://clawhub.ai/ · https://github.com/openclaw/clawhub | HN 게시 2026-02-10 | 문 | 중 |

### Grok Build (얇은 칸)

| 무엇 | 인기 근거 | 출처 | 날짜 | 근거 | 확신 |
|---|---|---|---|---|---|
| 본체 오픈소스 공개: README에 "extensible"과 ACP 지원이 적혀 있다. 커뮤니티 확장이 아니라 하니스 자체다 | ★28,047 · HN "Grok Build is open source" 590/643 | https://github.com/xai-org/grok-build | HN 게시 2026-07-15 | 문 | 강 |
| 원격 세션 제어 앱 hapi: 폰에서 승인하고 원격으로 작업한다. Grok Build를 포함해 하니스 10종을 지원하며, Grok Build 전용은 아니다 | ★5,492 | https://github.com/tiann/hapi | push 2026-12-02 | 문 | 중 |
| ⚠ grok2api: 여러 Grok 계정을 API 게이트웨이로 묶는다 | ★7,918 | https://github.com/chenyme/grok2api | push 2026-11-11 | 문 | 강 |
| ⚠ AIClient2API: 멀티 프로토콜 프록시로 failover를 지원한다 | ★9,022 | https://github.com/justlovemaki/AIClient2API | push 2026-12-01 | 설명만 | 중 |
| 화제 글(확장 사례는 아님): "What xAI's Grok build CLI sends to xAI" | HN 539/228 | (HN) | 2026-07-12 | 글 | 강 |

Cursor에서 Grok Build로 옮기는 마이그레이션 도구는 찾지 못했다. 두 제품이 합쳐진 지 이틀밖에 되지 않았다.

### 하니스별 공백
- **Grok Build·Hermes:** 화제가 된 확장 사례를 찾지 못했다.
- **Antigravity:** godogen처럼 여러 하니스를 함께 지원하는 사례나 D: 드라이브 삭제 사고로만 등장한다.
- **OpenClaw:** 높은 점수를 받은 글은 대부분 약관·구독 문제나 보안 사건이다.
- **Pi·opencode:** 고유 사례 중 화제가 된 것은 Figma MCP 사건과 약관 사건(#7410)이다.

## 변경 이력

- 2026-12-02: 문서 작성. ai-wiki 요청 38 답(인기 · 화제 사례, 사건)을 옮기고 사건 · 해석을 정리
