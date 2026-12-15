# gws generate-skills 동작 (googleworkspace/cli)

근거: 2026-12-15에 gh api로 받은 원문(워크플로 2개, `crates/google-workspace-cli/src/` 소스, README).

## 사용자 질문에 대한 답
대체로 맞다. 다만 두 군데를 고쳐야 한다.
- 공식 저장소는 매시간 스킬을 다시 생성한다. 하지만 **바뀐 게 있을 때만, 바로 커밋하지 않고 PR을 연다**. PR이 병합돼야 main에 반영된다.
- 로컬에서도 `gws generate-skills`를 실행할 수 있다. 다만 **README와 `--help`에 나오지 않는, 문서화되지 않은 명령**이다. 일반 사용자에게 안내하는 갱신 방법은 저장소에서 스킬을 다시 받는 것이다.

## 1. generate-skills.yml (매시간)
- 실행 조건(17–23행): cron `"0 * * * *"`("Hourly — keeps skills in sync with Discovery API changes"), 수동 실행, main이 아닌 브랜치에 push.
- 실행 명령(58–59행): `cargo run -- generate-skills`. 소스에서 빌드한 gws로 생성한다.
- 변경 확인(61–68행): `git diff --quiet skills/ docs/skills.md`. **바뀐 게 없으면 이후 단계를 모두 건너뛴다.**
- cron이나 수동 실행이고 변경이 있을 때(70–104행):
  - changeset을 만든다(`"@googleworkspace/cli": patch`, "Sync generated skills with latest Google Discovery API specs").
  - `peter-evans/create-pull-request`로 **`chore/sync-skills` 브랜치에 PR을 열거나 기존 PR을 갱신한다**. 제목은 "chore: sync skills with Discovery API".
  - changeset이 patch이므로, 병합되면 다음 릴리스의 patch 버전에 포함된다 (추론).
- main이 아닌 브랜치에 push했을 때(106–119행): 그 브랜치에 bot이 **바로 커밋하고 push한다**("chore: regenerate skills [skip ci]").
- main은 직접 고치지 않는다. 23행 주석: "main is kept up to date by PR merges".

## 2. publish-skills.yml (배포)
- 이름은 "Publish OpenClaw Skills".
- 실행 조건:
  - main에 push하면서 `skills/**`가 바뀐 경우(즉 sync PR이 병합된 뒤)
  - main 대상 PR (`--dry-run`만 실행)
  - 매시간 cron. 주석은 "drip-publish past rate limits", 즉 배포 횟수 제한 때문에 조금씩 나눠 올린다.
  - 수동 실행
- 배포 위치: **ClawHub**(OpenClaw 스킬 레지스트리)뿐이다. 명령은 `clawhub sync --root skills --all`, 도구는 `clawhub@0.7.0`, 인증은 `CLAWHUB_TOKEN`.
- 이 워크플로는 npm, skills.sh, Gemini 확장에는 배포하지 않는다.
  - npm 패키지 배포는 별도 릴리스 과정이다(확인 안 함).
  - skills.sh와 Gemini 확장은 GitHub 저장소를 직접 읽는 방식이라 따로 배포할 필요가 없다 (추론).

## 3. 로컬에서 `gws generate-skills` 실행
- **실행은 된다.** 설치된 바이너리에 들어 있다. `main.rs` 129–133행이 첫 인자가 `generate-skills`이면 `generate_skills::handle_generate_skills`를 호출한다.
- **문서화되지 않은 명령이다.**
  - `--help`가 출력하는 `print_usage()`의 USAGE에는 `gws <service> ...`와 `gws schema ...` 두 가지만 있다.
  - README에도 `generate-skills`라는 말이 없다.
  - clap의 hidden 속성으로 숨긴 것이 아니라, 문자열로 직접 분기하는 명령이라 도움말에 안 나올 뿐이다.
- 생성된 스킬 안에서는 이 명령을 안내한다. 각 서비스 SKILL.md의 PREREQUISITE 줄(`generate_skills.rs` 407행·544행): "If missing, run `gws generate-skills` to create it."
- 옵션(`generate_skills.rs` 17행, 275–295행):
  - `--output-dir <dir>`: 기본값 `skills`, 즉 현재 디렉터리 아래 `skills/`. 경로 탈출 검사가 있다.
  - `--filter <match>`: 서비스나 스킬 이름의 부분 문자열로 생성 범위를 좁힌다.
- 입력:
  - CLI 자신의 clap 메타데이터
  - Discovery 문서(`discovery::fetch_discovery_document`)
  - 바이너리에 포함된 `registry/personas.toml`, `recipes.toml`(`include_str!`, 27–28행)
  - 따라서 로컬에서 생성한 결과는 **설치한 gws 버전의 레지스트리와 그날의 Discovery 문서**에 따라 달라진다 (추론).

## 4. 사용자가 스킬을 받고 최신으로 유지하는 방법 (README 227–268행)
- `npx skills add https://github.com/googleworkspace/cli`로 전체를 받거나, `.../tree/main/skills/gws-drive`처럼 하나씩 받는다.
- OpenClaw:
  - 저장소 `skills/gws-*`를 `~/.openclaw/skills/`에 심볼릭 링크로 걸면 README 표현으로 "stays in sync with repo"다.
  - 복사해서 쓸 수도 있다.
  - 위 2번의 ClawHub 배포본도 있다.
- Gemini CLI: `gemini extensions install https://github.com/googleworkspace/cli` (`gemini-extension.json`).
- 최신 유지: README에 별도 갱신 명령 안내는 없다. 저장소 main을 다시 받거나 링크를 유지하는 방식이다 (추론). `npx skills`의 갱신 기능은 확인하지 않았다.

## 5. Discovery 문서가 바뀌면 gws 명령도 바뀌나
- **바뀐다. 다시 설치할 필요가 없고, 최대 24시간 지연이 있다.**
- README 27행: "doesn't ship a static list of commands. It reads Google's own Discovery Service at runtime".
- 소스 근거:
  - `main.rs` 153행이 명령을 실행할 때마다 `fetch_discovery_document`를 호출한다.
  - `crates/google-workspace/src/discovery.rs` 186–210행이 `~/.config/gws/cache/{service}_{version}.json`에 저장하고, 수정한 지 86,400초(24시간)가 안 됐으면 캐시를 쓴다.
- 다만 서비스 목록 자체(`services::SERVICES`)와 helper 명령(`+watch` 등)은 바이너리에 들어 있다. 새 서비스나 새 helper가 생기면 업데이트해야 한다 (추론, 소스 구조로 판단).

## 덧붙임 (지난 답 정정)
- 지난번 "gws 사람용/에이전트용" 답에서 "형식을 고르는 플래그 이름 확인 못 함"이라고 했다.
- `main.rs`의 `print_usage()`에 `--format <FMT>  Output format: json (default), table, yaml, csv`가 있다. 플래그 이름은 **`--format`**이다.

## 확인 못 한 점
- sync PR이 실제로 얼마나 자주 열리고 병합되는지(PR 이력은 보지 않음)
- npm 릴리스 워크플로가 생성된 스킬을 패키지에 포함하는지
- `npx skills` 쪽의 갱신 명령
