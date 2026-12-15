# CLI와 맞물린 Skill 사례 조사 (발표 "CLI-linked Skills" 절용)

- 확인일: 2026-12-15
- 확인 방법: `gh api repos/...` (저장소 메타데이터, git tree, contents API로 SKILL.md와 README를 받아 base64 디코드)
- 제외: Google Workspace CLI, playwright-cli, Chrome DevTools MCP의 CLI, Marketing Skills (coreyhaines31)
- 아래 내용은 직접 받아 본 파일에 근거한다. 받아 본 파일에서 확인하지 않은 내용은 (추론)으로 표시했다.

---

## 조건에 맞는 사례

### 1. GitHub CLI (`gh`) — cli/cli

- 저장소: https://github.com/cli/cli (기본 브랜치 `trunk`)
- 별 수: 47,552 (2026-12-15 확인)
- CLI 이름: `gh`
- Skill 위치: `skills/gh/SKILL.md` (같은 폴더의 `references/*.md`를 필요할 때 읽게 함). 스킬 관리용 `skills/gh-skill/SKILL.md`도 있음.
- frontmatter: `name: gh`, description은 "Use for any GitHub task with `gh`, including issues, PRs, JSON output..."로 시작
- 맞물리는 방식:
  - CLI 저장소가 스킬을 직접 싣는다. README의 "Agent skills" 절은 내장 명령 `gh skill install cli/cli gh --scope user`로 설치하고, `gh` 릴리스 뒤에는 `gh skill update gh`로 갱신하라고 안내한다.
  - 스킬 본문은 에이전트 환경(non-TTY)에서 쓸 규칙을 준다. 예를 들어 `--no-pager`를 넘기지 말 것, 목록 기본값이 30개이니 `-L N`을 줄 것, `--json`+`--jq`를 쓸 것.
- 참고: `gh skill`(별칭 `gh skills`)은 GitHub 저장소의 Agent Skill 전반을 install/preview/update하는 명령이다. 로컬 `gh 2.92.0`의 help에 "(preview)"로 표시된다. cloudflare/skills README도 `gh skill install cloudflare/skills`를 설치 방법 중 하나로 소개한다.
- 확인 못 한 점: `gh skill install`이 스킬을 정확히 어느 경로에 설치하는지, 어느 버전부터 `skills/gh`가 들어갔는지.

### 2. agent-browser — vercel-labs/agent-browser

- 저장소: https://github.com/vercel-labs/agent-browser
- 별 수: 56,288 (2026-12-15 확인)
- CLI 이름: `agent-browser` (Rust 네이티브 CLI, CDP로 Chrome 제어)
- Skill 위치: `skills/agent-browser/SKILL.md` (stub). 실제 내용은 `skill-data/core/SKILL.md`, `skill-data/electron/SKILL.md`, `skill-data/slack/SKILL.md` 등 10개 폴더에 있음.
- frontmatter: `name: agent-browser`, description은 "Browser automation CLI for AI agents."로 시작, `allowed-tools: Bash(agent-browser:*)`
- 맞물리는 방식:
  - 설치되는 SKILL.md는 의도적으로 얇은 "discovery stub"이다. 본문은 어떤 명령도 실행하기 전에 `agent-browser skills get core`로 실제 사용 안내를 CLI에서 받아 오라고 지시한다.
  - 즉 사용법은 CLI가 자기 버전에 맞게 내준다. 스킬은 거기로 가는 길만 알려 준다. README도 같은 설명을 하고, 스킬 설치는 `npx skills add vercel-labs/agent-browser`로 안내한다. CLI 설치는 `npm i -g agent-browser && agent-browser install`.
  - 용도별 하위 스킬도 `agent-browser skills get electron`이나 `slack`, `dogfood` 같은 식으로 CLI에서 꺼낸다. `agent-browser skills list`로 목록을 본다.
- 확인 못 한 점: `skills get`이 내주는 내용이 저장소의 `skill-data/` 파일과 똑같은지 (같은 내용을 바이너리에 넣는 것으로 보이지만 (추론)).

### 3. Hugging Face `hf` CLI — huggingface/skills

- 저장소: https://github.com/huggingface/skills
- 별 수: 11,503 (2026-12-15 확인)
- CLI 이름: `hf` (`huggingface_hub`에 포함. 예전 `huggingface-cli`를 대체)
- Skill 위치: `skills/hf-cli/SKILL.md`
- frontmatter: `name: hf-cli`, description은 "Requires a terminal. Hugging Face Hub CLI (`hf`)..."로 시작
- 맞물리는 방식:
  - 본문 첫 줄이 "Generated with `huggingface_hub v2.7.0`"이다. CLI 버전에서 생성한 명령 목록으로 보인다 (생성 절차 자체는 확인 안 함). 명령 이름만 나열하고, 처음 쓰는 명령은 `hf <command> --help`부터 실행하며 "Do not guess flags"라고 지시한다.
  - 설치 명령도 적혀 있다 (`curl -LsSf https://hf.co/cli/install.sh | bash -s`). 시작 절차는 `hf auth whoami`로 로그인부터 확인하는 것이다.
  - 반대 방향도 있다. CLI에 `hf skills` 하위 명령(`add`, `list`, `preview`, `update`)이 있다. README에 따르면 플러그인 마켓플레이스에는 `hf-cli` 하나만 올리고, 나머지 워크플로 스킬은 `hf skills add <skill-name>`으로 설치하게 했다.
- 확인 못 한 점: `hf skills add`가 설치하는 경로, 생성 스크립트의 위치.

### 4. Cloudflare Wrangler / `cf` — cloudflare/skills

- 저장소: https://github.com/cloudflare/skills
- 별 수: 3,679 (2026-12-15 확인)
- CLI 이름: `wrangler`, 새 통합 CLI `cf` (1.0 GA로 표기)
- Skill 위치: `skills/wrangler/SKILL.md`, `skills/cf-cli/SKILL.md`
- frontmatter:
  - `name: wrangler`, description은 "Run or troubleshoot Wrangler CLI commands in existing projects..."로 시작
  - `name: cf-cli`, description은 "Cloudflare's official cf CLI (1.0, generally available)..."로 시작
- 맞물리는 방식:
  - 두 스킬이 언제 어떤 CLI를 쓸지 나눈다. wrangler 스킬은 `wrangler.toml/json(c)`이 있는 기존 프로젝트에만 쓰고, 새 프로젝트는 `cf` 쪽으로 넘긴다. `cf migrate`는 사용자 승인 뒤에만 실행하라고 한다.
  - 둘 다 외운 플래그에 기대지 말라고 한다. wrangler 스킬은 프로젝트에 설치된 `wrangler --help`와 `config-schema.json`, 문서 링크 표를 쓰게 하고, cf-cli 스킬은 `cf cli search`, `cf schema`, `--dry-run`을 쓰게 한다.
  - 스킬이 CLI를 직접 설치하지는 않는다. Wrangler가 의존성에 없으면 설치 가이드를 따라 로컬에 추가하라고 하고, 기존 lockfile을 존중하라고 한다.
  - 설치 경로는 README 기준으로 plugin marketplace, `npx skills add`, `gh skill install cloudflare/skills` 세 가지다.
- 확인 못 한 점: `cf` CLI 자체가 스킬을 내장하거나 설치하는 명령이 있는지.

### 5. Firecrawl CLI — firecrawl/cli

- 저장소: https://github.com/firecrawl/cli
- 별 수: 708 (2026-12-15 확인). 별도 저장소 firecrawl/skills(198개)는 워크플로 스킬 모음이다.
- CLI 이름: `firecrawl` (npm 패키지 `firecrawl-cli`)
- Skill 위치: `skills/firecrawl/SKILL.md` (진입점). 명령별로 `skills/firecrawl-scrape/`, `firecrawl-search/`, `firecrawl-crawl/`, `firecrawl-map/`, `firecrawl-interact/` 등 13개 SKILL.md가 있음.
- frontmatter: `name: firecrawl`, description은 "Any live-web task via the Firecrawl CLI..."로 시작, `allowed-tools: Bash(firecrawl *)`, `Bash(npx firecrawl-cli *)`
- 맞물리는 방식:
  - CLI가 스킬 설치를 맡는다. README 기준으로 `npx -y firecrawl-cli@latest init -y --browser` 한 줄이 CLI 전역 설치, 인증, 감지된 코딩 에이전트용 공유 스킬 설치를 한꺼번에 한다. 스킬 묶음은 `firecrawl setup core|build|workflows`로 나눠 깔 수도 있다.
  - 스킬 본문은 search, scrape, map, crawl, monitor, interact 순으로 넘어가는 단계와 "필요 → 명령" 표를 준다. 시작 점검은 `firecrawl --status`, 세부 옵션은 `--help`로 본다.
- 확인 못 한 점: "shared skills directory"의 실제 경로, 하위 스킬의 내용 전부.

### (예비) Obsidian CLI — obsidianmd/obsidian-skills

- 저장소: https://github.com/obsidianmd/obsidian-skills. `kepano/obsidian-skills`로 요청하면 이 저장소로 리다이렉트된다.
- 별 수: 58,829 (2026-12-15 확인)
- CLI 이름: `obsidian` (Obsidian 설치 프로그램에 포함). Headless 동기화·게시용은 `ob` (npm `obsidian-headless`).
- Skill 위치: `plugins/obsidian/skills/obsidian-cli/SKILL.md`, `plugins/obsidian/skills/obsidian-headless/SKILL.md`
- frontmatter: `name: obsidian-cli`, description은 "Interact with Obsidian vaults using the Obsidian CLI..."로 시작
- 맞물리는 방식:
  - 실행 전에 `obsidian help`로 CLI가 있는지 보게 한다. 없으면 켜는 방법을 안내하되 이름이 같은 npm 패키지 `obsidian-cli`는 설치하지 말라고 한다.
  - CLI가 실패해도 종료 코드 0을 내므로 `Error:`로 시작하는 출력을 읽으라고 한다. 이 밖에 `name=value` 파라미터 문법, `content=` 안의 `\n` 변환 함정도 다룬다.
  - headless 스킬은 `ob`가 없으면 `npm install -g obsidian-headless` 설치를 제안하게 한다.
  - 스킬 설치는 README 기준으로 claude/codex plugin marketplace나 `npx skills add`로 한다.
- 확인 못 한 점: `obsidian` CLI가 스킬을 직접 설치하는 명령이 있는지.

---

## 조건에 안 맞거나 부분만 맞는 후보

| 후보 | 결과 | 이유 |
|---|---|---|
| stripe/ai (`skills/stripe-projects/SKILL.md`, 별 2,134) | 부분 해당 | `allowed-tools`에 `Bash(stripe projects *)`가 있고 Stripe CLI 경로(`stripe projects`)를 다루며, CLI가 없으면 설치를 제안하라고 한다. 다만 같은 스킬이 Stripe MCP 경로도 함께 다루고 본문 앞부분은 MCP 설명이 많다. "CLI를 가르치는 스킬"의 대표 예로는 약하다. 나머지 스킬(best-practices, docs 등)은 CLI 중심이 아니다. |
| supabase/agent-skills (`skills/supabase/SKILL.md`, 별 3,238) | 부분 해당 | 본문에 "## Supabase CLI" 절이 있다 (`supabase <group> --help`, `supabase db query`는 v2.79.0 이상 필요 같은 주의점). 하지만 스킬 전체는 Supabase 개발 전반(RLS, 보안 체크리스트, 문서 확인)을 다루고, CLI가 막히면 MCP로 대체하라고 한다. CLI가 핵심인 스킬은 아니다. |
| firecrawl/skills (별 198) | 보조 | `skills/alexandria/...` 아래 업무별 워크플로 스킬이 매우 많다. CLI 사용법을 가르치는 쪽은 firecrawl/cli의 `skills/` 폴더라서 사례는 그쪽으로 잡았다. |
| kepano/obsidian-skills | 이름 바뀜 | obsidianmd/obsidian-skills로 리다이렉트된다. 위 예비 사례 참고. |
| `gh skill` 명령 자체 | 구분 필요 | `gh` 사용법을 가르치는 스킬이 아니라 Agent Skill 패키지 관리자(preview)다. 다만 cli/cli가 이 명령으로 자기 `gh` 스킬을 배포하므로 1번 사례에 포함했다. |

---

## 요약 표

| # | 저장소 | 별 (2026-12-15) | CLI | SKILL.md 경로 | 맞물리는 방식 |
|---|---|---|---|---|---|
| 1 | cli/cli | 47,552 | `gh` | `skills/gh/SKILL.md` | CLI 저장소가 스킬을 싣고, CLI 내장 `gh skill install cli/cli gh`로 설치·갱신. 스킬은 non-TTY 규칙과 `--json`/`-L` 같은 플래그 사용법을 줌 |
| 2 | vercel-labs/agent-browser | 56,288 | `agent-browser` | `skills/agent-browser/SKILL.md` (stub), 본문은 `skill-data/*/SKILL.md` | 스킬은 stub이고 `agent-browser skills get core`로 설치된 CLI 버전에 맞는 사용법을 받아 옴 |
| 3 | huggingface/skills | 11,503 | `hf` | `skills/hf-cli/SKILL.md` | `huggingface_hub` 버전에서 생성한 명령 목록. 플래그는 `--help`로 확인하게 함. `hf skills add`로 추가 스킬 설치 |
| 4 | cloudflare/skills | 3,679 | `wrangler`, `cf` | `skills/wrangler/SKILL.md`, `skills/cf-cli/SKILL.md` | 프로젝트 상태에 따라 CLI를 고르고, `--help`·`cf cli search`·`cf schema`로 확인한 뒤 실행 |
| 5 | firecrawl/cli | 708 | `firecrawl` | `skills/firecrawl/SKILL.md` 외 12개 | `firecrawl init`이나 `firecrawl setup`으로 CLI가 스킬을 설치. 스킬은 search→scrape→map→crawl 단계를 안내 |
| 예비 | obsidianmd/obsidian-skills | 58,829 | `obsidian`, `ob` | `plugins/obsidian/skills/obsidian-cli/SKILL.md` | `obsidian help`로 CLI 확인, 문법과 함정(종료 코드 0, `\n` 변환) 안내. 설치는 marketplace나 `npx skills` |

발표에서 쓸 만한 대비 (추론):
- 정적 스킬형: CLI 사용법을 SKILL.md에 직접 적는다. 예: cloudflare wrangler/cf-cli, obsidian-cli.
- CLI가 스킬을 내주는 형: 스킬은 stub이고 CLI가 버전에 맞는 내용을 내준다. 예: agent-browser `skills get`.
- CLI가 스킬을 설치하는 형: CLI 명령으로 스킬을 깔고 갱신한다. 예: `gh skill install`, `hf skills add`, `firecrawl init/setup`.
