# gws (googleworkspace/cli): 사람용인가, 에이전트용인가

2026-12-15에 gh api로 받은 원문을 기준으로 했다.
- 저장소: ★32,780. 저장소 설명은 "Community CLI for Google Workspace APIs."
- README: 마지막 수정은 2026-11-24 커밋 "Revise README with official CLI details".

## 결론
**사람과 에이전트를 둘 다 대상으로 한 CLI**다. 사람이 터미널에서 쓸 수 있고, 처음 로그인(OAuth)도 사람이 브라우저에서 한다. 다만 기본 출력이 JSON이고 SKILL.md를 함께 주는 등, 에이전트가 쓰기 좋게 설계한 쪽에 무게가 있다.

**덱에 영향이 큰 새 사실:** 이제 구글이 공식 지원하는 **`gwscli`가 따로 나왔다.** README는 `gws`를 "community project"라고 부르고, 에이전트 작업에는 `gwscli`를 쓰라고 권한다.

## 1. README 첫머리 (README.md 5–6행)
- 원문: "One CLI for all of Google Workspace — built for humans and AI agents."
- 다음 줄: "Zero boilerplate. Structured JSON output. 40+ agent skills included."
- "Why gws?" 절(92–94행)은 대상을 둘로 나눠 설명한다.
  - **For humans**: 모든 리소스에 `--help`, 요청 미리보기 `--dry-run`, 자동 페이지 넘김. `curl` 호출을 직접 쓰지 않아도 된다.
  - **For AI agents**: "every response is structured JSON", 포함된 agent skills와 함께 쓰면 별도 도구 없이 Workspace를 다룰 수 있다.
- 바로 아래 NOTE(8–15행) 요지는 다음과 같다.
  - 공식 Google Workspace CLI(`gwscli`)가 나왔고, "supported by Google and built for AI agents"이다.
  - `gws`는 계속 동작하며, 원할 때 옮기면 된다.

## 2. 출력 형식
- 기본은 JSON이다. 근거는 `crates/google-workspace-cli/src/formatter.rs`.
  - `enum OutputFormat`의 `#[default]`가 `Json`("Pretty-printed JSON (default)")이다.
  - 그 밖에 `Table`(정렬된 텍스트 표), `Yaml`, `Csv`가 있다. 파일 주석: "Transforms JSON API responses into human-readable formats (table, YAML, CSV)."
- 페이지가 많은 결과는 `--page-all`로 받으면 NDJSON(한 페이지당 JSON 한 줄)으로 나온다. README 282행.
- 확인 못 함: 형식을 고르는 플래그 이름. README에는 `--format`이 나오지 않는다. 코드 문자열로는 "json", "table" 등을 받는다.

## 3. 설치와 인증
- 설치(README 54–80행): `npm install -g @googleworkspace/cli`, Homebrew(`brew install googleworkspace-cli`), 또는 GitHub Releases 바이너리.
- 미리 필요한 것: Node 18 이상, Google Cloud 프로젝트(OAuth 자격 증명용).
- 인증(116–222행):
  - 기본은 사람이 하는 대화형 로그인이다. `gws auth setup`(gcloud 필요) 후 `gws auth login`을 실행하고, 출력된 URL을 브라우저에서 열어 권한 범위를 승인한다.
  - "Browser-assisted auth (human or agent)" 절: 사람이 직접 하거나, 에이전트가 브라우저 자동화로 URL 열기·계정 선택·동의를 처리할 수 있다고 적혀 있다.
  - 헤드리스나 CI 환경: 브라우저가 있는 기기에서 로그인한 뒤 `gws auth export`로 자격 증명 파일을 만들어 옮긴다.
  - 그 밖에 서비스 계정 키 파일, 미리 받은 액세스 토큰(`GOOGLE_WORKSPACE_CLI_TOKEN`)도 지원한다.
  - 자격 증명은 암호화돼 저장된다.

## 4. 에이전트용 기능 소개
- **AI Agent Skills 절(227행~)**: "100+ Agent Skills (`SKILL.md` files)". API마다 하나씩이고, 흔한 작업용 helper와 큐레이션한 레시피 50개가 더 있다. 설치는 `npx skills add https://github.com/googleworkspace/cli`.
  - 저장소 트리에서 직접 세어 보니 `skills/*/SKILL.md`가 95개다. 첫머리의 "40+"와 이 절의 "100+"는 README 안에서도 서로 맞지 않는다.
  - 덱의 "95개 = 서비스 44 · 페르소나 10 · 레시피 41"은 요청 39에서 코드로 센 값이고, 이번에 센 총수 95와 일치한다.
- **Gemini CLI Extension 절(255행~)**: 확장을 설치하면 Gemini CLI 에이전트가 모든 `gws` 명령과 스킬을 쓸 수 있다.
- **Model Armor 절(369행~)**: "scan API responses for prompt injection before they reach your agent". 사용법은 다음과 같다.
  - `--sanitize <template>` 플래그
  - 환경 변수 `GOOGLE_WORKSPACE_CLI_SANITIZE_MODE`: `warn`(기본) 또는 `block`
  - helper 명령 `modelarmor +sanitize-prompt / +sanitize-response`도 있다(340–342행).
- **MCP 모드: 지금은 없다.**
  - README에 MCP 언급이 없다.
  - `CHANGELOG.md`에 따르면 0.8.0 이전에 `gws mcp`(stdio MCP 서버)가 추가됐다. 이후 `--tool-mode compact`(서비스당 도구 1개와 `gws_discover` 메타 도구, 도구 200–400개를 약 26개로 줄임)가 생겼다.
  - 그리고 **0.8.0에서 "Remove `mcp` command"로 삭제됐다.**
  - 덱에 "MCP 모드"를 쓰려면 "과거에 있었고 지금은 없음"으로 적어야 한다.
- 명령 구조: 고정된 명령 목록이 없다. 실행할 때 Google Discovery Service를 읽어 명령을 동적으로 만든다(README 27행).

## 확인 못 한 점
- 출력 형식을 고르는 플래그 이름과 사용법. README에 없고, 코드에서 파서만 확인했다.
- MCP를 뺀 이유. CHANGELOG에는 한 줄만 있다. "CLI + skill로 옮겨 간다"는 덱의 주제와 맞는 사례로 보이지만 (추론), 이유가 적힌 원문은 확인하지 않았다.
- 공식 `gwscli`의 저장소, 별 수, 스킬 구성. README 링크(developers.google.com)만 확인했다.
