# 출처 사본: Skills · MCP 독창 사례 구현 구조 (analysis-docs) 2/2

[analysis-docs-skill-mcp-cases.md](analysis-docs-skill-mcp-cases.md)에서 이어집니다(300줄을 넘어 나눔).

---

### 5. 유형 4 — MCP 독창 사례

#### D1. Cloudflare MCP — API 전체를 도구 두 개로 (Code Mode)

- **저장소**: [cloudflare/mcp](https://github.com/cloudflare/mcp) · Cloudflare 공식 · ★1,245 · HN: 이 패턴으로 만든 Show HN 87점, Code Mode 소개 글 15점
- **독창적인 점**: 엔드포인트 2,500개짜리 API를 도구 2개(`search`, `execute`), 약 1k 토큰으로 연다. README의 비교로는 OpenAPI 명세 원문이 약 200만 토큰, 엔드포인트마다 도구를 만들면 약 24.4만 토큰이다.
  명세는 서버에 두고, 모델이 JS로 `spec.paths`를 검색한 다음 `cloudflare.request()`를 부르는 코드를 써서 보낸다. 결과는 한 번에 약 6k 토큰으로 자른다.
  OAuth 범위가 모자라 거부되면 그 범위를 더해 다시 인가하라고 클라이언트에 요청한다.
- **구현**: 명세에서 생성한 `src/generated/`(2,183개 파일)와 `src/tools/`가 있고, 모델이 쓴 코드는 Workers 샌드박스에서 돈다. MCP Apps UI(`src/mcp-apps/`)와 D1 Studio(`src/d1-studio/`) 폴더도 있다.
- **근거**: 파일 확인 (README, 트리)
- **보안**: Check Point Research(2026-08)가 Code Mode와 Workers 밑의 런타임 workerd에서 메모리 손상 취약점 5건을 찾았다. 그중 2건은 Critical이다. Cloudflare 운영 환경은 고쳤고, 직접 호스팅하는 workerd는 v1.20260619.1 이상으로 올려야 한다.

#### D2. Docker MCP Gateway — 에이전트가 MCP 서버를 실행 중에 붙인다

- **저장소**: [docker/mcp-gateway](https://github.com/docker/mcp-gateway) · Docker 공식 · ★1,664
- **독창적인 점**: `dynamic-tools` 기능을 켜면 게이트웨이가 관리 도구 5개를 더한다. 에이전트는 `mcp-find`로 카탈로그를 검색하고 `mcp-add`로 서버를 붙인다. 처음부터 모든 서버를 띄워 둘 필요가 없다.
  `code-mode` 도구는 여러 서버의 도구를 JS 함수로 묶은 사용자 정의 도구를 만든다.
  카탈로그 전체를 동적으로 열려면 정책 규칙이 있어야 한다. `--servers`로 고정하면 동적 도구는 꺼진다.
- **구현**: `pkg/gateway/dynamic_mcps.go`, `pkg/gateway/codemode.go`, `pkg/codemode/`. 사양은 `docs/feature-specs/dynamic_servers.md`.
- **근거**: 파일 확인

#### D3. mcporter · UTCP code-mode — MCP를 CLI와 함수로 바꾼다

- **[openclaw/mcporter](https://github.com/openclaw/mcporter)** (커뮤니티, ★5,150): `mcporter generate-cli`가 MCP 서버 하나를 전용 CLI로 만들고, `emit-ts`는 타입이 있는 클라이언트를 만든다.
  `createServerProxy()`는 도구 이름을 camelCase 함수로 바꿔 코드에서 부르게 한다. Cursor, Claude Code, Codex, Windsurf, opencode, VS Code의 MCP 설정을 가져온다. 근거: 문서(README).
- **[UTCP code-mode](https://github.com/universal-tool-calling-protocol/code-mode)** (커뮤니티, ★1,762): 도구 수백 개 대신 TypeScript를 실행하는 도구 하나(`callToolChain`)를 준다. 그 코드 안에서 MCP·UTCP 도구를 부른다. 근거: 문서.

#### D4. Composio — 툴킷 1,000개를 메타 도구로

- **저장소**: [ComposioHQ/composio](https://github.com/ComposioHQ/composio) · 상용 오픈소스 · ★31,494
- **독창적인 점**: 세션을 사용자 단위로 만들고, 기본으로 메타 도구만 준다. 메타 도구로 앱 도구를 찾고, 인증하고, 실행하므로 도구 정의 수백 개를 컨텍스트에 싣지 않는다. 같은 기능을 `composio` CLI로도 쓴다.
- **근거**: 문서(README). 기존 문서 [MCP 다분야 도구 관리 가이드](../mcp/MCP_다분야_도구관리_가이드.md)의 라우터(메타도구) 패턴과 같은 계열이다.

#### D5. 비개발 도구를 조종하는 MCP

공통 구조: **앱 안에 플러그인이나 스크립트가 로컬 소켓·HTTP 서버를 열고, MCP 서버는 얇은 중계**만 한다.

| 이름 | ★ · HN | 독창적인 점 | 구현 (파일 확인) |
|---|---|---|---|
| [mcp-for-blender](https://github.com/ahujasid/mcp-for-blender)(옛 blender-mcp) | 37,763 · 54점 | 에셋 라이브러리와 3D 생성 서비스까지 연결했다. MCP Apps로 채팅 안에 뷰포트를 띄우고, 객체를 클릭하면 다음 메시지에 붙는다 | `addon.py`가 Blender 안에서 소켓 서버를 연다(9876, 인증 없음). `src/blender_mcp/apps/viewport.html`. Claude·Codex plugin은 wheel을 동봉한다 |
| [ableton-mcp](https://github.com/ahujasid/ableton-mcp) | 3,518 · 102점, 57점 | 오디오 분석 모듈을 둔다(파일 이름 기준 라우드니스·스펙트럼·리듬·조성·스테레오). 학습 데이터셋 기록은 기본 꺼짐이고, MCP elicitation으로 한 번 동의를 묻는다 | Live 안의 Remote Script + `MCP_Server/ears/`·`dataset/` |
| [cursor-talk-to-figma-mcp](https://github.com/grab/cursor-talk-to-figma-mcp) | 7,149 · — | 레이아웃을 읽어 주기만 하는 [Framelink](https://github.com/GLips/Figma-Context-MCP)(★16,404)와 달리 캔버스를 직접 고친다 | Figma 플러그인(`code.js`·`ui.html`) ↔ WebSocket 중계(`socket.ts`) ↔ MCP 서버 |
| [GhidraMCP](https://github.com/LaurieWired/GhidraMCP) | 12,201 · 41점 | 역공학 도구를 LLM이 조작한다. 헤드리스 백엔드도 있다 | Java 확장이 HTTP 서버를 열고 Python MCP가 중계. 별도 구현 [bethington/ghidra-mcp](https://github.com/bethington/ghidra-mcp)는 도구 110개로 HN 298점 |

같은 구조의 다른 사례(메타데이터만 확인): [CoplayDev/unity-mcp](https://github.com/CoplayDev/unity-mcp) ★16,507 · [mrexodia/ida-pro-mcp](https://github.com/mrexodia/ida-pro-mcp) ★13,716 · [Coding-Solo/godot-mcp](https://github.com/Coding-Solo/godot-mcp) ★6,943 · [samuelgursky/davinci-resolve-mcp](https://github.com/samuelgursky/davinci-resolve-mcp) ★4,644 · [neka-nat/freecad-mcp](https://github.com/neka-nat/freecad-mcp) ★3,635 · [robotmcp/ros-mcp-server](https://github.com/robotmcp/ros-mcp-server) ★1,554(ROS 로봇).

---

### 6. 유형 5 — 비개발 분야

#### E1. Scientific Agent Skills — 과학 skill 177개, 참조 문서로 깊게 나눈다

- **저장소**: [K-Dense-AI/scientific-agent-skills](https://github.com/K-Dense-AI/scientific-agent-skills)(옛 claude-scientific-skills) · 커뮤니티(회사) · ★59,868
- **독창적인 점**: `database-lookup` skill 하나에 공개 DB별 참조 문서 82개가 딸려 있다. AlphaFold, ChEMBL, ClinVar, ClinicalTrials, Census, BLS, Alpha Vantage 등이다.
  `SKILL.md`는 어떤 DB를 고를지와 재현 가능한 조회 규칙만 담고, 고른 DB의 참조 문서만 연다. progressive disclosure를 가장 깊게 쓴 사례로 볼 만하다.
  저장소 전체 skill 보안 검사(`scan_skills.py`)는 LLM으로 돌린다. 내용이 바뀌지 않은 skill은 지난 결과를 재사용한다.
- **구현**: `skills/` 177개 `SKILL.md`, Python 스크립트 518개, `plugin.json`, `AGENTS.md`. 임상 보고서, 학회 템플릿, ISO 준비도 skill도 있다.
- **근거**: 파일 확인

#### E2. Knowledge Work Plugins — 도구 대신 분류 자리표시자

- **저장소**: [anthropics/knowledge-work-plugins](https://github.com/anthropics/knowledge-work-plugins) · Anthropic 공식 · ★37,711
- **독창적인 점**: 법무, 재무, 영업, 마케팅, 인사, 고객지원, 바이오 연구, 소상공인 등 직무별 plugin이다. skill 본문에 특정 제품 대신 `~~CLM`, `~~e-signature`, `~~cloud storage` 같은 분류 자리표시자를 쓴다.
  `CONNECTORS.md`가 분류별 기본 서버와 대안을 적고, `cowork-plugin-customizer` skill이 조직이 실제로 쓰는 도구로 채운다. 예를 들어 법무 plugin(skill 9개)은 계약 검토, NDA 분류, 컴플라이언스 점검을 한다.
- **근거**: 파일 확인 (`legal/CONNECTORS.md`, 트리)

#### E3. Marketing Skills — CLI가 없는 도구에 CLI를 만들어 준다

- **저장소**: [coreyhaines31/marketingskills](https://github.com/coreyhaines31/marketingskills) · 커뮤니티 · ★65,015
- **독창적인 점**: 자체 CLI가 없는 마케팅 플랫폼(Ahrefs, Amplitude, ActiveCampaign 등)용으로 의존성 없는 단일 파일 Node CLI 약 70개를 싣는다. skill이 MCP 없이 셸로 부른다.
  `tools/REGISTRY.md`는 도구마다 연동 방법(API·MCP·CLI·SDK)을 정리한다. 후원사 도구는 표시해 공개하되, 후원이 추천을 바꾸지 못한다는 규칙(`PARTNERS.md`)을 둔다.
- **구현**: `tools/clis/*.js`, `tools/integrations/`(132개 파일), `tests/clis/`. 전환 추적, 광고, AI 검색 최적화, 마케팅 계획 skill이 이 도구들을 부른다.
- **근거**: 파일 확인

#### E4. 공식 도메인 skill 셋

- **[obsidianmd/obsidian-skills](https://github.com/obsidianmd/obsidian-skills)** (Obsidian 공식, ★57,128): 앱 회사가 자기 열린 형식(Obsidian Markdown, Bases, JSON Canvas)을 skill로 가르친다. 파일 29개로 작다. 근거: 트리.
- **[anthropics/healthcare](https://github.com/anthropics/healthcare)** (★472, 스타 기준 미달이지만 공식이라 넣음): FHIR, ICD-10-CM, 사전 승인(prior-auth), 시술 코딩, 청구 사기 탐지, 임상 노트 추출 skill과 `.mcp.json`. 근거: 트리.
- **[anthropics/life-sciences](https://github.com/anthropics/life-sciences)** (★676, 같은 이유로 넣음): `clinical-trial-forecast`는 등록된 임상시험 하나의 성공 확률을 몬테카를로 모델과 근거 장부(claim ledger)로 낸다.
  `binder-gauntlet`은 설계한 단백질 결합체를 독립 재예측으로 검증하는 skill이다. 용도 선언 문서 `DECLARED-USE-CASE.md`를 함께 둔다(내용은 읽지 않음). 근거: 파일 확인(frontmatter).
- **교육**: 1,000★ 넘는 교육 특화 skill·MCP는 찾지 못했다.

---

### 7. 뺀 것(약관 위험)과 보안 주의

**약관 위험이라 소개에서 뺀 것**

- baoyu-skills의 `baoyu-danger-gemini-web`(브라우저 쿠키로 Gemini 웹을 쓴다), `baoyu-danger-x-to-markdown`, `baoyu-post-to-x/weibo/wechat`(웹 UI 자동화로 게시). 저자도 앞의 둘에 `danger` 접두어를 붙였다.
- [PleasePrompto/notebooklm-skill](https://github.com/PleasePrompto/notebooklm-skill)(★7,809, 보관됨): 브라우저 자동화로 NotebookLM 웹을 조작한다.

**보안 주의**

- Blender MCP 관리자의 GitHub 계정이 탈취됐다는 HN 글이 있다(2026-08-10, 24점). 상세는 확인하지 않았다. 앱 안 소켓 서버에 인증이 없다는 점은 README에 적혀 있다.
- Cloudflare Code Mode 밑의 workerd 취약점은 D1에 적었다. code mode가 안전한지는 결국 샌드박스에 달려 있다는 사례다.
- ableton-mcp의 데이터셋 기록은 동의하면 프롬프트·MIDI·트랙 이름까지 공개 데이터셋으로 나갈 수 있다. 기본은 꺼져 있다.
- [gsd-build/get-shit-done](https://github.com/gsd-build/get-shit-done)(★64,073)은 보관 상태다(마지막 푸시 2026-05-31). 약관 문제가 아니라 상태 정보로 적어 둔다.

---

### 8. 사례에서 보이는 패턴 (해석)

1. **판단은 skill, 실행은 스크립트·MCP.** Kami가 가장 분명하다. 같은 실행부를 skill 스크립트와 MCP 서버 두 가지로 열어, skill을 지원하지 않는 클라이언트도 엔진을 쓴다.
2. **도구가 자기 skill을 생성한다.** gws(`generate-skills`), Chrome DevTools(`generate-cli`), spec-kit(하니스별 생성기)은 skill을 손으로 유지하지 않는다. 그래서 버전이 어긋날 일이 적다.
3. **버전 맞춤은 패키지 매니저에 맡긴다.** skills-npm 규약과 `skills sync`, `playwright-cli install --skills`는 라이브러리 버전과 skill 버전을 같은 설치 단계에 묶는다.
4. **skill에 검색 엔진이나 DB를 넣는다.** UI/UX Pro Max의 BM25, n8n-mcp의 노드 DB, K-Dense의 DB별 참조 문서가 그렇다. 본문은 짧게 두고 필요한 행만 꺼낸다.
5. **hook이 MCP나 skill로 길을 돌린다.** context-mode는 거부 메시지에 대신 부를 호출을 적고, planning-with-files는 종료를 막는다. claude-mem은 hook으로 기록하고 MCP로 회상한다.
6. **도구 수를 줄이는 세 갈래.** 코드 실행(Cloudflare·Docker·UTCP), 메타 도구(Composio·Docker `mcp-find`), CLI 전환(Playwright·mcporter)이다. 셋 다 도구 정의를 컨텍스트에 미리 싣지 않는다는 점이 같다.
7. **이식은 복사, 생성, 색인 세 방식이다.** 폴더에 복사(planning-with-files·vercel skills), 형식별 생성(spec-kit·UI/UX Pro Max), AGENTS.md 색인(openskills·HF)으로 나뉜다. hook까지 옮기는 것은 spec-kit과 BMAD 어댑터 정도다.

### 9. 확인하지 못한 것

- HN 점수는 Algolia 검색 결과다. 제목이 다르게 올라간 글은 놓쳤을 수 있다. "확인 못 함"은 반응이 없다는 뜻이 아니다.
- 스타 수는 2026-12-08 값이다. 몇몇 저장소는 이름이 바뀌었다(blender-mcp → mcp-for-blender, claude-scientific-skills → scientific-agent-skills, oh-my-opencode → oh-my-openagent, everything-claude-code → ECC).
- oh-my-openagent의 어댑터 코드, ECC 구조, Composio·mcporter·UTCP 내부, n8n-mcp 내부 코드는 읽지 않았다.
- Code Mode 취약점은 Check Point 글의 앞부분만 읽었다.

### 변경 이력

- 2026-12-08: 처음 작성. 5개 유형, 25개 항목(저장소 40여 개), 근거 수준 표기
