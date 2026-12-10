> ai-wiki 세션의 요청 45 답변 사본(2026-12-10). 원본: ai-wiki 세션 scratchpad `skill-mcp-deck-factcheck-wiki.md`. 경로는 ai-llm-wiki 저장소 기준이라 여기서는 열리지 않습니다. 반영 결과는 [../skill-mcp-talk-plan.md](../skill-mcp-talk-plan.md)의 "사실 확인 (요청 45)"에 있습니다.

# 스킬·MCP 발표 자료 팩트체크 (LLM 위키 대조)

- 대상 위키: `ai-llm-wiki` 저장소 (`wiki/`, `sources/`). 경로는 모두 저장소 루트 기준이다.
- 방법: `wiki/`·`sources/`에서 항목별 이름을 grep으로 찾고(karpathy, llm-wiki, idea file, qmd, archify, code mode/codemode, cloudflare, playwright, devtools, marketing, coreyhaines, humanizer, blader, unity, ableton, ghidra, blender, docker mcp, mcp gateway, composio, n8n, google workspace, gws, kicad, hyperframes), 걸린 원문과 요약 페이지를 직접 읽었다. 웹은 쓰지 않았다.
- 앞선 조사(`/private/tmp/claude-501/s/991269208717/scratchpad/agent-skills-mcp-by-domain.md`, 이하 "앞선 조사")는 2026-12-08에 GitHub API로 저장소를 직접 확인한 문서다. 위키 근거가 아니므로 따로 "앞선 조사 §x" 표시를 붙였다.
- 판정은 "맞음 / 틀림(바른 값) / 위키에 없음" 셋 중 하나다. 근거 강도: **강** = 원문(raw) 또는 전문 요약 페이지, **중** = 요약·2차 페이지, **약** = 지나가는 언급.
- 위키 밖 지식을 보탠 곳은 "(위키 외, 일반 지식 — 검증 필요)", 내 추론은 "(추론)"으로 표시했다.

**결론부터**: 1번(Karpathy LLM Wiki)만 위키에 원문이 있어 강하게 확인된다. 3번은 개념 수준에서만 맞고, 4·6·8번은 관련 언급이 약하게 걸린다. 2·5·7·9번은 위키에 없다. 이 항목들은 앞선 조사가 유일한 근거다.

---

## 1. Karpathy "LLM Wiki"

근거 원문: `sources/llm-wiki-karpathy-2026.md` (gist 페이지를 2026-11-01에 저장한 것, 첫 줄에 URL `https://gist.github.com/karpathy/442a6bf555914893e9891c11519de94f`). 요약 페이지: `wiki/sources/llm-wiki-karpathy-2026.md`, `wiki/concepts/llm-wiki.md`.

| 세부 주장 | 판정 | 근거 | 강도 |
|---|---|---|---|
| 공개 형태: 저장소가 아니라 **gist** (`karpathy/llm-wiki.md`) | 맞음 | 원문 상단 "karpathy / llm-wiki.md … Created April 4, 2026" | 강 |
| 공개일: **2026-04-04** | 맞음 | 같은 곳 "Created April 4, 2026 16:25". `wiki/sources/llm-wiki-karpathy-2026.md`도 "4 April 2026" | 강 |
| 반응 규모 | 위키에 없음(부분) | 원문 페이지에 Star "5,000+", Fork "5,000+"로만 표시된다(GitHub이 상한 표기). HN 점수·댓글 수는 위키 어디에도 없다 | 강(별·포크 하한값만) |
| 코드 없는 "idea file" | 맞음 | 원문 "This is an idea file, it is designed to be copy pasted to your own LLM Agent". 끝의 Note에도 "intentionally abstract. It describes the idea, not a specific implementation" | 강 |
| 3계층: 불변 원본 / LLM이 쓰는 위키 / 스키마(CLAUDE.md·AGENTS.md) | 맞음 | 원문 "There are three layers: Raw sources … immutable / The wiki … The LLM owns this layer entirely / The schema — a document (e.g. CLAUDE.md for Claude Code or AGENTS.md for Codex)" | 강 |
| 3동작: ingest, query, lint | 맞음 | 원문 "Operations: Ingest. / Query. / Lint." | 강 |
| 소스 하나가 위키 10–15쪽을 건드림 | 맞음(단서 있음) | 원문 "A single source **might** touch 10-15 wiki pages". 단정이 아니라 예시다. 발표에서는 "보통 10–15쪽" 정도로 완화하는 편이 정확하다(추론) | 강 |
| index.md = 카탈로그, log.md = 시간순 기록 | 맞음 | 원문 "index.md is content-oriented. It's a catalog …", "log.md is chronological. It's an append-only record" | 강 |
| 커지면 qmd 추가 권장 (BM25+벡터 하이브리드, CLI와 MCP 둘 다) | 맞음(단서 있음) | 원문 "Optional: CLI tools … as the wiki grows you want proper search. qmd is a good option: … hybrid BM25/vector search and LLM re-ranking, all on-device. It has both a CLI … and an MCP server". 두 가지를 보태면 정확하다. ① **선택 사항(Optional)**이고 "직접 간단한 검색 스크립트를 짜도 된다"는 대안도 함께 적혀 있다. ② LLM 재순위(re-ranking)와 온디바이스도 특징으로 든다 | 강 |
| "RAG는 매번 원문을 다시 검색, LLM Wiki는 한 번 컴파일하고 계속 갱신" 대비가 원문 의도와 맞는가 | 맞음 | 원문 "the LLM is rediscovering knowledge from scratch on every question. There's no accumulation." 그리고 "The knowledge is compiled once and then kept current, not re-derived on every query." 발표 요약은 원문 표현과 거의 같다 | 강 |

1번 보충:
- 원문은 RAG를 버리라고 하지 않는다. "Instead of **just** retrieving from raw documents"라고 쓰고, 위키가 커지면 qmd 같은 검색(벡터 포함)을 다시 붙이라고 권한다. "index만으로 충분한 규모"도 "~100 sources, ~hundreds of pages"로 한정한다. 발표에서 "RAG 대체"로 읽히지 않게 "검색 앞에 컴파일된 층을 하나 더 둔다" 정도로 말하는 편이 원문에 가깝다(추론).
- 이 위키 자체가 이 패턴의 구현이다. `wiki/concepts/llm-wiki.md`가 "This wiki is an instance of it"이라고 적는다. `.claude/skills/wiki/SKILL.md` 279–280행이 qmd를 같은 문구로 인용하고, 쓸 수 있으면 query 단계에서 Grep보다 qmd를 먼저 쓰라고 한다(2차, 스킬 파일). 프로젝트 `CLAUDE.md`는 gist를 직접 인용하지 않는다.
- 이 위키의 실제 파일명은 `wiki/index.md`, `wiki/log.md`이다. 원문 명칭과 같다.
- 변형 비교(Anthropic knowledge-wiki quickstart 등)는 `wiki/comparisons/knowledge-wiki-quickstart-vs-llm-wiki.md`에 있다.

## 2. Archify (tt-a1i/archify)

| 판정 | 근거 | 강도 |
|---|---|---|
| 위키에 없음 | `archify`, `tt-a1i`, `candidate.json`, `finalize` 모두 `wiki/`·`sources/`에서 0건 | — |

- 다이어그램 10종, `candidate.json`, `finalize`의 4단계 검사와 영수증(receipt), SKILL.md 160줄, 참조 문서 11개(2,517줄)는 하나도 위키로 확인할 수 없다. 앞선 조사에도 Archify는 없다. 발표에 쓰려면 저장소를 직접 확인해야 한다.

## 3. Cloudflare Code Mode

| 세부 주장 | 판정 | 근거 | 강도 |
|---|---|---|---|
| 도구 3개(docs, search, execute) | 위키에 없음 | 위키에 Cloudflare MCP 서버의 도구 이름은 없다. 앞선 조사 §4-1은 "도구 3개만 두며 … TypeScript"라고 하고, 이름은 적지 않았다. 런타임 쪽 설명은 `codemode({code})` 한 도구 + 코드 안의 `codemode.search()`·`describe()`다 | — |
| 에이전트가 JS를 써서 스펙을 검색하고 API를 호출하며, 결과만 돌려받는다 | 위키에 없음(Cloudflare 구체 사항) / 개념은 맞음 | Cloudflare 이름은 지나가는 언급뿐이다. `sources/advanced-tool-use-anthropic-2025.md` 473행 감사의 글에 "Cloudflare's Code Mode"가 영감원으로, `wiki/sources/the-bitter-lesson-of-tool-calling-patel-2026.md` 27행에 "code mode frameworks, Cloudflare Agents"가 선행 사례로 나온다 | 약 |
| Code Mode 개념(블로그)과 일치하는가 | 맞음(개념 수준) | `wiki/concepts/programmatic-tool-calling.md`: "the harness executes it in a sandbox and returns the result". Anthropic 원문(`sources/advanced-tool-use-anthropic-2025.md` 32·130·134·155행): 중간 결과가 컨텍스트에 쌓이지 않고 코드가 도구를 조율한다. 같은 패턴의 구현이 위키에 여럿 있다: opencode `execute`(`wiki/sources/opencode-codebase-study-2026.md` 51행), Pi QuickJS codemode(`wiki/sources/pi-codebase-study-2026.md` 42행 "nested tool calls … never enter the LLM context"), OpenClaw QuickJS Code Mode. 요약은 `wiki/queries/main-components-of-top-agent-harnesses.md` 88행 | 중(개념), 약(Cloudflare 고유) |

- 보탤 점: 앞선 조사 §4-1은 Cloudflare 쪽 언어를 **TypeScript**로 적었다. 발표의 "JS"와 크게 어긋나지 않지만 표기를 맞추는 편이 좋다. 블로그 자체(`blog.cloudflare.com/code-mode/`)는 위키에 수집되어 있지 않다.
- 반대 증거도 위키에 있다: `wiki/concepts/programmatic-tool-calling.md`의 warning callout. 14개 모델 매크로 평균으로는 JSON 78.6% 대 programmatic 77.0%로 오히려 낮고, Microsoft "Is Bash All You Need?"에서는 토큰은 줄지만 점수 이득은 제한적이었다. 발표에서 "항상 낫다"로 단정하지 않는 편이 안전하다(추론).

## 4. "벤더가 MCP에서 CLI + 스킬로 옮겨 간다" (Playwright CLI, Chrome DevTools)

| 세부 주장 | 판정 | 근거 | 강도 |
|---|---|---|---|
| Playwright가 MCP 옆에 CLI + 스킬을 낸다 | 위키에 없음 | 위키의 Playwright 언급은 Playwright MCP를 쓴다는 것뿐이다(`sources/beyond-domains-reusing-web-skills-he-2026.md` 1380·1387행 `microsoft/playwright-mcp`). `playwright-cli`는 0건 | — |
| Chrome DevTools가 MCP 옆에 CLI + 스킬을 낸다 | 위키에 없음 | 위키에는 **Chrome DevTools MCP를 쓰는 쪽**만 있다. Antigravity CLI·IDE가 `chrome-devtools-mcp`를 npx로 띄운다(`sources/antigravity-docs-2026-11-18/browser.md` 53행, `wiki/entities/google-antigravity.md` 45행). DevTools CLI·스킬은 0건 | — |
| 흐름 자체("MCP 대신 CLI+README/스킬") | 위키에 없음(벤더 흐름), 관련 사례는 약하게 있음 | Pi README "No MCP. Build CLI tools with READMEs (see Skills)"(`sources/pi-mono.md` 416행). 하지만 `wiki/sources/pi-coding-agent-zechner-2025.md` 30행에 따르면 2026-09-29 커밋으로 Pi도 MCP를 붙였다. 커뮤니티 하네스의 사례이지 벤더 흐름의 근거는 아니다 | 약 |

- 앞선 조사 §"분야별 분포" 3항은 playwright-cli, firecrawl/cli, sentry-cli 스킬이 skills.sh 상위권에 있다고 적는다. Chrome DevTools CLI는 거기에도 없다. Chrome DevTools 쪽은 근거가 비어 있으니 발표 전에 직접 확인해야 한다.
- 반대 방향 사례: Pi는 "no MCP"에서 출발했다가 MCP를 받아들였다(위 근거). "MCP→CLI"가 한 방향으로만 가는 흐름은 아니라는 점을 각주로 달 만하다(추론).

## 5. Marketing Skills (coreyhaines31)

| 판정 | 근거 | 강도 |
|---|---|---|
| 위키에 없음 | `coreyhaines`, `marketingskills` 0건 | — |

- 앞선 조사 §5-3과 수치가 어긋난다. 앞선 조사는 "스킬 53개"이고, `tools/integrations/`에 서비스별 `.md`(사용법)와 `.js`(호출 코드) 쌍이 있다고 적었다. 발표의 "단일 파일 CLI 약 70개"와 맞는지는 위키로 판단할 수 없다. 개수가 다르니(53 스킬 대 약 70 도구) 무엇을 셌는지 저장소에서 다시 세야 한다. 연동 파일 수와 스킬 수를 섞었을 가능성이 있다(추론).

## 6. humanizer (blader)

| 판정 | 근거 | 강도 |
|---|---|---|
| 위키에 없음 | `blader` 0건. `humanizer`는 `wiki/queries/avoiding-hard-to-read-ai-prose-and-other-languages.md` 61행 1건뿐인데, 이것은 **사용자 본인의 한국어 humanizer 스킬**(KatFishNet 기반)이다. blader/humanizer와는 다른 스킬이다 | 약(다른 대상) |

- 혼동 주의: 이 세션에 설치된 `humanizer` 스킬도 한국어 KatFishNet 기반(40개 패턴, S1–S3)이다. 발표의 blader/humanizer를 설명할 때 이 스킬과 섞지 말아야 한다.
- 앞선 조사는 blader/humanizer를 표에 이름과 별 수(★78,058)만 실었고, 구조(단일 SKILL.md에 패턴 목록)는 확인하지 않았다.
- (위키 외, 일반 지식 — 검증 필요) blader/humanizer는 영어 위키백과 "Signs of AI writing" 문서를 바탕으로 한 패턴 목록을 SKILL.md 하나에 담은 스킬로 알려져 있다.

## 7. 앱 제어 MCP 패턴: "앱 안 플러그인이 소켓/HTTP 서버를 열고 MCP는 얇은 중계"

| 대상 | 판정 | 근거 | 강도 |
|---|---|---|---|
| Unity MCP | 위키에 없음 | 위키 0건("unity" 검색 결과는 community·opportunity 등 오탐뿐). 앞선 조사 §4-4: `MCPForUnity/Editor/`(C# 에디터 패키지) + `Server/`(Python MCP). 두 쪽을 무엇으로 잇는지(소켓/HTTP)는 적혀 있지 않다 | — |
| Ableton MCP | 위키에 없음 | 위키의 "Ableton"은 Agents' Last Exam 채점 문항에서 DAW 예시로 나올 뿐이다(`sources/agents-last-exam-sun-2026.md` 3230행). 앞선 조사 §4-4: Remote Script가 "DAW 안에서 소켓 서버가 된다"(코드 확인) | 약(무관한 언급) |
| GhidraMCP | 위키에 없음 | 위키의 "ghidra"는 Agents' Last Exam 과제 이름 `ghidra_malware_config_extraction_01`(4078행)뿐이다. 앞선 조사도 이름과 별 수만 있고 구조는 확인하지 않았다 | 약(무관한 언급) |
| Blender MCP(비교용) | 위키에 없음 | 위키의 Blender는 연구 맥락(BlenderGym, LL3M 등)뿐이고 Blender MCP는 0건이다. 앞선 조사 §4-4: `addon.py`가 Blender 안에서 소켓 서버를 열고 `src/blender_mcp/`가 MCP 쪽을 맡는다(코드 확인) | — |

- 개념 수준의 간접 근거: `sources/advances-in-agentic-computer-graphics-liu-2026.md` 676–680행이 그래픽 에이전트 환경을 셋으로 나눈다. 그중 "Agent-adapted"는 기존 그래픽 환경에 에이전트용 인터페이스 층을 더해, 요청을 앱 고유 작업으로 바꾸고 구조화된 상태를 돌려주는 방식이다. 발표의 "앱 안 어댑터 + 얇은 중계"와 같은 부류다(추론). 다만 소켓·MCP는 말하지 않는다(약). 위키 요약 페이지 `wiki/sources/advances-in-agentic-computer-graphics-liu-2026.md`에는 이 분류가 없다.
- `wiki/queries/mcp-server-architecture-patterns.md`(Rodrigues 2026)의 5패턴 중 "Domain-Specific Adapter"가 가장 가깝다. 하지만 이 논문의 표본은 ANSYR 서버 5개와 공식 레지스트리 10개로, 앱 제어 MCP는 다루지 않는다(중, 직접 근거 아님).
- 정리: Blender·Ableton은 앞선 조사가 코드로 확인했고 Unity는 구조만 맞으며 Ghidra는 근거가 없다. "네 개 모두 같은 패턴"이라고 단정하려면 Unity의 연결 방식과 GhidraMCP를 저장소에서 확인해야 한다.
- 참고: 이 세션에 연결된 Blender MCP의 서버 설명이 "drives the user's live Blender"이다. 위키 근거는 아니다.

## 8. Docker MCP Gateway / Composio / n8n-mcp + n8n-skills

| 대상 | 판정 | 근거 | 강도 |
|---|---|---|---|
| Docker MCP Gateway (`mcp-find`/`mcp-add`로 런타임에 서버 추가) | 위키에 없음 | `docker mcp`, `mcp-find`, `mcp-add` 0건. 일반 개념인 "MCP gateway / Proxy Aggregator"(여러 상류 서버를 한 엔드포인트 뒤에 묶는 방식)만 있다: `wiki/queries/mcp-server-architecture-patterns.md` 패턴 4, 원문 `sources/mcp-server-architecture-patterns-rodrigues-2026.md` 465행 "Known Uses: Enterprise MCP gateways". kwant의 "MCP gateway"(`wiki/sources/kwant-codebase-study-2026.md` 50행)는 권한 게이트용이라 다른 것이다 | 약(개념만) |
| Composio 1,000+ 툴킷, 메타 도구로 탐색, 인증+실행 | 수치는 위키에 없음 / 메타 도구는 맞음(약) | "Composio meta-tools"가 Cline 확장으로 존재한다(`sources/cline-codebase-study-2026-11-18.md` 97행, `wiki/sources/cline-codebase-study-2026.md` 89행). OAuth 대행: `wiki/sources/copilotkit-opendots-codebase-study-2026.md` 40행 "Composio handles OAuth for Gmail, Calendar". 위키의 규모 수치는 **500+ 앱**(`sources/openmausbot-readme.md` 98행, 제3자 README)과 **250+ 통합**(`sources/hitchhikers-guide-to-agentic-ai-roitman-2026.md` 31354행, 시점이 더 이름)뿐이다. 1,000+는 위키로 확인할 수 없다 | 약 |
| n8n-mcp(노드 DB) + n8n-skills | 위키에 없음 | n8n은 `sources/compositional-skill-routing-gao-2026.md` 412행 표의 "n8n-server"와 `sources/agentic-misalignment-lynch-2025.md`의 n8n 인용뿐이다. n8n-mcp, n8n-skills, 노드 DB는 0건 | 약(무관) |

- 앞선 조사에도 Docker MCP Gateway, Composio, n8n-mcp는 없다. 셋 모두 발표 전에 직접 확인해야 한다.
- Composio 수치는 출처마다 250+ → 500+ → (발표) 1,000+로 커진다. 시점 차이일 수 있으니 기준일을 함께 적어야 한다(추론).

## 9. 앞선 조사 이후 바뀐 점

| 대상 | 판정 | 근거 | 강도 |
|---|---|---|---|
| Google Workspace CLI: 스킬 95개 = 서비스 44 · 페르소나 10 · 레시피 41, 매시간 생성 | 위키에 없음 (앞선 조사와는 일치) | 위키에는 스킬 이름 `gws-gmail`이 연구 사례로(`sources/from-skill-text-to-skill-structure-liang-2026.md` 1887행), `gws`가 메일 CLI 예시로(`sources/hermes-proactive-radar-readme.md` 74행) 나올 뿐이다. 개수와 생성 주기는 없다. 앞선 조사 §3-2가 코드로 확인한 값(서비스 44, 페르소나 10, 레시피 41, 합계 95, `cron: "0 * * * *"`)과 발표 수치는 **일치**한다 | 약(위키), 앞선 조사=코드 |
| KiCad MCP: 도구 263개 · 21개 카테고리 · `search_tools` | 위키에 없음 (앞선 조사와는 일치) | 위키의 KiCad는 Agents' Last Exam 과제 이름(`sources/agents-last-exam-sun-2026.md` 4101·4542행)뿐이다. 앞선 조사 §4-3: 263개 / 21개 카테고리 / `search_tools`·`get_category_tools`가 발표와 **일치**한다(README 기준) | 약(무관), 앞선 조사=README |
| HyperFrames Studio: 렌더 전에 사람이 검토 | 위키에 없음 / 앞선 조사에도 없음 | `hyperframes`, `heygen` 0건. 앞선 조사 §1-2는 `packages/studio`가 있다는 것만 적었고, 사람이 렌더 전에 검토하는 흐름은 확인하지 않았다 | — |

---

## 요약표

| 항목 | 판정 | 근거 | 강도 |
|---|---|---|---|
| 1a Karpathy LLM Wiki 공개 형태·날짜 | 맞음: gist, 2026-04-04 | `sources/llm-wiki-karpathy-2026.md` | 강 |
| 1b 반응 규모 | 위키에 없음(별·포크 "5,000+" 표시만, HN 없음) | `sources/llm-wiki-karpathy-2026.md` | 강(하한값만) |
| 1c 코드 없는 idea file | 맞음 | `sources/llm-wiki-karpathy-2026.md` | 강 |
| 1d 3계층(원본/위키/스키마 CLAUDE.md·AGENTS.md) | 맞음 | `sources/llm-wiki-karpathy-2026.md`, `wiki/concepts/llm-wiki.md` | 강 |
| 1e 3동작 ingest/query/lint | 맞음 | 같음 | 강 |
| 1f 소스 1개 → 10–15쪽 | 맞음("might", 예시) | `sources/llm-wiki-karpathy-2026.md` | 강 |
| 1g index.md 카탈로그 / log.md 시간순 | 맞음 | 같음 | 강 |
| 1h 커지면 qmd(BM25+벡터, CLI+MCP) | 맞음(선택 사항, LLM 재순위·온디바이스 추가) | 같음, `.claude/skills/wiki/SKILL.md` | 강 |
| 1i "RAG는 매번 재검색 / 위키는 한 번 컴파일·갱신" 대비 | 맞음(원문 표현과 거의 같음, RAG 대체는 아님) | 같음 | 강 |
| 2 Archify 전체 | 위키에 없음 | — | — |
| 3a Cloudflare 도구 3개 docs/search/execute | 위키에 없음 | (앞선 조사 §4-1: 도구 3개, 이름 미기재) | — |
| 3b Code Mode 개념(코드 작성 → 결과만 반환) | 맞음(개념 수준) | `wiki/concepts/programmatic-tool-calling.md`, `sources/advanced-tool-use-anthropic-2025.md` | 중 |
| 3c Cloudflare Code Mode 자체 | 위키에 없음(이름만 언급) | `sources/advanced-tool-use-anthropic-2025.md` 473행, `wiki/sources/the-bitter-lesson-of-tool-calling-patel-2026.md` | 약 |
| 4 Playwright CLI·Chrome DevTools CLI+스킬 | 위키에 없음(MCP 사용 사례만) | `sources/antigravity-docs-2026-11-18/browser.md`, `sources/pi-mono.md` | 약 |
| 5 Marketing Skills 약 70개 단일 파일 CLI | 위키에 없음(앞선 조사는 스킬 53개, 개수 불일치) | — | — |
| 6 humanizer(blader) | 위키에 없음(위키의 humanizer는 사용자 본인의 한국어 스킬) | `wiki/queries/avoiding-hard-to-read-ai-prose-and-other-languages.md` | 약(다른 대상) |
| 7 앱 제어 MCP = 앱 안 서버 + 얇은 중계 | 위키에 없음(개념 분류만, Blender·Ableton은 앞선 조사가 코드 확인) | `sources/advances-in-agentic-computer-graphics-liu-2026.md` | 약 |
| 8a Docker MCP Gateway | 위키에 없음(일반 게이트웨이 패턴만) | `wiki/queries/mcp-server-architecture-patterns.md` | 약 |
| 8b Composio 1,000+ / 메타 도구 / 인증 | 수치는 위키에 없음(위키는 500+·250+), 메타 도구·OAuth는 맞음 | `sources/cline-codebase-study-2026-11-18.md`, `sources/openmausbot-readme.md`, `wiki/sources/copilotkit-opendots-codebase-study-2026.md` | 약 |
| 8c n8n-mcp + n8n-skills | 위키에 없음 | — | — |
| 9a Google Workspace CLI 95 = 44·10·41, 매시간 | 위키에 없음(앞선 조사 코드 확인값과 일치) | `sources/from-skill-text-to-skill-structure-liang-2026.md`(이름만) | 약 |
| 9b KiCad MCP 263·21·search_tools | 위키에 없음(앞선 조사 README 값과 일치) | `sources/agents-last-exam-sun-2026.md`(무관) | 약 |
| 9c HyperFrames Studio 렌더 전 사람 검토 | 위키에 없음, 앞선 조사에도 없음 | — | — |

## 인용한 경로 (모두 `ls`로 존재 확인)

- `CLAUDE.md`
- `.claude/skills/wiki/SKILL.md`
- `sources/llm-wiki-karpathy-2026.md`
- `wiki/sources/llm-wiki-karpathy-2026.md`
- `wiki/concepts/llm-wiki.md`
- `wiki/comparisons/knowledge-wiki-quickstart-vs-llm-wiki.md`
- `wiki/index.md`
- `wiki/log.md`
- `sources/advanced-tool-use-anthropic-2025.md`
- `wiki/sources/the-bitter-lesson-of-tool-calling-patel-2026.md`
- `wiki/concepts/programmatic-tool-calling.md`
- `wiki/queries/main-components-of-top-agent-harnesses.md`
- `wiki/sources/opencode-codebase-study-2026.md`
- `wiki/sources/pi-codebase-study-2026.md`
- `sources/pi-mono.md`
- `wiki/sources/pi-coding-agent-zechner-2025.md`
- `wiki/entities/google-antigravity.md`
- `sources/antigravity-docs-2026-11-18/browser.md`
- `sources/beyond-domains-reusing-web-skills-he-2026.md`
- `wiki/queries/avoiding-hard-to-read-ai-prose-and-other-languages.md`
- `sources/advances-in-agentic-computer-graphics-liu-2026.md`
- `wiki/sources/advances-in-agentic-computer-graphics-liu-2026.md`
- `sources/agents-last-exam-sun-2026.md`
- `wiki/queries/mcp-server-architecture-patterns.md`
- `sources/mcp-server-architecture-patterns-rodrigues-2026.md`
- `wiki/sources/kwant-codebase-study-2026.md`
- `sources/cline-codebase-study-2026-11-18.md`
- `wiki/sources/cline-codebase-study-2026.md`
- `wiki/sources/copilotkit-opendots-codebase-study-2026.md`
- `sources/openmausbot-readme.md`
- `sources/hitchhikers-guide-to-agentic-ai-roitman-2026.md`
- `sources/compositional-skill-routing-gao-2026.md`
- `sources/agentic-misalignment-lynch-2025.md`
- `sources/from-skill-text-to-skill-structure-liang-2026.md`
- `sources/hermes-proactive-radar-readme.md`
- 위키 밖: `/private/tmp/claude-501/s/991269208717/scratchpad/agent-skills-mcp-by-domain.md` (앞선 조사)
