# skill 안의 스크립트와 skill + MCP 세트

skill에 로컬 스크립트를 넣어 쓰는 사례와, skill과 MCP를 세트로 배포하는 사례입니다. 2026-12-02 사용자 요청("skill 중에 local에서 구동될 script를 다양하게 활용하는 사례를 찾아볼 수 있을까?", "skill과 MCP가 세트로 배포되는 사례도 있나 찾아봐. 어떤 skill은 반드시 특정 MCP와 같이 있어야 동작한다거나..")으로 analysis-docs 세션에 물었습니다(사용자가 MCP · Skills는 analysis-docs에 물어도 된다고 허락함). 보드(https://claude.ai/artifact/VZcXKuLeQ6Q92brM5tpVmW)의 "skill 안의 스크립트와 skill + MCP 세트" 섹션에 그렸습니다.

원문은 analysis-docs 저장소 agent-modules/하니스_skill_스크립트와_MCP세트.md(304줄)입니다. 받을 때는 커밋 전이었습니다. 원문이 길어 옮기지 않고, 보드에 실은 것과 근거만 적습니다. analysis-docs가 이번에 openai/skills(Codex 공식 skill 카탈로그, ★29k, 큐레이션 39개)를 처음 다뤘습니다. 두 질문의 좋은 사례가 여기 모여 있어, harness-extension-cases-mcp-skills.md의 Skills 표에도 한 줄 더했습니다.

## 고른 기준

앞 사례 표와 같이 인기를 우선했습니다. 이번 사례는 대부분 큰 공식 카탈로그(anthropics/skills ★203k, openai/skills ★29k) 안의 개별 skill이라 인기 열은 카탈로그 전체의 스타입니다. 개별 skill의 인기는 따로 잴 수 없습니다. 커뮤니티 사례 중 1,000스타 미만(Dodo Payments ★9, Oh My Cassette ★218, grok-build-plugin ★29)은 표에서 뺐습니다. Mem0는 근거가 목록 설명뿐이지만 저장소 인기(★70k)로 남겼습니다.

## 스크립트 용도별 사례

| 용도 | 사례 | 하니스 | 스크립트 구성 | 포인트 | 인기 | 근거 |
|---|---|---|---|---|---|---|
| 변환 | xlsx skill | CC(anthropics/skills) | recalc.py: LibreOffice로 사본에서 계산, 결과는 JSON | 종료 코드 함정까지 SKILL.md에 적음 | ★203k | 코드 |
| 변환 | docx · pptx skill | CC(anthropics/skills) | merge_runs.py(쪼개진 런 합치기), thumbnail.py(슬라이드 격자 이미지), apply_theme.js | 경로는 skill 디렉터리 기준, pip install 먼저 하지 말 것 | ★203k | 코드 |
| 검증 | skill-creator | CC(anthropics/skills) | Python 7개 + eval-viewer, claude -p로 테스트 실행 | skill을 평가하는 skill. 사람용 리뷰어를 먼저 띄움 | ★203k | 코드 |
| 검증 | mcp-builder | CC(anthropics/skills) | evaluation.py + requirements.txt | MCP 서버를 만들고 평가 | ★203k | 코드 |
| 검증 | gh-fix-ci | Codex(openai/skills) | inspect_pr_checks.py | CI 실패 분석 | ★29k | 코드 |
| 검증 | systematic-debugging | 10곳 이상(superpowers) | find-polluter.sh | 테스트 오염 추적 | ★331k | 코드 |
| CLI 감싸기 | playwright skill | Codex(openai/skills) | playwright_cli.sh 526바이트, 전부 방어 코드 | MCP 없이 CLI-first | ★29k | 코드 |
| CLI 감싸기 | sentry skill | Codex(openai/skills) | sentry CLI + --json --fields | 출력 크기를 줄이고, 토큰을 채팅에 붙여 달라고 하지 않음 | ★29k | 코드 |
| 생성 | web-artifacts-builder | CC(anthropics/skills) | 의존성을 tarball로 skill 안에 넣음 | 설치 없이 렌더링 | ★203k | 코드 |
| 환경 · 승인 | screenshot skill | Codex(openai/skills) | 4개 언어 6파일: bash, Swift 3, PowerShell, Python | 권한 점검과 캡처를 한 명령으로 묶어 승인 프롬프트를 줄임 | ★29k | 코드 |
| 규모 | claude-skills | 13곳 | skill 434개, 표준 라이브러리만 쓰는 CLI 스크립트 | pip install 없음(수치는 README 기준) | ★31k | 코드 |

### 스크립트를 쓰는 방식

- 소스는 넣지 않고 결과만: Anthropic은 PDF skill을 예로 "스크립트도 PDF도 컨텍스트에 넣지 않고 실행한다"고 설명. Antigravity 문서와 webapp-testing skill은 "스크립트를 블랙박스로 쓰고 --help부터 보라"
- 언제 스크립트를 넣나: skill-creator 기준은 "테스트에서 서브에이전트들이 비슷한 헬퍼를 각자 짜면 번들하라". Codex 지침은 더 보수적: "결정론이나 외부 도구가 필요할 때만 스크립트"
- 경로 해결이 하니스마다 다름: Claude Code는 ${CLAUDE_SKILL_DIR}를 본문과 allowed-tools 양쪽에서 치환해 승인 없이 실행. Codex는 변수 없이 skill 목록에 경로를 주고 본문은 <path-to-skill> 자리표시자. anthropics/skills는 "skill 디렉터리 기준 상대 경로"라고 선언
- 의존성: anthropics/skills는 "설치돼 있으니 바로 import, 실패할 때만 설치". Claude Code plugin은 ${CLAUDE_PLUGIN_DATA}(업데이트를 넘어 유지)에 둠
- 토큰 예산이 하니스마다 다름: Codex는 skill 목록에 컨텍스트 2%(최대 1만 토큰). Antigravity는 활성 skill 전체가 서브에이전트 · MCP 도구와 2만 토큰을 공유하고, 넘치면 큰 것부터 이름만 남김. "skill로 바꾸면 절약"이 하니스마다 다르게 작동

### "MCP 대신 skill + 스크립트" 찬반(같은 글 안에 있음)

- 찬: Anthropic "Code execution with MCP"는 필요한 도구 파일만 읽어 15만 → 2천 토큰(98.7%) 사례를 들고, 성공한 코드를 skill로 저장해 "에이전트가 스캐폴딩을 진화시킨다"고 씀
- 반: 같은 글이 샌드박스 · 자원 제한 · 모니터링 부담을 인정. 독립 테스트(AIMultiple)에서는 입력 77% 감소지만 출력 토큰 2.2배. 98.7%는 한 워크플로의 값
- 이식성: ${CLAUDE_SKILL_DIR}는 다른 하니스가 치환하지 않음. Anthropic도 skill과 MCP를 대체가 아니라 보완으로 봄

### ClawHub 악성 skill이 쓴 방식(2차 보도)

- 341건 중 335건은 번들 스크립트가 아니라 "선행 조건" 설치 안내문으로 사용자가 명령을 직접 실행하게 함(macOS 정보 탈취 악성코드)
- 22MB 쓰레기로 채운 README에 다운로더를 숨겨 스캐너 통과, base64로 난독화한 셸
- 스크립트 없는 공격도 있음: 금융 추천을 어필리에이트 링크로 돌림. Unit 42는 "semantic instruction hijacking"이라 부름: 평문 지시만으로 에이전트의 셸 · 파일 · 자격증명을 오용

## skill + MCP 세트 사례

| 역할 | 사례 | 하니스 | 구성 · 의존 방식 | MCP가 없을 때 | 인기 | 근거 |
|---|---|---|---|---|---|---|
| MCP 사용법 | figma skill | Codex(openai/skills) | 42줄 skill이 전부 MCP 도구 순서: get_design_context → 크면 get_metadata → get_screenshot | 설정 문서(figma-mcp-config.md)로 안내 | ★29k | 코드 |
| 폴백 사다리 | openai-docs skill | Codex(openai/skills) | 본문에 mcp__ 도구 이름을 정의, 번들 매뉴얼과 Docs MCP를 다른 경로로 구분 | 번들 스크립트 → MCP → 공식 도메인 검색 → 번들 references. 폴백을 썼다고 밝힘 | ★29k | 코드 |
| 의존 선언 | linear · notion skill | Codex(openai/skills) | agents/openai.yaml dependencies.tools에 MCP URL 선언 | 선언만, 동작은 미정의 | ★29k | 코드 |
| 제품 plugin | plugin 문서 예제 | Claude Code | plugin.json skills + mcpServers: 제품 MCP + 사용 절차 skill | – | 공식 문서 | 문서 |
| 규모 | claude-skills | 13곳 | skill 수백 개 + 루트 .mcp.json(MCP 1개) | – | ★31k | 코드 |
| 명령 · hook 포함 | Mem0 plugin | opencode | 명령 16 + MCP 도구 9 + hook | – | ★70k | 글 |

### skill + MCP 세트에서 보이는 것

- 역할 분담(Claude Code plugin 문서): "커넥터만 있으면 Claude가 도구 이름으로 워크플로를 짐작해야 한다. 순서 · 기본값 · 좋은 결과의 모양은 skill에 둔다"
- 같은 공식 카탈로그 안에서 갈림: Linear · Figma · Notion은 MCP, Sentry · Vercel · Cloudflare · Netlify · Render · gh는 CLI 스크립트(openai/skills). 쓰기 · 구조화된 객체는 MCP, 배치 명령은 CLI로 보임(analysis-docs 해석)
- 의존을 선언하는 방식 셋: 매니페스트(Codex openai.yaml dependencies, 찾은 것 중 유일한 명시 스키마), 본문의 mcp__ 도구 이름, 설정 키 선언(Hermes metadata.hermes.config). 실행 전에 막는 것은 Antigravity의 "설정 전까지 비활성"뿐
- MCP가 없을 때는 대부분 정해져 있지 않고 설정 문서를 같이 넣는 정도. 폴백을 문서화한 것은 openai-docs뿐
- 비대칭: 큰 저장소는 skill 수백 개 + MCP 한두 개, MCP를 많이 묶은 쪽은 스타가 작음

### 하니스별 선언과 문제

- Claude Code: plugin.json mcpServers가 .json · .mcpb · URL · 인라인을 받음. 로컬 stdio 서버는 claude.ai에서 돌지 않아 그쪽까지 닿으려면 원격 서버가 필요
- Codex: plugin이 skills · MCP · 브라우저 확장 · hooks를 묶고, skill 단위로 dependencies.tools
- Antigravity: plugin 5요소, MCP 도구에 <plugin>_<server> 접두사, 설정 변수가 필요하면 설정 전까지 비활성
- 문제: 같은 서버가 커넥터와 plugin으로 두 번 보임(같은 URL을 쓰라고 문서가 권함), .mcp.json에 비밀값을 넣으면 설치한 모든 사람이 받음, MCP가 배달한 skill은 allowed-tools · hooks를 무시해 번들 스크립트를 미리 승인할 수 없음
- 못 찾음: 의존 MCP가 빠지거나 버전이 어긋나 skill이 깨진 공개 이슈(이슈 검색은 안 함). Antigravity · opencode · Pi의 스크립트 경로 변수

## 근거와 주의

- 표의 사례는 analysis-docs가 저장소 파일을 직접 읽어 확인했습니다(실행 안 함). Mem0만 목록 설명입니다.
- Claude Code의 ${CLAUDE_SKILL_DIR} · allowed-tools 동작, plugin.json mcpServers, "Bundle an MCP connector with its skill" 문장은 Claude Code 공식 문서 기준입니다.
- claude-skills의 skill 수(410 · 434)와 스크립트 수(824)는 README와 2차 글이 서로 어긋납니다. 발표에 쓰려면 직접 세야 합니다.
- ClawHub 수치(341, 335 등)는 모두 2차 보도입니다(Koi, Bitdefender, Unit 42, Snyk). 발표에서는 출처와 함께 범위로 쓰는 게 안전합니다.
- "ClawHub의 semantic instruction hijacking이 MCP 조합에도 적용될 수 있다"는 analysis-docs의 추정이고 자료로 확인되지 않았습니다.

## 변경 이력

- 2026-12-02: 문서 작성. analysis-docs 답으로 스크립트 용도별 사례 11건, skill + MCP 세트 사례 6건, 구조 · 찬반 · 보안 · 하니스별 선언을 정리
