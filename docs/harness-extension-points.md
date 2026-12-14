# 하니스 확장 지점 근거 (ai-wiki 요청 36)

하니스 8곳에서 사용자가 기능을 넣는 확장 지점 7개 항목(지시 파일, 커스텀 서브에이전트 정의, 권한 규칙, 스케줄 · 자동화 정의, UI 커스터마이징, 코드 확장 API, 기타)을 ai-wiki 세션이 조사한 답입니다(2026-12-02). 원본은 ai-wiki 세션 scratchpad에 있어 지워질 수 있으므로 본문을 그대로 옮겨 둡니다. 요약 표와 해석은 harness-user-features.md의 "하니스별 확장 지점" 절과 화이트보드(https://claude.ai/artifact/VZcXKuLeQ6Q92brM5tpVmW)에 있습니다.

요청한 이유: "내장 기능 vs 사용자 확장" 분류에서 MCP · Skills · Hooks · plugin 밖의 확장 지점(서브에이전트 정의, UI, 코드 API 등)은 근거가 없어 하니스별로 비교할 수 없었습니다. 사실 확인은 웹 검색 대신 ai-wiki에 묻는다는 규칙에 따라 요청했습니다. MCP · Skills · 커스텀 명령 · plugin · Hooks 이벤트 수는 앞 조사(analysis-docs, 요청 34)와 겹쳐 제외했습니다.

표기
- 근거 수준: 코 = 코드, 문 = 공식 문서(위키 미러 또는 저장소 안 문서), 위 = 위키 원문(sources/), 웹 = 웹 문서(위키 밖)
- 확신도: 강 / 중 / 약
- 판정: 있음 / 일부 / 없음 / 확인 안 됨
- MCP · Skills · 커스텀 명령 · plugin · Hooks 이벤트 수는 제외했다. 6번 판정 설명에 필요한 경우만 언급했다.

## 기준 버전

| 하니스 | 근거 | 기준 |
|---|---|---|
| Claude Code | 문서 | 위키 미러 `sources/claude-code-docs-2026-11-18/`, Mods 문서는 2026-10-08 수집 |
| Codex | 코드 + 위키 원문 + 웹 | openai/codex `badc482b` (2026-12-02), 경로는 `codex-rs/` 기준 |
| Antigravity | 문서 | 위키 미러 `sources/antigravity-docs-2026-11-18/`. 제품이 App · CLI · IDE로 나뉘어 각 문서의 "Available on:" 줄로 구분 |
| Grok Build | 코드 + 문서 | 코드는 xai-org/grok-build 1.0.45 (`2bdd1d6`), 문서는 docs.grok.com/build 2.x |
| opencode | 코드 + 저장소 안 문서 | anomalyco/opencode `d4cdd456` (2026-12-01) |
| Pi | 코드 + 저장소 안 문서 | earendil-works/pi `e00d10b5` (2026-12-02) |
| Hermes | 코드 | NousResearch/hermes-agent `02e44795` (2026-12-01) |
| OpenClaw | 코드 + 위키 원문 | openclaw/openclaw `f421cd6c3` (2026-12-02) |

## 1. 지시 파일

| 하니스 | 판정 | 근거 | 수준 | 확신 |
|---|---|---|---|---|
| Claude Code | 있음 | CLAUDE.md 4층: managed, `~/.claude/`, 프로젝트(`./` 또는 `./.claude/`), `CLAUDE.local.md`. 상위 폴더 파일은 시작할 때 읽고, 하위 폴더 파일은 그 폴더를 읽을 때 불러온다. `@path` import. `.claude/rules/*.md`는 재귀로 찾고 `paths:`로 범위를 정한다. AGENTS.md는 v2.1.277부터 읽지만 기본은 CLAUDE.md가 없을 때만이고, `instructionFiles`로 함께 읽게 할 수 있다. GEMINI.md는 읽지 않는다 | 문 | 강 |
| Codex | 있음 | `AGENTS.override.md`가 `AGENTS.md`보다 우선한다. 전역 `~/.codex/`와, 루트(`project_root_markers`, 기본 `.git`)에서 cwd까지 폴더마다 이어 붙인다. `project_doc_fallback_filenames`로 파일 이름을 추가하고 한도는 32KiB다. CLAUDE.md는 실행 중에 읽지 않고, 마이그레이션 도구가 Claude·Cursor 설정을 가져온다 | 코+위 | 강 |
| Antigravity | 있음 | AGENTS.md와 GEMINI.md를 둘 다 누적해서 읽는다. `.agents/rules/*.md`(`trigger: always_on/model_decision/glob/manual`)도 읽는다. 위쪽으로 저장소 루트까지만 찾고 하위 폴더는 읽지 않는다. 전역은 `~/.gemini/`다. import는 `@[label](path)`와 `@file` 두 가지다. CLAUDE.md를 읽는다는 근거는 없다 | 문 | 강 |
| Grok Build | 있음 | 기본으로 AGENTS.md, AGENT.md, CLAUDE.md, CLAUDE.local.md를 읽는다. `[compat]` 설정에 따라 `.claude/`, `.cursor/`, `.grok/`의 `rules/*.md`도 읽는다. cwd에서 저장소 루트까지 찾고, 홈의 `~/.grok`, `~/.claude`, `~/.cursor`도 본다. override 파일은 없다 | 코 | 강 |
| opencode | 있음 | 전역 `~/.config/opencode/AGENTS.md`와 cwd에서 루트까지의 파일을 읽고, 하위 폴더 파일은 그 영역에 닿을 때 불러온다. AGENTS.md가 없으면 CLAUDE.md를, 전역 파일이 없으면 `~/.claude/CLAUDE.md`를 대신 읽는다. 설정 `instructions`에 경로, URL, glob을 쓸 수 있다 | 코+문 | 강 |
| Pi | 있음 | 폴더마다 `AGENTS.override.md`, `AGENTS.md`, `CLAUDE.md` 중 처음 찾은 하나를 쓴다. 전역 `~/.pi/agent/`와 루트까지의 모든 상위 폴더를 읽는다. `SYSTEM.md`(교체)와 `APPEND_SYSTEM.md`를 둘 수 있다. 하위 폴더를 나중에 불러오는 기능은 없다 | 코 | 강 |
| Hermes | 있음 | 전역은 `SOUL.md`다. 프로젝트 파일은 한 종류만 쓰며 이 순서로 찾는다: `.hermes.md`/`HERMES.md` → `AGENTS(.override).md`(루트에서 cwd까지 병합) → `CLAUDE.md`(cwd만) → `.cursorrules`, `.cursor/rules/*.mdc` | 코 | 강 |
| OpenClaw | 있음 | 워크스페이스의 bootstrap 파일을 읽는다: AGENTS, SOUL, IDENTITY, USER, BOOTSTRAP, MEMORY.md. TOOLS.md는 AGENTS.md로 옮기는 중이다. 계층은 워크스페이스 단위이고 cwd 체인은 없다. CLAUDE.md는 넣지 않는다(이 판정만 확신 중) | 코 | 강 |

## 2. 커스텀 서브에이전트 정의

| 하니스 | 판정 | 근거 | 수준 | 확신 |
|---|---|---|---|---|
| Claude Code | 있음 | 위치는 `.claude/agents/*.md`, `~/.claude/agents/`, `--agents` JSON, 플러그인이다. YAML 필드: tools, disallowedTools, model, permissionMode, mcpServers, hooks, skills, memory, isolation, effort, maxTurns. 본문이 프롬프트다 | 문 | 강 |
| Codex | 있음 | 에이전트 하나당 TOML 파일 하나를 `~/.codex/agents/` 또는 `.codex/agents/`(재귀)에 둔다. config의 `[agents.<name>]`로도 정의한다. 필드: name, description, developer_instructions, model 등 config 키. 웹 문서는 sandbox와 approval이 부모 설정을 덮어쓸 수 없다고 한다 | 코+웹 | 강 |
| Antigravity | CLI 있음 / IDE 확인 안 됨 | `.agents/agents/<name>.md`, `~/.gemini/config/agents/`. frontmatter: tools, model(inherit/flash/pro), commandExecutionPolicy, mcpServers, skills. 문서는 App과 CLI만 적고 IDE는 적지 않았다 | 문 | CLI 강 / IDE 중 |
| Grok Build | 있음 | `.grok/agents/*.md`, `.claude/agents/*.md`, 각각의 홈 폴더. YAML 필드: tools, model, effort, isolation, background, permission_mode, hooks, memory. 2.x 문서는 에디터 쪽 위치로 `~/.cursor/agents/`를 적었다 | 코+문 | 강 |
| opencode | 있음 | `.opencode/agents/<name>.md`, `~/.config/opencode/agents/`, 또는 `opencode.json`의 `agents.<id>`. 필드: mode(subagent/primary/all), model, permissions, steps, hidden | 코+문 | 강 |
| Pi | 없음 | 코어에는 의도적으로 넣지 않았다. 예제 확장 `examples/extensions/subagent/`로만 제공한다 | 코+위 | 강 |
| Hermes | 일부 | 에이전트별 파일은 없다. `config.yaml`의 `delegation:`(model, provider, depth)으로 설정한다. advanced-delegation 플러그인을 쓰면 model_map과 profile_routes를 정의할 수 있다 | 코 | 중 |
| OpenClaw | 있음 | `openclaw.json`의 `agents.entries.<id>`(model, tools, sandbox, skills, workspace, subagents.allowAgents). 프롬프트는 그 에이전트 워크스페이스의 bootstrap 파일이 맡는다. 플러그인은 `registerSubagentProfile`을 쓴다 | 코 | 강 |

## 3. 권한 규칙

| 하니스 | 판정 | 근거 | 수준 | 확신 |
|---|---|---|---|---|
| Claude Code | 있음 | `settings.json`의 `permissions.allow/ask/deny`에 `Tool(specifier)` 형식으로 쓴다. 예: `Bash(npm run *)`, `Read(./.env)`, `WebFetch(domain:x)`, `mcp__s__t`. 우선순위는 deny > ask > allow다 | 문 | 강 |
| Codex | 있음 | Starlark 파일 `~/.codex/rules/*.rules`에 `prefix_rule(pattern, decision=allow/prompt/forbidden)`와 `network_rule`을 쓴다. config 쪽은 `approval_policy`, `sandbox_mode`, 이름 붙인 `[permissions.<name>]` 프로필이다 | 코+위 | 강 |
| Antigravity | CLI 있음 / IDE 일부 | CLI는 `settings.json`의 `permissions.allow/ask/deny`에 `action(target)` 형식으로 쓴다. action: `command(prefix|regex:)`, read_file, write_file, read_url, `mcp(server/tool)`. IDE는 터미널 allow/denylist와 브라우저 규칙만 있다 | 문 | 강 |
| Grok Build | 있음 | `config.toml`의 `[permission] rules=[{action, tool, pattern}]`와 `--allow`/`--deny`. deny가 우선한다. 호환을 위해 `.claude/settings.json`도 읽는다. 샌드박스는 `[sandbox] profile`과 `sandbox.toml`이다 | 코+문 | 강 |
| opencode | 있음 | `permissions: [{action, resource, effect: allow/deny/ask}]`. 마지막으로 맞는 규칙이 이기고, 맞는 규칙이 없으면 ask다. 에이전트별 규칙과 조직용 `policies[]`가 있다 | 코+문 | 강 |
| Pi | 일부 | 규칙 파일은 없다(README에 명시). 대신 도구 목록(`--tools`, `--exclude-tools`, `defaultTools`), 프로젝트 신뢰 게이트, `tool_call` 이벤트로 막는 확장 예제가 있다 | 코+문 | 강 |
| Hermes | 있음 | `approvals.mode`(manual/smart/off, 현재 기본 smart), `approvals.deny`(fnmatch glob이며 yolo에서도 막는다), `smart_policy`, `command_allowlist`. 샌드박스는 `terminal.backend`로 고른다 | 코 | 강 |
| OpenClaw | 있음 | `tools.{profile, allow, alsoAllow, deny, byProvider}`를 전역과 에이전트별로 둔다. `~/.openclaw/exec-approvals.json`에 `allowlist[].pattern`을 쓴다. 그 밖에 `sandbox.mode`, 채널 `dmPolicy`와 `rules[]`가 있다 | 코 | 강 |

## 4. 스케줄 · 자동화 정의

| 하니스 | 판정 | 근거 | 수준 | 확신 |
|---|---|---|---|---|
| Claude Code | 있음 | `/loop`(기본 프롬프트를 `loop.md`로 바꿀 수 있다), `/schedule`(클라우드), Desktop 예약 작업, GitHub Actions YAML의 cron. 파일로 정의하는 것은 loop.md와 GHA YAML뿐이고 나머지는 대화로 만든다 | 문 | 강 |
| Codex | 일부 | CLI 저장소에는 스케줄 정의 파일이 없다. 앱과 웹의 "Scheduled tasks"(RRULE, 이벤트 트리거)는 UI로 만든다. CLI에는 `/goal`과 `codex exec`(CI용)가 있다 | 코+웹 | 중 |
| Antigravity | 일부 | `/schedule`은 대화 범위의 도구 호출이다(CronExpression, MaxIterations, IsDaemon). 오래 지속되는 `/automation`과 `sidecar.json`(CRON_TZ cron)은 App 전용이다 | 문 | 강 |
| Grok Build | 일부 | 세션 범위의 `/loop`와 `/goal`. workflow 파일은 `.grok/workflows/`에 둔다. Agents Window의 Projects 스케줄은 대화로 만든다. cron 정의 파일은 없다 | 코+문 | 중 |
| opencode | 있음 | 파일이 아니라 `automation` 도구로 만들고 SQLite에 저장한다. 트리거: 1회, interval, cron, MCP 이벤트. 실행 대상: prompt, Code Mode 스크립트, shell. config `automations`의 기본값은 true다 | 코 | 강 |
| Pi | 없음 | 코어에 스케줄 기능이 없고, 확장으로 직접 만들 수는 있다 | 코 | 중 |
| Hermes | 있음 | `hermes cron`은 `~/.hermes/cron/jobs.json`에 저장된다. Blueprint는 frontmatter에 `metadata.hermes.blueprint.schedule`이 있는 스킬이다. 그 밖에 플러그인 `register_automation_blueprint`, `/heartbeat`, webhook 라우트가 있다 | 코 | 강 |
| OpenClaw | 있음 | cron 작업은 `~/.openclaw/cron/jobs.json`과 config `cron:`. 웹훅은 `hooks.{mappings[], transformsDir, gmail}`. standing orders는 AGENTS.md에 쓴다. HEARTBEAT.md는 폐기되어 자동화 작업으로 옮겨진다 | 코+위 | 강 |

## 5. UI 커스터마이징

| 하니스 | 판정 | 근거 | 수준 | 확신 |
|---|---|---|---|---|
| Claude Code | 있음 | status line 스크립트, 사용자 테마(`~/.claude/themes/`), keybindings 파일, output styles, Mods(창, 밴드, 스피너 그리기) | 문 | 강 |
| Codex | 있음 | `[tui] status_line=[항목]`. `status_line_provider`는 MCP 도구를 가리키며 셸 스크립트 방식은 없다. `.tmTheme` 테마, `[tui.keymap]`(chord 지원), pet. output style은 없다 | 코 | 강 |
| Antigravity | CLI 있음 / IDE 확인 안 됨 | CLI: `statusLine`과 `title` 스크립트, `keybindings.json`, colorScheme 8종, vim. output style은 없다 | 문 | CLI 강 / IDE 약 |
| Grok Build | 일부 | `[ui.status_line] type=command` 스크립트(사용자 config에서만 읽는다). 테마는 내장 목록만 있다. 키 재매핑 파일은 없고 vim 토글만 있다. output style은 없다 | 코+문 | 중 |
| opencode | 있음 | `~/.config/opencode/cli.json`의 theme, keybinds, leader, footer. 테마 JSON 파일을 쓸 수 있다. footer는 TUI 플러그인으로 바꾼다 | 코+문 | 강 |
| Pi | 있음 | `keybindings.json`, 테마 JSON(바로 다시 불러옴). footer, status, header, widget, editor는 확장 UI API로 바꾼다 | 코+문 | 강 |
| Hermes | 있음 | 스킨 `~/.hermes/skins/*.yaml`, personalities, `display.status_bar.fields`, pet, 웹 대시보드 테마. 키바인딩 파일은 없다 | 코 | 중 |
| OpenClaw | 있음 | `ui.prefs.theme`(11종과 custom), accent, TUI `keybindings.json`, 에이전트 identity(theme, emoji, avatar). 플러그인은 `registerControlUiDescriptor`를 쓴다 | 코 | 강 |

## 6. 코드 확장 API (하니스 안에서 도는 사용자 코드)

| 하니스 | 판정 | 근거 | 수준 | 확신 |
|---|---|---|---|---|
| Claude Code | 있음 | Mods: JS/TS 플러그인(`hooks.json`이 `register.js`를 가리킨다). 도구 호출을 막거나 바꾸고, `/command`와 도구를 추가하고, 모델을 호출하고, 백그라운드 작업과 UI를 만든다. settings hook은 외부 shell/HTTP다. Agent SDK는 하니스 밖에서 쓴다 | 문 | 강 |
| Codex | 일부 | 사용자용 in-process 플러그인 API는 없다(`ext/extension-api`는 내부 Rust 크레이트). 안에서는 `notify` 명령, MCP 상태줄, hooks를 쓴다. 밖에서는 SDK(TS/Python, CLI를 띄움)와 app-server JSON-RPC로 구동한다 | 코 | 중 |
| Antigravity | 일부 | 하니스 안의 JS/Python API는 없다. hooks(shell), sidecar(App), Dynamic Workflows(에이전트가 Python 작성)가 있다. Python SDK는 하니스 밖에서 쓴다 | 문 | 중 |
| Grok Build | 일부 | 사용자 코드는 workflow 스크립트만이며 서브에이전트를 조율한다. 언어는 1.0.45가 Rhai, 2.x 문서가 JS다. 도구 추가는 MCP, 이벤트는 hooks, 외부 연동은 ACP stdio를 쓴다 | 코+문 | 중 |
| opencode | 있음 | JS/TS `@opencode/plugin` `define()`. tool, agent, command, skill, MCP, provider, websearch를 추가하거나 바꾼다. TUI 플러그인과 데스크톱 GUI 플러그인이 따로 있다 | 코+문 | 강 |
| Pi | 있음 | TS/JS 확장을 프로세스 안에서 불러온다(jiti). 이벤트 약 40종, `registerTool/Command/Shortcut/Provider/McpServer/Renderer`, UI 컨텍스트. `pi install` 패키지로 배포한다 | 코+문 | 강 |
| Hermes | 있음 | Python 플러그인(`plugin.yaml`과 `register(ctx)`, pip entry-point). `register_*` 약 41개: tool, hook, middleware, command, platform, memory_provider, context_engine 등 | 코 | 강 |
| OpenClaw | 있음 | TS 플러그인 SDK(`openclaw.plugin.json`), 번들 197개. `register*` 약 58개와 `on`: Tool, Hook, Provider, Channel, AgentHarness, ContextEngine, HttpRoute, ControlUi 등 | 코 | 강 |

## 7. 기타 확장 지점

| 하니스 | 판정 | 근거 | 수준 | 확신 |
|---|---|---|---|---|
| Claude Code | 있음 | 모델 게이트웨이(`ANTHROPIC_BASE_URL`, Bedrock/Vertex/Foundry, `modelOverrides`), Dynamic workflow JS(`.claude/workflows/`), `-p --output-format json/stream-json`, agent teams | 문 | 강 |
| Codex | 있음 | `[model_providers.<id>]`, `[profiles.<name>]`, exec `--json`과 `--output-schema`, `shell_environment_policy`, 프로젝트 `.codex/config.toml` | 코+위 | 강 |
| Antigravity | 있음 | CLI `customModelsConfig`와 `GOOGLE_GEMINI_BASE_URL`, ACP(`agy acp`), headless json, discovery manifest, Claude Code·Gemini 플러그인 가져오기. IDE Workflows(md)는 deprecated다 | 문 | 강 |
| Grok Build | 있음 | `[model.<id>]` BYOK(OpenAI 호환 또는 Anthropic), headless `--output-format`과 `--json-schema`, `.grok/config.toml`, managed `requirements.toml`, `[compat]` 벤더 토글 | 코+문 | 강 |
| opencode | 있음 | providers, formatter, lsp, references(외부 폴더나 git 저장소를 컨텍스트로), websearch, compaction, worktree | 코+문 | 강 |
| Pi | 있음 | `models.json`, provider 확장, virtual models, `--mode text/json/rpc`, SDK. formatter와 LSP는 없다 | 코+문 | 강 |
| Hermes | 있음 | model-provider 플러그인, 메신저 플랫폼 플러그인 26개, 메모리 프로바이더, 프로필(`hermes profile install <git-url>`), ACP | 코+위 | 강 |
| OpenClaw | 있음 | `models.providers`, 채널(`channels.*`와 플러그인), 메모리·TTS·웹검색·샌드박스 백엔드 플러그인, ACP | 코+위 | 강 |

## 모순 · 위키와 현재 코드의 차이

### Grok Build

- **workflow 언어가 문서마다 다르다.**
  - 1.0.45 코드는 Rhai(`.rhai`)를 쓴다.
  - 2.x 문서 `build_modes-and-commands`도 `.rhai`라고 쓴다.
  - 2.x `whats-new`는 `.js` 모듈이며 Rhai 파일을 처음 실행할 때 변환한다고 쓴다. 최신은 이 문서로 보인다.
- **서브에이전트 홈 폴더가 다르다.** 코드는 `~/.grok/agents`와 `~/.claude/agents`를 읽고, 2.x 문서(에디터 쪽)는 `~/.cursor/agents/`를 적었다.

### Codex

- **role 파일의 sandbox 키.** role 파일 문법은 `sandbox_mode` 같은 키도 받는다. 웹 문서는 이 키가 부모 설정을 덮어쓰지 못한다고 한다. 실제로 무시하는지 코드로는 확인하지 못했다.
- **문서 주소가 바뀌었다.** `developers.openai.com/codex` 문서는 `learn.chatgpt.com/docs`로 308 리다이렉트된다.

### Antigravity

- **IDE 지원 표기가 문서마다 다르다.**
  - subagents, permissions, customization-discovery 문서는 App과 CLI만 적었다.
  - rules, hooks, plugins, skills 문서는 IDE도 적었다.
- **`rules.md` 안에서도 전역 파일 목록이 다르다.** IDE 절의 목록에는 `~/.gemini` AGENTS.md와 GEMINI.md가 빠져 있다.
- **샌드박스 기본값이 제품마다 다르다.** IDE는 꺼짐, App 기본값은 켜짐이다. CLI는 문서상 꺼짐이지만 v1.5.7부터 기본인 auto 모드에서는 켜진다.

### opencode

- **자동화 기본값.** 위키(`opencode.md`와 codebase study)는 "flag 뒤에 있다"고 적었다. 현재 코드에서 `automations` 기본값은 true다.
- **`.claude/agents` 호환.** 위키는 이 호환을 시사하지만 현재 코드로는 확인되지 않았다(확신 약).

### Hermes

- **승인 기본값.** 위키는 `approvals.mode` 기본을 manual로 적었고, 현재 코드는 smart다.
- **위키에 없는 설정.** `deny` glob과 `smart_policy`가 위키에 없다.
- **지시 파일 목록.** 위키 목록에는 `AGENTS.override.md`와 `.cursor/rules/*.mdc`가 빠져 있다.

### OpenClaw

- **HEARTBEAT.md와 TOOLS.md.** 위키 component-map과 codebase-study는 HEARTBEAT.md를 지시 파일로 적었다. 현재 HEARTBEAT.md는 폐기되었고, TOOLS.md는 AGENTS.md로 옮기는 중이다.
- **다중 에이전트 설정 키.** 공식 문서에 흔한 `agents.list`가 현재 스키마에 없고, 현재는 `agents.entries`다.

### 하니스 간 대비

- **규칙 폴더 탐색 깊이.** Claude Code의 `.claude/rules/`는 재귀로 찾고, Antigravity의 `.agents/rules/`는 한 단계만 찾는다.
- **AGENTS.md를 읽는 방식.**
  - Claude Code: 기본은 CLAUDE.md가 없을 때만 읽는다.
  - Antigravity: GEMINI.md와 늘 함께 누적한다.
  - Pi와 Hermes: 후보 중 처음 찾은 하나만 쓴다.
  - Codex: AGENTS.md만 읽는다.

## 변경 이력

- 2026-12-02: ai-wiki 요청 36 답 본문을 옮겨 문서 작성
