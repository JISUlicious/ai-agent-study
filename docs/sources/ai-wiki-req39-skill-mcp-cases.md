# 출처 사본: ai-wiki 요청 39(skill · MCP 독창 사례)

ai-wiki 세션이 2026-12-08에 보낸 답(scratchpad의 agent-skills-mcp-by-domain.md)의 사본입니다. scratchpad는 지워질 수 있어 옮겼습니다.
같은 날 다른 세션이 보낸 평가 · 관측성 질문도 "요청 39"로 불려, 이 문서에서는 "요청 39(skill · MCP 사례)"로 구분합니다.
정리본은 [../skill-mcp-creative-cases.md](../skill-mcp-creative-cases.md)입니다.

---

## Agent Skills·MCP 독창적 활용 사례 조사 (분야별 대표 포함)

### 조사 방법

- 기준일: 2026-12-08. 수치는 모두 이날 직접 조회했다.
- GitHub 별 수: `gh api repos/OWNER/REPO --jq .stargazers_count`. 이름이 바뀐 저장소는 API가 돌려준 현재 이름으로 적었다(예: `ahujasid/blender-mcp` → `ahujasid/mcp-for-blender`).
- 저장소 구조: `gh api repos/O/R/git/trees/HEAD?recursive=1`로 파일 목록을 받아 세고, 핵심 파일(SKILL.md, README, 생성 스크립트)은 `contents` API로 직접 읽었다.
- HN: Algolia(`hn.algolia.com/api/v1/search?tags=story`, `/items/{id}`)에서 점수와 댓글 수를 확인했다.
- 레지스트리: npm 주간 다운로드(`api.npmjs.org/downloads/point/last-week`, 2026-11-30~12-06), PyPI 주간 다운로드(pypistats `recent`), skills.sh 누적 설치 수(skills.sh 첫 페이지에 실린 리더보드 데이터).
- 증거 수준: **코드** = 저장소 파일·README를 직접 읽음 / **2차** = 다른 글이나 README의 자기 주장만 근거로 함.
- 확인하지 못한 값은 "확인 못 함"으로 적었다. 추정치는 넣지 않았다.
- 선정 기준: 별 1,000개 이상. 그보다 적으면 HN 반응이나 레지스트리 수치가 커야 넣었다.

> 레지스트리 수치 해석 주의: skills.sh 상위권에는 `101-skills/superpowers`, `magentosh/superpowers`, `qu-skills/superpowers`처럼 같은 스킬 네 개(ai-image-generation, twitter-automation 등)를 거의 같은 설치 수(각 약 93만~113만)로 올린 복제 저장소가 여럿 있다. `lllllllama/RigorPilot-Skills`는 별이 491개인데 스킬당 설치 수가 약 51만이다. 설치 수만으로 인기를 판단하면 안 되고, 별 수·HN과 교차 확인해야 한다.

---

### 1부. 독창적 활용 사례 (본문)

#### 유형 1. 스킬 하나(또는 묶음)가 앱 수준 기능 전체를 구현

##### 1-1. godogen: 스킬 두 개로 게임·영상·3D 제작
- 저장소: https://github.com/htdt/godogen (커뮤니티) · ★ 7,580 · HN "Show HN: Claude Code skills that build complete Godot games" 337점·댓글 205(2026-03-16)
- 하네스: Claude Code, Codex, Antigravity
- **무엇이 독창적인가**: 처음에는 무거운 오케스트레이션이었다. 문서에 따르면 PLAN.md 분해자, STRUCTURE.md 설계자, 작업별 서브에이전트, Gemini가 참조 이미지와 비교해 스크린샷을 채점하는 단계, 828줄 GDScript 레퍼런스와 Godot 클래스 문서 860쪽이 들어 있었다. 모델이 좋아지면서 이것을 "에이전트가 스스로 알아내기 어려운 빌딩 블록"만 남기고 걷어냈다. 스킬 설계가 모델 성능에 맞춰 줄어든 기록이 남아 있는 드문 사례다.
- **어떻게 구현했나**: 파일은 25개다. `skills/engine-guide/`(SKILL.md + godot·bevy·babylon·threejs·html별 하위 문서와 headless 캡처 방법)와 `skills/asset-gen/`(SKILL.md + `api.md`·`motion.md` + `scripts/asset_gen.py`·`grid_slice.py`·`find_loop_frame.py`·`loop_audio.py`)으로 나뉜다. asset-gen은 이미지(GPT-Image), 로컬 GPU 3D·TTS(별도 저장소 godogen_assets), Blender, 유료 API 가운데 하나를 사용자의 예산 지시("free", "local only")에 따라 고른다. 설치는 `npx skills add htdt/godogen` 한 줄이다.
- 증거: 코드

##### 1-2. HyperFrames (HeyGen): HTML을 영상으로 만드는 프레임워크 + 스킬 29개 + 블록 레지스트리
- 저장소: https://github.com/heygen-com/hyperframes (벤더 공식) · ★ 97,107 · skills.sh `hyperframes-cli` 1,860,376 / `hyperframes` 1,831,368 / `media-use` 1,735,197 · HN 확인 못 함
- 하네스: Claude Code, Codex, Cursor, Gemini CLI. `.claude-plugin`, `.codex-plugin`, `.cursor-plugin`, `gemini-extension.json`이 모두 있다.
- **무엇이 독창적인가**: 에이전트가 영상 편집기를 쓰는 것이 아니라 HTML·CSS·JS로 장면을 쓰고, 결정적(deterministic) 렌더러가 MP4로 굽는다. 스킬은 "영상 문법"을 가르친다. `reverse-any-video`, `remotion-to-hyperframes`, `style-sampling`처럼 기존 영상을 분석해 다시 만드는 스킬도 있다.
- **어떻게 구현했나**: 파일 11,527개짜리 모노레포다(`packages/studio`·`cli`·`producer`·`engine`). `skills/hyperframes/assets/frame-presets/<이름>/`마다 `FRAME.md`, `caption-skin.html`, `frame-showcase.html`이 들어 있어 스타일 프리셋을 파일로 고른다. `registry/blocks/*/SKILL.md`처럼 **레지스트리 블록 하나하나가 자체 SKILL.md를 가진다**. `hyperframes-registry` 스킬이 블록을 찾아 설치한다.
- 증거: 코드

##### 1-3. UI/UX Pro Max: CSV 지식베이스와 검색 엔진을 스킬 안에 넣음
- 저장소: https://github.com/nextlevelbuilder/ui-ux-pro-max-skill (커뮤니티) · ★ 160,549 · skills.sh `ui-ux-pro-max` 497,123 · npm `ui-ux-pro-max-cli` 주 22,161
- 하네스: README 기준 16종 이상(Claude Code, Cursor, Windsurf, Copilot, Kiro, Codex, Gemini CLI, OpenCode, Trae 등)
- **무엇이 독창적인가**: 디자인 규칙을 문서로 읽히지 않고 **로컬 검색 도구로 조회**하게 했다. 스타일 80종, 팔레트 194개, 폰트 페어링 74개, UX 가이드라인 141개가 들어 있다. SKILL.md는 "가장 작은 검색 모드부터 고르라"는 쿼리 계약(query contract)을 정의한다.
- **어떻게 구현했나**: `.claude/skills/ui-ux-pro-max/data/`에 `styles.csv`, `colors.csv`, `typography.csv`, `ui-reasoning.csv`와 `stacks/` 아래 스택별 CSV 24개(react, swiftui, flutter, wpf, threejs…)가 있다. 에이전트는 `python scripts/search.py "<query>" --domain <d> | --design-system | --stack`을 호출하고, 결과에 맞는 부분만 `references/quick-reference.md`에서 골라 읽는다. 외부 의존성이 없는 Python이다.
- 증거: 코드

##### 1-4. Anthropic 문서 스킬(docx·pptx·xlsx·pdf): OOXML을 직접 다루는 파이프라인
- 저장소: https://github.com/anthropics/skills (벤더 공식) · ★ 205,534 · skills.sh pptx 273,242 / pdf 246,545 / docx 234,331 / xlsx 214,031
- 하네스: Claude.ai, Claude Code, API. `npx skills`로 다른 하네스에도 설치된다.
- **무엇이 독창적인가**: 라이브러리 API로 문서를 만드는 데서 그치지 않는다. 변경 추적(redlining), 댓글, 테마를 OOXML XML 수준에서 조작하고 스키마로 검증한다.
- **어떻게 구현했나**: `skills/docx/scripts/`에 `accept_changes.py`, `comment.py`, `merge_runs.py`, `templates/comments*.xml`이 있다. `scripts/office/`는 `soffice.py`(LibreOffice 변환), `validate.py`, `validators/{docx,pptx,redlining}.py`로 구성된다. docx·pptx·xlsx 폴더에 XSD 스키마 파일이 모두 117개 번들되어 있다. 같은 `office/` 헬퍼가 docx와 pptx 스킬에 복제되어 있어 스킬마다 독립 실행된다.
- 증거: 코드

##### 1-5. K-Dense Scientific Agent Skills: 과학 DB 80개 조회를 스킬 하나로
- 저장소: https://github.com/K-Dense-AI/scientific-agent-skills (커뮤니티·기업, 옛 이름 claude-scientific-skills) · ★ 59,868 · 관련 arXiv 논문 HN 2점(2609.00065) · skills.sh 확인 못 함
- 하네스: Claude Code, Codex 등. `AGENTS.md`와 `plugin.json`이 있다.
- **무엇이 독창적인가**: 스킬 177개, 파일 2,780개, 스크립트 776개 규모다. 특히 `database-lookup` 하나가 공개 DB 80개(PubMed·AlphaFold·BindingDB·Addgene·BEA·AlphaVantage…)의 엔드포인트를 `references/<db>.md`로 갖고 있다. "재현 가능한 조회 계약 정의 → 권위 있는 DB 선택 → 해당 reference만 읽기 → 서버 측/로컬 필터 분리 → 페이지네이션 대조" 절차를 강제한다. API 응답을 "신뢰할 수 없는 데이터"로 다루라고 명시한다.
- **어떻게 구현했나**: `skills/rdkit/`는 `references/*.md` 6개와 `scripts/molecular_properties.py`·`similarity_search.py`·`substructure_filter.py`로 되어 있다. `skills/scanpy/assets/`에는 `analysis_template.py`와 `gene_signatures.json`이 있다. 저장소 루트의 `scan_skills.py`·`scan_pr_skills.py`로 PR마다 스킬을 검사한다.
- 증거: 코드

---

#### 유형 2. 이식성: 같은 스킬을 여러 하네스에서 실행

##### 2-1. Impeccable: 원본 하나에서 하네스별 폴더 25개 이상을 생성
- 저장소: https://github.com/pbakaus/impeccable (커뮤니티) · ★ 123,579 · skills.sh `impeccable` 468,256 · HN 확인 못 함
- 하네스: README에 Claude Code, Cursor, Codex CLI, Copilot, Devin, Replit, Gemini CLI, Grok Build, OpenCode, Antigravity, Kiro, Trae, Rovo Dev, Qoder, Mistral Vibe, Pi, Hermes 등 20종 이상이 나열되어 있다.
- **무엇이 독창적인가**: 루트에 `.claude`, `.cursor`, `.agents`, `.grok`, `.gemini`, `.opencode`, `.kiro`, `.trae`, `.trae-cn`, `.qoder`, `.pi`, `.omp`, `.hermes`, `.devin`, `.rovodev`, `.vibe`, `.veto`, `.dsh`가 있고, 폴더마다 파일이 63~69개로 거의 같다. 스킬에 그치지 않고 **훅(hook)**도 함께 이식한다. 에이전트가 UI 파일을 고칠 때마다 Rust로 짠 슬롭 탐지기(`crates/`)가 돌고, 그 결과가 "완료" 선언 전에 에이전트에게 돌아간다.
- **어떻게 구현했나**: 원본은 `skill/`과 `plugin/`에 있다. `scripts/build.js`와 `scripts/lib/root-commands-sync.mjs`가 하네스별 디렉터리를 생성한다. 하네스마다 훅 승인 절차가 다르다(Codex `/hooks`, Grok `--trust`)는 점도 README에 정리되어 있다. git submodule로 들여와 링크하는 방식도 지원한다.
- 증거: 코드(빌드 스크립트 내용 자체는 파일명만 확인)

##### 2-2. Obsidian 공식 스킬: 매니페스트 5종을 플러그인 하나로
- 저장소: https://github.com/obsidianmd/obsidian-skills (벤더 공식, 옛 kepano/obsidian-skills) · ★ 57,123 · skills.sh obsidian-markdown 103,497 / obsidian-cli 92,128 / obsidian-bases 88,151
- **무엇이 독창적인가**: 파일 29개짜리 작은 저장소가 이식성 매니페스트의 표준형을 보여준다. `plugins/obsidian/` 하나에 `.claude-plugin/plugin.json`, `.cursor-plugin/plugin.json`, `.antigravity-plugin/plugin.json`, `gemini-extension.json`, 범용 `plugin.json`을 나란히 둔다. 루트에는 `.claude-plugin`, `.cursor-plugin`, `.agents/plugins` 마켓플레이스 파일이 따로 있다.
- **어떻게 구현했나**: 스킬 본문(SKILL.md 7개)은 하나만 두고 매니페스트만 여러 개 둔다. Obsidian Markdown·Bases·JSON Canvas 형식 규칙과 `defuddle`(웹 → 마크다운) 스킬이 들어 있다.
- 증거: 코드

##### 2-3. context-mode: 훅 + MCP + 스킬을 하네스 11종에 이식
- 저장소: https://github.com/mksglu/context-mode (커뮤니티) · ★ 35,034 · npm `context-mode` 주 53,764 · HN "MCP server that reduces Claude Code context consumption by 98%" 570점(2026-02-28, item 47193064)
- **무엇이 독창적인가**: 도구 출력이 컨텍스트에 들어가기 전에 가로챈다. 출력은 로컬 샌드박스에서 실행해 SQLite(`~/.context-mode/<project>/context.db`)에 색인하고, 에이전트에는 필요한 조각만 돌려준다. "Code Mode" 단계에서는 에이전트가 데이터를 읽는 대신 짧은 스크립트를 쓰고, 그 출력만 컨텍스트에 들어간다. README가 밝힌 자체 벤치 결과는 출력 10KB 이상인 36건의 중앙값 기준 99.4% 축소다(2차).
- **어떻게 구현했나**: `.claude-plugin/plugin.json`, `.codex-plugin/{plugin,hooks,mcp}.json`, `gemini-extension.json`, `plugins/claude-code/.zcode-plugin/` 등이 있다. 하네스별로 훅 설정과 MCP 설정 파일을 따로 둔다. 벤치마크용 `bench/`(177개 파일)와 `e2e/`(251개)가 있다.
- 증거: 코드(성능 수치는 2차)

> 기존 보고서와 겹치는 이식성 사례: superpowers의 매니페스트 10종, wshobson/agents 어댑터. 이번에는 새 사례 위주로 골랐다.

---

#### 유형 3. 배포·확장: 자가 설치·버전 동기화·스킬 생성 스킬·조합

##### 3-1. `npx skills` (Vercel): 스킬 패키지 매니저
- 저장소: https://github.com/vercel-labs/skills (벤더) · ★ 42,728 · npm `skills` 주 **5,298,215** · skills.sh `find-skills` 4,718,334(리더보드 1위)
- **무엇이 독창적인가**: README 기준 80개 하네스(OpenCode, Claude Code, Codex, Cursor 외 75종)를 감지해 설치 경로를 맞춰 준다. `skills-lock.json` 버전 2는 설치된 파일의 `computedHash`와 Git 커밋을 기록한다. 그래서 `install --frozen-lockfile`로 CI에서 재현할 수 있다. `skills sync`는 **npm 패키지 안에 들어 있는 스킬을 의존성 버전과 함께 링크**한다(예: `npm i -D agent-browser` 후 `npx skills sync`). 라이브러리 버전과 스킬 버전이 따로 놀던 문제를 패키지 매니저 수준에서 해결한다.
- **어떻게 구현했나**: `src/agents/definitions.ts`·`detect.ts`·`installer.ts`가 하네스를 정의·감지·설치한다. `src/commands/add/{pipeline,targets,well-known}.ts`가 설치 파이프라인이다. `npx skills use <repo>@<skill> --agent claude-code`는 스킬로 프롬프트를 만들어 해당 에이전트를 바로 띄운다. godogen·mcp2cli·HyperFrames가 모두 이 CLI를 공식 설치 경로로 안내한다.
- 증거: 코드

##### 3-2. Google Workspace CLI (`gws`): CLI가 자기 메타데이터에서 스킬을 매시간 자동 생성
- 저장소: https://github.com/googleworkspace/cli (구글 조직 저장소) · ★ 32,661 · HN "Google Workspace CLI" 953점·댓글 285(2026-03-05) · npm `@googleworkspace/cli` 주 49,721 · skills.sh gws-gmail 89,004
- **무엇이 독창적인가**: 스킬을 손으로 쓰지 않는다. `gws generate-skills`가 CLI의 clap 명령 메타데이터와 Google Discovery 문서에서 SKILL.md를 **생성**한다. GitHub Actions가 **매시간**(`cron: "0 * * * *"`) 돌면서 API 변경을 스킬에 반영한다. 생성 결과는 서비스 스킬 44개(gws-*), 페르소나 10개, 레시피 41개로, 모두 95개다. 위험한 메서드(`drive files delete`, `emptyTrash`, `people batchDeleteContacts` 등)는 `BLOCKED_METHODS`로 스킬 생성 단계에서 제외된다.
- **어떻게 구현했나**: `crates/google-workspace-cli/src/generate_skills.rs`가 `registry/personas.toml`과 `recipes.toml`을 `include_str!`로 읽어 들인다. `.github/workflows/generate-skills.yml`과 `publish-skills.yml`이 생성과 배포를 맡는다. `docs/skills.md`는 "Auto-generated, do not edit"이다. Gemini CLI용 `gemini-extension.json`도 있다.
- 증거: 코드

##### 3-3. Lark/飞书 CLI: 벤더 CLI + 스킬 34개 + "스킬 만드는 스킬"
- 저장소: https://github.com/larksuite/cli (벤더 공식) · ★ 18,331 · skills.sh lark-doc 513,303 등. `open.feishu.cn` 출처 스킬도 lark-doc 975,710 등 상위권 · HN 확인 못 함
- **무엇이 독창적인가**: `lark-skill-maker`는 사용자가 飞书 API 작업을 새 SKILL.md로 묶도록 돕는 **메타 스킬**이다. 우선순위 규칙("Shortcut > 등록된 API > `api` 직접 호출")과 `lark-cli schema <service.resource.method>`로 파라미터를 조회하는 절차를 가르친다. `lark-workflow-meeting-summary`·`standup-report` 같은 워크플로 스킬도 CLI와 함께 배포한다.
- **어떻게 구현했나**: `skills/lark-*/SKILL.md` 34개가 있다. 프런트매터의 `metadata.requires.bins: ["lark-cli"]`로 의존 바이너리를 선언한다.
- 증거: 코드

##### 3-4. google/agents-cli: 파이썬 패키지 안에 스킬을 넣어 CLI 버전과 동기화
- 저장소: https://github.com/google/agents-cli (구글) · ★ 6,534 · skills.sh google-agents-cli-* 각 약 61.8만~62.1만
- **무엇이 독창적인가**: 스킬 원본이 `src/google/agents/cli/skills/data/<skill>/SKILL.md`, 즉 **PyPI 패키지 내부**에 있다. CLI를 업그레이드하면 그 버전에 맞는 스킬이 따라온다. `extensions/claude/`와 `extensions/langchain/` 템플릿에는 생성된 에이전트 프로젝트용 `.agents/skills/`가 들어 있어, CLI가 스캐폴딩한 프로젝트에도 스킬이 심어진다.
- **어떻게 구현했나**: 루트 `skills/`(scaffold·adk-code·eval·deploy·publish·observability·workflow 7종)와 패키지 내부 사본이 함께 있다.
- 증거: 코드

##### 3-5. skill-creator (Anthropic): 평가 루프를 갖춘 메타 스킬
- 저장소: https://github.com/anthropics/skills/tree/main/skills/skill-creator (공식). `anthropics/claude-plugins-official`(★ 49,380)에도 플러그인으로 있다 · skills.sh 454,491 · HN "Improving skill-creator: Test, measure, and refine Agent Skills" 2점
- **무엇이 독창적인가**: 스킬을 "작성"하는 데서 끝나지 않고 **평가-개선 루프**를 돌린다. 서브에이전트 정의(`agents/grader.md`, `comparator.md`, `analyzer.md`)로 결과를 채점·비교하고, `scripts/improve_description.py`로 트리거 정확도를 높이도록 description을 고친다.
- **어떻게 구현했나**: `scripts/run_eval.py`, `run_loop.py`, `aggregate_benchmark.py`, `generate_report.py`, `package_skill.py`, `quick_validate.py`가 있고, `eval-viewer/viewer.html`과 `generate_review.py`가 사람용 리뷰 화면을 만든다. 스킬 하나에 서브에이전트, 스크립트, HTML 뷰어가 함께 들어 있다.
- 증거: 코드

> 참고: claude-mem(★ 122,149, `.claude-plugin`·`.codex-plugin`·`.cursor-plugin`·`.grok-plugin`·`.qoder-plugin`)은 훅 + MCP + 스킬로 세션 기억을 만든다. caveman(★ 125,449, skills.sh 669,704)은 "스킬 + 로컬 프록시"로 출력 토큰을 줄인다. 둘 다 스킬이 별도 프로세스(워커·프록시)를 함께 배포한다는 점이 조합형의 예다. 증거: 코드(구조만), 효과는 2차.

---

#### 유형 4. 독창적 MCP: 개발 밖 도구 조작, 도구 수 축소, MCP→CLI, 코드 모드

##### 4-1. Cloudflare MCP + Codemode: 엔드포인트 2,500개를 약 1,000토큰으로
- 저장소: https://github.com/cloudflare/mcp (공식, ★ 1,245), 런타임 https://github.com/cloudflare/agents (★ 6,245) · npm `@cloudflare/codemode` 주 **1,144,913** · HN Cloudflare 블로그 "Code Mode: the better way to use MCP" 84점(2025-09-27). 관련 Show HN 87점, Anthropic "Code execution with MCP" 39점
- **무엇이 독창적인가**: 도구 수천 개를 노출하지 않고 도구 3개만 두며, 모델이 TypeScript를 써서 샌드박스 Worker에서 실행한다. README 표에 따르면 네이티브 MCP 전체 스키마는 2,594개 도구에 약 117만 토큰이고, 코드 모드는 3개 도구에 약 1,100토큰이다(벤더 수치).
- **어떻게 구현했나**: `createCodemodeRuntime({ctx, executor, connectors})` → 모델에는 `codemode({code})` 도구 하나만 보인다. 코드 안에서 `codemode.search()`·`describe()`로 API를 찾고 커넥터 함수를 호출한다. 승인·감사 로그 같은 상태는 런타임이 맡는다(`docs/codemode/{runtime,approvals,connectors}.md`).
- 증거: 코드(토큰 수치는 벤더 주장)

##### 4-2. mcp2cli / MCPorter: MCP를 CLI·스킬로 바꿔 컨텍스트 절약
- mcp2cli: https://github.com/knowsuchagency/mcp2cli (커뮤니티) · ★ 2,452 · HN "Show HN: Mcp2cli – One CLI for every API, 96-99% fewer tokens" 146점·댓글 100 · PyPI 확인 못 함(pypistats 오류)
- MCPorter: https://github.com/openclaw/mcporter (커뮤니티, 옛 steipete/mcporter) · ★ 5,150 · npm `mcporter` 주 **378,194** · HN 5점
- **무엇이 독창적인가**: mcp2cli는 MCP·OpenAPI·GraphQL을 **런타임에 코드 생성 없이** CLI로 만든다. 그리고 그 사용법을 담은 스킬을 함께 배포한다(`npx skills add knowsuchagency/mcp2cli`). "이 OpenAPI로 스킬을 만들어 줘"라는 요청도 처리한다. MCPorter는 `generate-cli`로 특정 서버 전용 CLI를 만들고, `emit-ts`로 타입이 있는 TS 클라이언트를 만든다. 에이전트가 MCP 서버를 연결하는 대신 셸에서 호출하게 된다.
- **어떻게 구현했나**: 두 도구 모두 `list`(서버의 도구 시그니처를 TS 스타일로 출력)와 `call server.tool key=value`를 기본으로 한다. 설정은 JSONC와 환경변수 플레이스홀더, OAuth를 지원한다.
- 증거: 코드(README)

##### 4-3. KiCad MCP: 도구 263개를 키워드로 찾게 함
- 저장소: https://github.com/mixelpixx/KiCAD-MCP-Server (커뮤니티) · ★ 3,835 · HN 관련 글 2~3점(반응 작음)
- **무엇이 독창적인가**: PCB 설계(회로도, 배치·배선, ERC·DRC, JLCPCB 부품·제조 출력)를 KiCad 공식 IPC API와 `kicad-cli`로 조작한다. 도구 263개를 21개 카테고리로 나누고 `search_tools`·`get_category_tools`로 **필요할 때만 찾게** 해 컨텍스트 폭증을 막는다. Freerouting 자동 배선기(Java/Docker/Podman)와 연동하고, Claude용 스킬도 번들한다.
- **어떻게 구현했나**: `gui_driver_plugin/plugins/{driver,listener}.py`(KiCad 안에서 도는 플러그인), `download_jlcpcb.py`, OS·하네스별 설정 예시 `config/*.json`(claude-desktop, opencode, vscode).
- 증거: 코드(README)

##### 4-4. 창작 도구 조작: Blender·Ableton·FreeCAD·Unity
| 이름 | 저장소 | ★ | 기타 지표 | 구현 요지 |
|---|---|---|---|---|
| MCP for Blender | https://github.com/ahujasid/mcp-for-blender (커뮤니티) | 37,763 | HN 54점(2025-03). 2026-08 "maintainer GitHub account hacked" 24점 | `addon.py`가 Blender 안에서 소켓 서버를 열고, `src/blender_mcp/`가 MCP 쪽을 맡는다. `execute_blender_code`로 bpy 전체에 접근하고, `look`으로 렌더 결과를 본다. Poly Haven·Sketchfab 자산 검색, Meshy·Tripo·Hunyuan3D 생성, World Labs 가우시안 월드를 지원한다. 설치기가 Claude Desktop·Code·Codex·Cursor·VS Code·OpenCode·Antigravity를 찾아 설정한다. `safe_mode.py`, `consent_prompt.py`, 텔레메트리 제어가 있다. |
| Ableton MCP | https://github.com/ahujasid/ableton-mcp | 3,518 | HN "Show HN: Ableton Live MCP" 123점·79댓글 | Ableton MIDI Remote Script(`AbletonMCP_Remote_Script/__init__.py`)가 DAW 안에서 소켓 서버가 된다. `MCP_Server/dataset/`에는 `consent.py`, `recorder.py`, `trajectory_decorator.py`, `supabase_client.py`가 있다. 동의를 받은 뒤 작업 궤적을 수집하는 구조로 보인다(코드명 기준, 동작은 확인 못 함). |
| FreeCAD MCP | https://github.com/neka-nat/freecad-mcp | 3,635 | PyPI `freecad-mcp` 주 29,982 | `addon/FreeCADMCP/` 워크벤치 애드온 + `src/freecad_mcp/{freecad_client,headless,http_transport}.py`. `examples/cantilever_fem.py`처럼 FEM 해석까지 다룬다. |
| Unity MCP | https://github.com/CoplayDev/unity-mcp | 16,507 | PyPI `mcpforunityserver` 주 45,678 | `MCPForUnity/Editor/`(C# 에디터 패키지) + `Server/`(Python MCP). `CustomTools/RoslynRuntimeCompilation/`로 런타임에 C#을 컴파일해 도구를 확장한다. |
- 증거: 코드(파일 구조), 일부 기능은 README

##### 4-5. GitHub MCP 서버: 툴셋으로 도구 수 줄이기
- 저장소: https://github.com/github/github-mcp-server (공식) · ★ 35,055 · npm(구 `@modelcontextprotocol/server-github`) 주 113,002 · HN 6~10점
- **요지**: `--toolsets repos,issues,...` / `GITHUB_TOOLSETS`, `--tools`로 도구를 허용 목록 방식으로 노출한다. 툴셋 단위에 도구뿐 아니라 Resources·Prompts도 함께 묶인다. 벤더 MCP의 "도구 다이어트" 표준 패턴이다.
- 증거: 코드(README)

---

#### 유형 5. 개발 밖 분야의 깊은 활용 (과학·금융·법률·마케팅)

##### 5-1. Claude for Financial Services: 같은 원본에서 플러그인과 Managed Agent 둘 다 배포
- 저장소: https://github.com/anthropics/financial-services (공식) · ★ 41,728 · HN "Claude for Financial Services" 213점·114댓글(2025-07-15)
- **무엇이 독창적인가**: 직무 이름을 붙인 에이전트 10종(Pitch Agent, Earnings Reviewer, Model Builder, GL Reconciler, Month-End Closer, KYC Screener 등)이 각각 **자체 완결 플러그인**이다. 같은 원본이 Claude Managed Agents 템플릿(`managed-agent-cookbooks/`의 `agent.yaml`, leaf-worker 서브에이전트)으로도 배포된다. LSEG·S&P Global 파트너 플러그인과 Microsoft 365 추가 기능 설치 도구도 있다.
- **어떻게 구현했나**: `plugins/agent-plugins/<agent>/.claude-plugin/plugin.json`, `plugins/vertical-plugins/`(`/comps`, `/dcf`, `/earnings` 명령 + MCP 커넥터), `plugins/partner-built/`. `scripts/sync-agent-skills.py`가 공용 스킬을 에이전트 플러그인에 복사해 자체 완결성을 유지한다. SKILL.md는 112개다.
- 증거: 코드

##### 5-2. Claude for Legal: 실무 분야별 플러그인 + 콜드스타트 인터뷰
- 저장소: https://github.com/anthropics/claude-for-legal (공식) · ★ 10,197 · HN "Claude for Legal" 225점·193댓글(2026-05-14)
- **무엇이 독창적인가**: 플러그인마다 **첫 실행 인터뷰**로 팀의 플레이북을 배워 `CLAUDE.md` 실무 프로필을 만들고, 모든 스킬이 그 프로필을 읽는다. 상거래·개인정보·고용·소송·IP·AI 거버넌스·로스쿨·리걸 클리닉 등 분야별 플러그인과 Ironclad·DocuSign·iManage·Everlaw·CourtListener MCP 커넥터, 감시형 Managed Agent(갱신·송사 기록·규제 피드 감시)가 있다.
- **어떻게 구현했나**: `<practice>-legal/.claude-plugin/plugin.json` 10여 개, SKILL.md 151개, `external_plugins/cocounsel-legal/`(타사), `managed-agent-cookbooks/`.
- 증거: 코드

##### 5-3. marketingskills: 스킬 53개 + 마케팅 SaaS 연동 레퍼런스
- 저장소: https://github.com/coreyhaines31/marketingskills (커뮤니티) · ★ 65,015 · skills.sh copywriting 281,439 / seo-audit 279,047 · HN 4점
- **무엇이 독창적인가**: 카피라이팅·CRO·SEO·이메일·가격 정책 등 기능 스킬과 함께, `tools/integrations/`에 Ahrefs·Amplitude·Apollo·Clay·Beehiiv·Brevo·Calendly 등 서비스별 `.md`(사용법)와 `.js`(호출 코드) 쌍을 둔다. 스킬이 필요한 연동 문서만 골라 읽는 점진적 공개 구조다. `evals/`와 `tests/`(180개)로 스킬을 회귀 테스트한다.
- **어떻게 구현했나**: `.claude-plugin`, `.codex-plugin`, `.agents/plugins/marketplace.json`, `AGENTS.md`, `validate-skills.sh`.
- 증거: 코드

##### 5-4. claude-seo: 서브에이전트 20개 + 데이터 확장 11종
- 저장소: https://github.com/AgriciDaniel/claude-seo (커뮤니티) · ★ 35,078 · HN 확인 못 함
- **요지**: `agents/seo-*.md` 20개(technical·schema·geo·local·backlinks·sxo·drift…)가 병렬로 감사를 나눠 맡는다. `extensions/`에는 Ahrefs·DataForSEO·Firecrawl·Bing Webmaster·PostHog·Matomo·SE Ranking·Shopify·Unlighthouse·Profound·이미지 생성(banana) 연동 모듈이 있다. 스크립트 313개, 테스트 206개다.
- 증거: 코드(구조)

---

### 2부. 분야별 대표 (분야당 1~2개)

표기: ★ = 2026-12-08 GitHub 별, 주간 = npm/PyPI 지난주 다운로드, s.sh = skills.sh 누적 설치. 공식 = 벤더가 운영.

| 분야 | MCP 대표 | 스킬 대표 |
|---|---|---|
| 1 개발 | context7 https://github.com/upstash/context7 (공식) ★66,056, npm 주 1,566,033 | mattpocock/skills https://github.com/mattpocock/skills ★342,029, s.sh grill-me 1,678,573 · obra/superpowers ★334,457 |
| 2 브라우저·검색 | Playwright MCP https://github.com/microsoft/playwright-mcp (공식) ★40,696, npm 주 **11,236,580** · Chrome DevTools MCP (공식) ★61,763, npm 주 3,264,435, HN 604점 | agent-browser https://github.com/vercel-labs/agent-browser ★55,816, npm 주 3,226,242, s.sh 1,911,478 · (검색) firecrawl-mcp ★8,016, npm 주 72,535 |
| 3 디자인·프런트 | Figma-Context-MCP https://github.com/GLips/Figma-Context-MCP (커뮤니티) ★16,404, npm 주 146,653. 참고: HN "Figma restricts MCP access to whitelisted clients" 189점 | Impeccable ★123,579 · UI/UX Pro Max ★160,549 (1부) |
| 4 오피스 문서 | excel-mcp-server https://github.com/haris-musa/excel-mcp-server ★4,413, PyPI 주 71,948 · markitdown(MCP 포함) https://github.com/microsoft/markitdown ★200,261, markitdown-mcp PyPI 주 68,328 | anthropics/skills docx·pptx·xlsx·pdf (1부) |
| 5 데이터·DB | MCP Toolbox for Databases https://github.com/googleapis/mcp-toolbox (공식) ★17,156 · Supabase MCP https://github.com/supabase/mcp ★3,038, npm 주 138,800 · postgres-mcp ★3,525, PyPI 주 132,510 | supabase/agent-skills ★3,204, s.sh postgres-best-practices 512,556 |
| 6 클라우드·DevOps | GitHub MCP ★35,055 · Cloudflare MCP(코드 모드) ★1,245 · awslabs/mcp ★10,004 · Sentry `@sentry/mcp-server` npm 주 279,886(저장소가 getsentry/toolkit으로 옮겨짐, ★990) | microsoft/azure-skills https://github.com/microsoft/azure-skills ★1,699, s.sh 스킬당 약 72만~83만 · cloudflare/skills ★3,612 |
| 7 보안·리버싱 | ida-pro-mcp https://github.com/mrexodia/ida-pro-mcp ★13,716 · GhidraMCP https://github.com/LaurieWired/GhidraMCP ★12,201 | trailofbits/skills https://github.com/trailofbits/skills ★8,704 |
| 8 협업·생산성 | Notion MCP https://github.com/makenotion/notion-mcp-server (공식) ★4,742, npm 주 416,881 · mcp-atlassian https://github.com/sooperset/mcp-atlassian ★6,192, PyPI 주 296,823 | Google Workspace CLI 스킬 ★32,661 · Lark CLI 스킬 ★18,331 (1부) |
| 9 지식·기억 | MCP 공식 memory 서버 https://github.com/modelcontextprotocol/servers ★92,635, npm 주 204,828 · mem0 ★70,180 | claude-mem ★122,149 · obsidian-skills ★57,123 |
| 10 글쓰기·마케팅·SEO | (대표 MCP 없음. dataforseo MCP는 ★264로 기준 미달) | marketingskills ★65,015 · claude-seo ★35,078 · humanizer https://github.com/blader/humanizer ★78,058 |
| 11 금융·커머스 | Stripe https://github.com/stripe/ai (공식) ★2,117, `@stripe/mcp` npm 주 23,322, s.sh stripe-best-practices 106,811 · Shopify `@shopify/dev-mcp` npm 주 124,337(저장소 Shopify/Shopify-AI-Toolkit ★663) | anthropics/financial-services ★41,728 (1부) |
| 12 과학·연구·의료·법률 | arxiv-mcp-server https://github.com/blazickjp/arxiv-mcp-server ★3,332, PyPI 주 25,753 | K-Dense scientific-agent-skills ★59,868 · claude-for-legal ★10,197 (1부) |
| 13 미디어·3D·게임 | MCP for Blender ★37,763 · Unity MCP ★16,507 | HyperFrames ★97,107 · remotion-dev/skills https://github.com/remotion-dev/skills ★8,956, s.sh 1,027,277 · godogen ★7,580 |
| 14 기기·홈·모바일 | ha-mcp https://github.com/homeassistant-ai/ha-mcp ★8,344, PyPI 주 170,777 · mobile-mcp https://github.com/mobile-next/mobile-mcp ★11,176, npm 주 65,111 · Windows-MCP https://github.com/CursorTouch/Windows-MCP ★12,581, PyPI 주 37,089 | (기준을 넘는 대표 스킬 확인 못 함) |

#### ⚠ 약관·인증 위험 (선정에서 제외)
- **korotovsky/slack-mcp-server** (★1,917): "stealth mode"에서 브라우저 세션 토큰(`xoxc`/`xoxd`)을 쓴다. 봇 설치나 권한 승인 없이 접근하는 방식이다.
- **stickerdaniel/linkedin-mcp-server** (★4,421): 본인의 브라우저 로그인 세션으로 LinkedIn을 자동화한다. LinkedIn 자동화 금지 조항과 충돌할 위험이 있다.
- **JimLiu/baoyu-skills** (★28,275): `baoyu-danger-gemini-web`은 "reverse-engineered Gemini Web API"를 쓰고, `post-to-x`·`post-to-weibo`는 CDP로 브라우저를 조작해 게시한다.
- **jacob-bd/gemini-notebook-mcp-cli** (★6,687), **xpzouying/xiaohongshu-mcp** (★17,559): 공식 API가 아닌 웹 세션 자동화다(README 기준 세부 인증 방식은 일부만 확인).
- skills.sh 상위권의 `antibrow/anti-detect-browser-skills`(탐지 회피 브라우저·다계정 격리), `liarjsdev` 스텔스 지문 스킬, `twitter-automation`·`reddit-automation` 복제본: 봇 탐지 우회나 플랫폼 약관 위반 위험이 있다.

---

### 분야별 분포에서 보이는 것

1. **MCP가 강한 분야**: 실행 상태가 있는 외부 시스템이다. 브라우저(Playwright MCP 주 1,124만, Chrome DevTools 주 326만), SaaS 데이터(Notion·Atlassian·Sentry), DB, 창작 도구(Blender·Unity·Ableton·KiCad), 기기(Home Assistant·모바일·Windows)가 여기에 든다. 공통점은 "살아 있는 프로세스나 계정에 연결해야 한다"는 것이다.
2. **스킬이 강한 분야**: 절차·취향·전문 지식이 핵심인 곳이다. 디자인 취향(Impeccable·UI/UX Pro Max), 개발 방법론(mattpocock·superpowers), 마케팅·SEO, 문서 형식(OOXML), 과학·금융·법률 워크플로가 그렇다. 별 수 상위권(10만 이상)은 대부분 스킬 저장소다.
3. **벤더 공식화 흐름**: 2025년에는 커뮤니티 MCP가 먼저 나오고 벤더가 따라왔다(Figma·Supabase·GitHub·Notion·Stripe·Sentry 공식 서버). 2026년 하반기에는 벤더가 **CLI + 스킬**을 함께 배포하는 쪽으로 옮겨 가고 있다. Google Workspace CLI, Lark CLI, google/agents-cli, microsoft/azure-skills, cloudflare/skills, firecrawl/cli, playwright-cli, sentry-cli 스킬이 skills.sh 상위권에 올라 있다. 금융·법률은 Anthropic이 직접 "플러그인 = 스킬 + MCP 커넥터 + Managed Agent" 묶음으로 배포한다.
4. **MCP의 컨텍스트 비용이 설계를 바꾸고 있다**: 대응은 세 갈래다. (a) 서버 쪽에서 도구를 줄인다(GitHub 툴셋, KiCad `search_tools`). (b) 코드 모드를 쓴다(Cloudflare `@cloudflare/codemode` 주 114만, context-mode). (c) MCP를 CLI·스킬로 바꾼다(mcp2cli HN 146점, MCPorter 주 37.8만). 세 경우 모두 "도구 스키마를 매 턴 넣지 않는다"는 방향이다.
5. **스킬 배포의 인프라화**: `npx skills`(주 530만 다운로드, 80개 하네스)가 사실상의 패키지 매니저가 됐다. 잠금 파일 해시, npm 의존성 안 스킬 동기화, 하네스별 매니페스트 다중 배치(obsidian 5종, impeccable 25종 이상)가 표준 관행으로 자리 잡는 중이다. 한편 skills.sh 설치 수에는 복제 저장소의 부풀림이 분명히 보이므로, 인기 지표로 쓸 때는 별 수·HN과 교차 확인해야 한다.

---

### 출처

- GitHub 저장소(본문 각 항목 URL). 별 수는 `gh api repos/...`(2026-12-08), 파일 구조는 git trees API로 확인
- skills.sh 리더보드: https://skills.sh/
- npm 다운로드 API: https://api.npmjs.org/downloads/point/last-week/{pkg}
- PyPI 통계: https://pypistats.org/api/packages/{pkg}/recent
- HN Algolia: https://hn.algolia.com/api/v1/search , 개별 글 예시
  - godogen Show HN: https://news.ycombinator.com/item?id=47400868
  - context-mode: https://news.ycombinator.com/item?id=47193064
  - mcp2cli: https://news.ycombinator.com/item?id=47305149
  - Google Workspace CLI: https://news.ycombinator.com/item?id=47255881
  - Chrome DevTools MCP: https://news.ycombinator.com/item?id=47390817
  - Claude for Financial Services: https://news.ycombinator.com/item?id=44576312
  - Claude for Legal: https://news.ycombinator.com/item?id=48141234
  - Ableton Live MCP: https://news.ycombinator.com/item?id=47999656
  - Cloudflare Code Mode: https://news.ycombinator.com/item?id=45399204
  - Figma MCP 제한: https://news.ycombinator.com/item?id=49922729
  - Simon Willison "Claude Skills are awesome, maybe a bigger deal than MCP" 738점: https://news.ycombinator.com/item?id=45619537
- Cloudflare Code Mode 블로그: https://blog.cloudflare.com/code-mode/
- Anthropic "Code execution with MCP": https://www.anthropic.com/engineering/code-execution-with-mcp
