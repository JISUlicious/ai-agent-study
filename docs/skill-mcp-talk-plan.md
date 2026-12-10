# 발표 기획: 엑셀부터 Blender까지

[skill-mcp-creative-cases.md](skill-mcp-creative-cases.md)에서 모은 사례로 새 발표를 짜기 위해 인터뷰를 했고, 그 답과 장별 구성안을 적은 문서입니다.

## 요청

- 2026-12-08 사용자: "이 사례들로부터 발표 주제로 삼을만한 내용을 뽑기 위한 인터뷰를 진행햅봐"
- 인터뷰는 다섯 차례 오갔습니다. 질문마다 보기를 주고 번호로 답을 받았습니다.

## 인터뷰 답

| 질문 | 답 |
| --- | --- |
| 1. 청중 | 개발자와 비개발 실무자가 섞여 있음 |
| 2. 길이 | 질의응답 포함 60분 |
| 3. 청중이 할 일 | 가능성을 알게 되고(알기), 자기 업무 절차를 skill로 적어 보기(만들기) |
| 4. 분야 | 골고루 |
| 5. 앞 발표와의 관계 | "LLM에서 AI Agent로"와 별개인 독립 발표 |
| 6. 핵심 메시지 | 에이전트를 바꾸는 건 모델보다 확장이다 |
| 7. 섞인 청중 다루기 | 비개발자 기준으로 만들고 구현 이야기는 부록과 질의응답으로 |
| 8. 시연 | 없음 |
| 9. 사례 깊이 | 분야별로 하나씩 깊게, 같은 분야 다른 사례는 곁들임 |
| 10. 분야별 사례 | 공학·연구 KiCad MCP / 회사 공통 Google Workspace CLI, 엑셀 / 마케팅 claude-seo / 창작 Blender, Figma. 금융·법률은 뺌 |
| 11. 제목 | 엑셀부터 Blender까지: 분야별 Agent Skills · MCP 활용 |
| 12. 만들기 장 | 공개 SKILL.md를 같이 읽고 skill-creator를 뜯어봄 |
| 13. 결과물 | 앞 발표처럼 HTML 덱과 PDF |
| 14·15. 같이 읽을 skill | anthropics/skills의 xlsx와 MoNooNoM을 비교하고, MoNooNoM의 evals에서 skill-creator로 넘어감 |
| 16. 창작 두 번째 사례 | Figma (Unity 대신) |
| 17. MoNooNoM 소개 | 발표자 본인 프로젝트라고 밝히고 만든 과정도 곁들임 |
| 18. HyperFrames · UI/UX Pro Max | "디자인·영상" 분야를 따로 추가 |

### 답을 받으며 정한 것과 고려한 대안

- **청중을 처음 "b"(비개발 실무자) 하나로 받았다가** 다시 받은 답에서 개발자와 비개발자 혼합으로 고쳤습니다. 7번 답(비개발자 기준)으로 무게는 비개발자 쪽에 둡니다.
- **핵심 메시지 후보**는 셋이었습니다. "skill은 코드가 아니라 글이다", "MCP는 손, skill은 머리", "에이전트를 바꾸는 건 모델보다 확장이다". 사용자는 셋째를 골랐습니다. 둘째는 2장에서 skill과 MCP를 설명하는 비유로만 씁니다.
- **연구 분야는 ★1만을 넘는 사례가 K-Dense 하나뿐**이어서 공학(KiCad)과 보안 연구(Ghidra, IDA)까지 넓혀 보기를 냈습니다. 사용자는 KiCad를 골랐습니다.
- **web-excel 저장소**는 로컬 체크아웃에 초기 커밋만 있습니다. 원격(`JISUlicious/monoonom`, 공개)에는 웹 스프레드시트 앱 전체를 skill 폴더에 넣은 MoNooNoM이 있습니다. plugin 마켓플레이스와 `npx skills` 두 경로로 배포하고, `evals/`에 평가 문항과 발동 질의 20개가 있습니다(발동 질의는 "Not executed yet"). 조사한 패턴 중 "skill 안에 실행 도구를 싣는다"와 "배포·이식"의 직접 사례라 만들기 장의 중심에 둡니다.
- **HyperFrames와 UI/UX Pro Max는 조사에는 들어 있었지만** 처음 분야 보기에서 빠졌습니다. 보기를 문서의 "⑤ 개발 밖 분야"로 짜고 창작을 MCP 앱 조종 사례로만 채웠기 때문입니다. 사용자 질문으로 알게 됐고, 창작을 MCP 쪽과 skill 쪽으로 나누는 안(18-a)과 분야를 따로 두는 안(18-b) 중 사용자가 18-b를 골랐습니다.

## 장별 구성안 (구현 방식별, 2026-12-10)

발표 45분 안팎, 질의응답 15분입니다. 처음에는 분야별(공학 · 회사 업무 · 마케팅 · 창작 · 디자인)로 장을 나눴다가, 사용자 제안으로 skill과 MCP를 **어떻게 구현했는지**를 기준으로 다시 나눴습니다(아래 "구현 방식별로 다시 나눔").

| 장 | 시간 | 내용 | 대표 사례 (곁들임) |
| --- | --- | --- | --- |
| 도입 | 3분 | 같은 모델이 위키를 쓰고, 도식을 그리고, PCB를 설계한다. 차이는 붙인 확장이다 | 일곱 갈래의 결과 한 장씩 |
| Skill · MCP | 4분 | skill은 머리, MCP는 손. 일곱 갈래 지도(위로 갈수록 skill 안에서 끝나고, 아래로 갈수록 바깥에 손을 댐) | — |
| 01 문서 중심 Skill | 3.5분 | skill에는 절차만 적고 지식은 에이전트가 위키로 쌓는다. 지식을 싣는 skill과 쌓는 skill | LLM Wiki (humanizer, K-Dense) |
| 02 스크립트 탑재 Skill | 3.5분 | 모델은 JSON 초안만, 그리기와 검사는 스크립트. 입력 쪽(검색)과 출력 쪽(검사) 스크립트 | Archify (UI/UX Pro Max, anthropics xlsx · docx) |
| 03 앱 탑재 Skill | 3분 | skill이 로컬 화면을 띄우고 사람이 검토하는 동안 에이전트가 기다린다 | HyperFrames (skill-creator 평가 뷰어, MoNooNoM) |
| 04 CLI 연동 Skill | 3.5분 | CLI가 API 전체를 명령으로 만들고 자기 skill까지 매시간 생성한다. MCP와 함께 CLI + skill을 내는 벤더도 있다 | Google Workspace CLI (Playwright CLI · Chrome DevTools, Marketing Skills) |
| 05 API 연동 MCP | 3분 | API 2,594개를 도구 3개로. 명세는 서버에 두고 코드로 찾아 부른다 | Cloudflare MCP (Docker MCP Gateway, Composio) |
| 06 앱 조종 MCP | 4분 | 실행 중인 앱에 붙는다. 도구가 많으면 찾아 쓰게 하고, 앱 안 플러그인이 서버를 연다 | KiCad · Blender · Figma |
| 07 Skill · MCP 결합 | 3.5분 | skill이 판단하고 데이터원마다 MCP나 스크립트를 골라 붙인다. 서브에이전트 분담 | claude-seo (n8n-mcp + n8n-skills, Knowledge Work Plugins) |
| 공통 패턴 | 3분 | 판단 · 실행 · 지식의 자리, 규모 대응, 갈래를 옮겨 가는 skill(LLM Wiki: 색인 → 검색 스크립트 → qmd CLI · MCP → MCP 서비스) | 일곱 대표 사례 |
| 제작 사례 | 9분 | xlsx(02)와 MoNooNoM(03) 비교, MoNooNoM을 만든 과정과 평가, skill-creator 구성 · 루프 · 측정 오류 · 작성 요령 | MoNooNoM, skill-creator |
| 맺음 | 2분 | 내 업무 skill 양식. 도구 칸은 01(글만)부터 시작 | — |
| 부록 | — | 배포 · 이식, hook 활용, 보안 주의, 출처 | — |

### 구현 방식별로 다시 나눔 (2026-12-10)

- **요청**: 사용자 "섹션 구분을 적용 분야가 아니라 구현 방법 기준으로 다시 구성해보면 어떨까? 스킬 프롬프트 위주, mcp tool 로 api 호출, mcp tool 로 로컬 app 제어, 스킬과 mcp의 결합, 스킬의 script 적극 활용 사례(로컬 앱/웹을 스킬로 구현 등)".
- **사용자 다섯 갈래에서 바꾼 것**:
  - "스킬 프롬프트 위주"는 "문서 중심 Skill"로 넓혔습니다. 인기 사례 중 지시문만 있는 skill은 드물고, 대부분 참조 문서를 함께 싣거나(humanizer, K-Dense) 에이전트가 쌓을 자리를 정해 줍니다(LLM Wiki).
  - "script 적극 활용"은 02(스크립트 탑재)와 03(앱 탑재)으로 나눴습니다. 경계는 "사람이 띄워진 화면을 보며 함께 고치는 동안 에이전트가 기다리느냐"입니다. Archify의 브라우저 검사는 에이전트 혼자 하는 확인이라 02, HyperFrames Studio와 MoNooNoM은 03입니다.
  - 04 "CLI 연동 Skill"을 새로 넣었습니다. Google Workspace CLI는 MCP 없이 API를 부르므로 05에 맞지 않고, MCP와 함께 CLI + skill을 내는 벤더(Playwright, Chrome DevTools)도 이 갈래로 보여 줄 수 있습니다. 처음에는 "MCP에서 CLI로 옮겨 간다"고 적었다가 요청 45 확인 뒤 고쳤습니다(아래).
  - 서브에이전트 분담은 갈래로 두지 않고 07 안의 한 쪽으로 넣었습니다. 규모 대응, hook, 배포 · 이식도 여러 갈래에 걸쳐서 공통 패턴과 부록에 둡니다.
- **사용자 결정**: 갈래는 7개(04와 05를 한 장으로 묶는 6개안은 고르지 않음). LLM Wiki를 01 대표로, Archify를 02 대표로.
- **새 대표 사례를 고른 근거**:
  - LLM Wiki: Karpathy의 아이디어 문서(코드 없는 "idea file")를 발표자가 skill로 구현했습니다(`JISUlicious/wiki-on-ai-and-agents`, 공개). `/wiki` skill은 파일 5개 1,220줄이고 스크립트가 없습니다. 위키 페이지 1,590개, 커밋 158개(2026-05-13 ~ 12-09). 같은 계열 저장소 `JISUlicious/llm-wiki`에는 그래프 뷰어 스크립트, PreCompact hook, 위키 MCP 서비스 설계 초안(2026-06-12, draft)이 있어 "갈래를 옮겨 가는 skill" 쪽에 씁니다.
  - Archify(`tt-a1i/archify`, ★107,241, 2026-12-10): 사용자가 쓴 검토 문서(`skills/architecture-skill/docs/archify-review.md`, v3.3.5)를 근거로 썼습니다. 모델은 `candidate.json`만 쓰고 `finalize`가 스키마 → 생성 → 정적 검사 → 브라우저 검사를 돌려 receipt를 남깁니다. 우려점(업데이트 확인, 외부 `llms.txt` 절차, 전역 `CLAUDE.md` 수정)은 부록 보안 주의에 넣었습니다.
- **claude-seo를 07로 옮긴 근거**: 확장 11종의 `install.sh`를 2026-12-10에 읽었습니다. Ahrefs · DataForSEO · Firecrawl · PostHog · banana(이미지 생성) 5종은 MCP 서버를 등록하고, Bing Webmaster · Matomo · Profound · SE Ranking · Shopify · Unlighthouse 6종은 스크립트로 API를 부릅니다. 11종 모두 skill이 하나씩 따라옵니다.
- **분야 고르게(인터뷰 답 4)**는 갈래마다 다른 분야의 사례를 고르는 것으로 지켰습니다. 인터뷰 답 10 · 18의 분야 장 구성은 이 재구성으로 대체됐습니다.
- **시간**: 장 표지가 9개로 늘어 본문이 표지 뒤 40쪽이 됐습니다. 리허설 시간은 쪽마다 60초로 줄였습니다.

### 사실 확인 (ai-wiki 요청 45, 2026-12-10)

재구성 덱에 새로 넣은 사실을 ai-wiki 세션에 물었습니다(원 답변: [sources/ai-wiki-req45-skill-mcp-deck-factcheck.md](sources/ai-wiki-req45-skill-mcp-deck-factcheck.md)). 위키에 없다는 항목은 이 세션에서 저장소를 직접 다시 봤습니다.

| 항목 | ai-wiki 판정 | 직접 확인 · 반영 |
| --- | --- | --- |
| Karpathy LLM Wiki | 맞음(강). gist, 2026-04-04 작성. 반응 규모는 위키에 없음 | 장 표지 출처를 "gist(2026-04-04)"로. "10~15쪽"은 원문의 예라고 밝힘. "RAG처럼 …"을 "질문 때마다 원문에서 다시 찾지 않는다"로 고침(원문은 RAG 대체가 아니라 "just retrieving"과의 대비이고, 커지면 검색을 다시 붙이라고 함). qmd는 선택 사항이고 직접 짠 검색 스크립트도 대안이라고 적음 |
| Archify | 위키에 없음 | 사용자 검토 문서(v3.3.5 소스)와 저장소 ★ 조회가 근거. 그대로 둠 |
| Cloudflare Code Mode | 개념은 맞음(중). 도구 이름은 위키에 없음. 요청 39 조사는 TypeScript로 적음 | 도구 이름과 "JavaScript"는 cloudflare/mcp README 표기를 따름. 위키의 반대 근거(14개 모델 평균 JSON 도구 호출 78.6% 대 코드 77.0%)가 있어 발표에서 "항상 낫다"로 말하지 않음 |
| MCP에서 CLI + skill로 | 위키에 없음. Pi는 "No MCP"에서 MCP를 받아들임(반례) | 저장소 확인: `microsoft/playwright-cli`(★15.8k)에 `skills/playwright-cli/SKILL.md`, `chrome-devtools-mcp`(★63k)에 CLI(`src/bin/chrome-devtools.ts`)와 `skills/chrome-devtools-cli/`. "옮겨 간다"는 추세 표현을 빼고 "MCP와 함께 CLI + skill을 낸다"로 고침 |
| Marketing Skills CLI 약 70개 | 위키에 없음. 요청 39 조사는 skill 53개 | 저장소 확인: skill 53개, `tools/clis/`에 단일 파일 CLI 69개(+ README). 덱을 "69개"로 |
| humanizer(blader) | 위키에 없음(위키의 humanizer는 사용자의 한국어 skill) | 저장소 확인: 실행 파일은 `SKILL.md` 하나, `scripts/`는 패키지 검사용. ★79k. 그대로 둠 |
| Unity · Ableton · Ghidra 구조 | 위키에 없음. Ableton은 요청 39에서 코드로 확인 | 저장소 확인: GhidraMCP는 Ghidra 플러그인이 HTTP 서버(기본 8080)를 열고 Python MCP가 중계. Unity MCP는 에디터 패키지에 `TcpListener`(`StdioBridgeHost.cs`). 셋 다 같은 구조로 둠 |
| Composio 1,000+ | 위키에는 500+ 앱 · 250+ 통합뿐 | README에 "1000+ apps". 덱을 "앱 1,000개 이상(README)"으로 |
| Docker MCP Gateway · n8n | 위키에 없음 | 요청 39 · analysis-docs 조사가 근거. 그대로 둠 |
| Workspace CLI · KiCad · HyperFrames Studio | 위키에 없음(앞 둘은 요청 39와 일치) | Studio의 "사람 검토 후 렌더"는 2026-12-09에 `hyperframes-cli` skill을 직접 읽은 근거. 그대로 둠 |

## 9장 자료 분석 (2026-12-08)

사용자가 "skill-creator와 MoNooNoM 분석부터"를 골라 두 저장소를 읽었습니다.

### skill-creator

anthropics/skills 공개판(로컬 마켓플레이스 체크아웃, 2026-12-04 커밋 `c82f95b`)을 기준으로 봤습니다. Claude 앱에 번들된 판은 파일 몇 개가 조금 다르지만, 발표에는 누구나 볼 수 있는 공개판을 씁니다.

- **구성**: 파일 18개, 약 5,650줄. `SKILL.md`(485줄), 서브에이전트 지시서 3개(`agents/grader.md` 채점, `comparator.md` 블라인드 비교, `analyzer.md` 결과 분석), 스크립트 8개(평가 실행, 벤치마크 집계, 설명 개선, 패키징), 결과를 보는 HTML 뷰어. skill 하나 안에 하위 에이전트용 지시서와 평가 도구가 다 들어 있다는 점 자체가 이 발표의 "skill은 패키지" 사례입니다.
- **품질 루프**: 테스트 질문마다 skill을 쓴 실행과 안 쓴 실행(개선할 때는 옛 판)을 서브에이전트로 동시에 돌립니다. 결과를 기대 항목별로 채점하고 통과율 · 시간 · 토큰을 평균 ± 표준편차로 모은 뒤, 뷰어로 사람에게 보여 주고 피드백을 받아 다시 고칩니다.
- **발동 루프(설명 최적화)**: 써야 할 질문 8~10개와 헷갈리지만 쓰면 안 되는 질문 8~10개를 만듭니다. 질문마다 3번 돌려 발동률을 재고, 60%로 설명을 고치고 남은 40%로 검증하기를 최대 5번 반복합니다. 최종 설명은 학습용 점수가 아니라 검증용 점수로 고릅니다.
- **발동을 재는 방법**(`scripts/run_eval.py`): 설명만 담은 임시 명령 파일을 `.claude/commands/`에 만들고 `claude -p`를 돌려, 출력 스트림에 그 skill을 부르는 호출이 나오는지 봅니다.
- **쓰는 요령**: 설명은 조금 "들이밀듯이" 씁니다. Claude가 skill을 덜 부르는 경향이 있기 때문입니다. 대문자 MUST보다 이유를 설명하고, 테스트 실행마다 비슷한 보조 스크립트를 새로 짜고 있으면 그 스크립트를 skill에 넣으라고 합니다.
- **비개발 청중과 이어지는 대목**: SKILL.md가 "배관공이 터미널을 열 정도"로 사용자가 넓어졌으니 용어를 상대에 맞추라고 적고 있습니다. 첫 단계(Capture Intent)의 네 질문(무엇을 하게 할지, 언제 발동할지, 출력 형식, 테스트가 필요한지)은 10장 "내 업무 skill 적기" 양식과 그대로 이어집니다.

### MoNooNoM

원격 `JISUlicious/monoonom`(공개, 로컬 이름 web-excel)의 `origin/main`을 읽었습니다. 로컬 체크아웃은 건드리지 않았습니다.

- **규모**: 2026-11-04 ~ 12-02, 커밋 42개. skill 폴더(`.agents/skills/monoonom/`)에 파일 64개, 코드 약 1.75만 줄(Python 서버, 웹 화면 JS, 수식 엔진)이 들어 있습니다.
- **배포 구조**: 원본은 Codex · Cursor · Gemini CLI 등이 함께 읽는 `.agents/skills/`에 두고, Claude Code는 `.claude/skills` 링크로, plugin은 `.claude-plugin/skills`로 연결합니다. SKILL.md는 이식판과 Claude Code판 두 개이고, Claude Code판(`allowed-tools` 포함)은 `tools/build_claude_code_skill.py`가 생성합니다. 설치는 plugin 마켓플레이스와 `npx skills add` 두 경로입니다.
- **평가 실행 기록**: 자체 실행기 `tools/run_skill_evals.py`로 2026-11-05에 Haiku · Sonnet · Opus를 돌린 결과가 `docs/dev/skill-evals.md`에 있습니다.

| 모델 | 발동(써야 할 때 10개) | 오발동 없음(10개) | 시나리오 기대 항목(23개) |
| --- | --- | --- | --- |
| Haiku | 5 | 10 | 12 |
| Sonnet | 8 | 10 | 21 |
| Opus | 8 | 10 | 21 |

- **발표에 쓸 만한 장면 셋**
  1. 세 모델 모두 놓친 질문은 화면 언급이 없는 단순 편집 요청이었고, 이때 Sonnet · Opus는 `anthropic-skills:xlsx`를 골랐습니다. 9장 앞부분의 xlsx와 MoNooNoM 비교가 실제로 발동 경쟁이라는 근거입니다.
  2. skill을 부르지 않은 Haiku는 xlsx 안의 XML을 직접 고치고, 묻지 않고 원본 파일을 덮어썼습니다. 미리보기에도 반영되지 않았습니다. "skill이 왜 필요한가"를 보여 주는 장면입니다.
  3. 첫 시나리오 실행은 무효였습니다. Claude Code판의 `allowed-tools` 때문에 skill 호출이 권한 요청이 되는데, `-p` 실행에서는 아무 표시 없이 거부돼 에이전트가 지시 없이 일했습니다.
- **skill-creator와의 차이**: 자체 실행기는 모델 세 개를 한 번씩 돌린 측정입니다. skill-creator의 발동 루프(질문마다 3회, 60/40 분할, 설명 반복 개선)는 `evals/monoonom/trigger_queries.json`에 "Not executed yet"으로 준비만 돼 있습니다. 11-05 평가에서 나온 설명 보강안(B: "openpyxl이나 XML로 직접 고치는 대신 이 skill을 쓸 것")도 보류 상태이고, description은 그 뒤로 이름 변경과 CSV · TSV 지원 문구만 바뀌었습니다.

### 9장 흐름 (11분)

2026-12-10 재구성 뒤로는 "제작 사례" 장(9분)입니다. 9-4의 검토 화면 비교는 03 앱 탑재 Skill 장으로 옮겼고, 나머지 흐름은 그대로입니다.

| 순서 | 시간 | 내용 |
| --- | --- | --- |
| 9-1 | 2분 | 같은 엑셀 일, 두 skill. xlsx는 파일을 직접 고치고 MoNooNoM은 사람과 같은 화면에서 고친다. 둘은 실제로 발동을 두고 경쟁한다(장면 1) |
| 9-2 | 3분 | MoNooNoM을 만든 과정. 한 달, 커밋 42개, skill 폴더 하나에 웹앱 전체. 원본 하나를 링크와 생성으로 여러 하니스에 배포 |
| 9-3 | 2분 | 평가에서 배운 것. 11-05 표 하나와 장면 2 · 3. skill을 안 부르면 원본을 덮어쓰고, 권한 설정 하나로 skill이 조용히 꺼진다 |
| 9-4 | 4분 | skill-creator 뜯어보기. 파일 구성과 두 루프, 쓰는 요령. 품질 루프의 평가 뷰어를 MoNooNoM · HyperFrames Studio와 나란히 놓아 "사람이 보는 화면도 skill 안에 들어간다"를 보여 줌(아래 비교). 발동 루프를 실제로 돌린 이야기: 병렬 실행만으로 결과가 뒤집혔고(recall 6% → 고친 뒤 학습 전부 통과, 검증 7/8), 설명은 고칠 필요가 없었다. "평가 도구도 검증한다". Capture Intent 네 질문으로 10장 양식에 넘김 |

### skill-creator 발동 루프 실행 결과 (2026-12-08, Sonnet)

사용자 선택(b)으로 MoNooNoM(`origin/main` `dd66933`의 skill 폴더를 scratchpad로 내보낸 사본)에 skill-creator 발동 루프를 Sonnet(`claude-sonnet-5-5`)으로 돌렸습니다. 질문 20개(저장소의 `trigger_queries.json`), 질문마다 3회, 학습 12 · 검증 8, 최대 5회입니다. 사용자 저장소와 `~/.claude`는 건드리지 않았습니다.

- **첫 실행은 측정 도구 버그로 무효였습니다.** `run_eval.py`는 실행마다 고유 이름의 임시 명령 파일을 같은 `.claude/commands`에 만듭니다. 10개를 병렬로 돌리면 같은 설명의 사본 10개가 동시에 보이고, Claude가 다른 실행의 사본을 부르면 발동으로 세지 않습니다. 그래서 설명을 아무리 고쳐도 recall이 0~11%였습니다. 같은 질문이 1개씩 돌리면 3/3, 6개 병렬이면 0/3인 것으로 확인했습니다.
- **고친 방법**: scratchpad 사본의 `run_eval.py`만 고쳐 실행마다 별도 프로젝트 폴더를 쓰게 했습니다(원본 skill-creator는 그대로). 고친 뒤 병렬 6개에서 3/3이 나왔습니다.
- **다시 돌린 결과**: 원래 설명 그대로 학습 질문 12개를 모두 통과해(36회 중 35회 정답) 첫 반복에서 끝났습니다(`all_passed`). 검증은 8개 중 7개, 오발동은 0건입니다. 설명 개선안은 나오지 않았습니다.
- **발표에 쓰는 법**: "설명 전후 비교"는 나오지 않았습니다. 대신 9-3 · 9-4에 두 가지를 씁니다. 첫째, 11-05 자체 평가(모델별 1회)에서 놓쳤던 질문이 3회 반복 측정에서는 대부분 잡혔습니다. 둘째, 평가 도구도 검증해야 합니다. 병렬 실행만으로 결과가 거꾸로 나왔습니다.
- 결과 원본: scratchpad `monoonom-eval/results/`(`broken-parallel/`, `fixed/`). scratchpad는 지워질 수 있으니 덱에 쓸 수치는 이 문서를 기준으로 합니다.

### 화면을 띄우는 skill 비교 (2026-12-09)

사용자가 "MoNooNoM 말고 로컬 서버로 UI 미리보기를 쓰는 skill"을 물어서 설치된 skill과 HyperFrames 저장소를 읽었습니다. skill-creator 평가 뷰어를 9-4에 넣자는 데 사용자가 동의했습니다(A).

| skill | 서버를 띄우는 곳 | 누가 화면을 보나 | 사람의 입력이 에이전트에 돌아가는 길 |
| --- | --- | --- | --- |
| skill-creator 평가 뷰어 | `eval-viewer/generate_review.py`, `127.0.0.1` HTTP 서버 + 브라우저 열기 | 사람 | 결과마다 적은 피드백이 `feedback.json`에 저장되고 다음 반복이 읽음. 화면이 없으면 `--static`으로 HTML 한 장 |
| HyperFrames Studio | `npx hyperframes preview --background`(기본 포트 3002, `127.0.0.1`) | 사람(타임라인 · 코드 편집기 · 미리보기) | Studio에서 고친 것은 원본 HTML에 저장, 에이전트가 고친 파일은 Studio가 다시 읽음. "이거 고쳐 줘"는 `preview --context --json --context-fields selection`으로 사람이 클릭한 요소를 읽음 |
| MoNooNoM | `xl.py serve`, URL에 토큰 | 사람과 에이전트가 같은 통합 문서 | 둘이 같은 통합 문서를 함께 편집 |
| webapp-testing | `scripts/with_server.py`가 개발 서버를 띄우고 포트가 열리면 Playwright 실행 | 에이전트(headless 스크린샷 · DOM) | 없음. 에이전트가 직접 확인 |
| unslop · frontend-slides | `story.mjs`, `export-pdf.sh`가 임시 서버 | 렌더러 | 없음. MP4 · PDF를 뽑으려고 잠깐 띄움 |

- **HyperFrames Studio에서 본 것**(저장소 `heygen-com/hyperframes` 커밋 `ac12cfd`, 2026-12-09):
  - `packages/studio`는 React 19 · CodeMirror 6 · Vite 앱이고 파일이 약 2,200개입니다. 사용자의 장면을 iframe에 그리고, 선택 상자 같은 편집 표시는 iframe 밖 Studio 문서에 겹쳐 그립니다. 렌더할 때 편집 표시가 영상에 찍히지 않게 하려는 구조입니다(`packages/studio/AGENTS.md`).
  - `hyperframes-cli` skill은 "확인을 통과했다고 바로 렌더하지 말고, Studio 주소(`http://localhost:<포트>/#project/<이름>`)를 사람에게 주고 기다리라"고 적습니다. `#project/` 해시가 빠지거나 서버가 죽어 있으면 빈 주소가 되니 HTTP 200을 확인하라는 지시도 있습니다. Studio를 "보는 곳이 아니라 검토하는 곳"이라고 부릅니다.
  - 선택 요소를 넘겨받을 때 "스크린샷으로 추측하지 말고 CLI가 주는 안정된 대상(`data-hf-id`)을 쓰라"고 합니다. 선택이 없으면 사람에게 클릭해 달라고 하라고 적혀 있습니다.
  - 접근 제한: 서버는 `127.0.0.1`에만 열리고, Host 헤더 허용 목록과 비밀 · VCS 경로 차단(`vite.private-files.ts`)이 있습니다. MoNooNoM 같은 URL 토큰은 `preview.ts`에서 찾지 못했습니다.
- **발표에 쓰는 법**(2026-12-10부터 03 앱 탑재 Skill 장의 "검토 화면" 쪽): 처음에는 9-4 품질 루프 다음 쪽에 세 가지를 한 줄씩 놓습니다. 평가 뷰어는 "피드백이 파일로 돌아오는 검토 화면", Studio는 "사람이 고치고 클릭으로 가리키는 편집 화면", MoNooNoM은 "둘이 같은 문서를 쓰는 작업 공간"입니다. 7장 21쪽(영상을 HTML로 쓴다)에는 Studio를 한 줄만 언급하고 9-4에서 다시 부릅니다.
- **고려한 대안**: HyperFrames Studio를 7장에 한 쪽으로 따로 두는 안도 있었습니다. 7장은 이미 4~5분에 두 사례라서 9-4 비교 쪽에 묶었습니다. webapp-testing과 unslop은 사람이 보는 화면이 아니라서 발표에서는 빼고 이 문서에만 남깁니다.

## 남은 일

- skill-creator의 병렬 실행 버그를 anthropics/skills에 알릴지 정합니다.
- 사례 화면 이미지를 확보합니다. 저장소 README 이미지를 쓰면 출처를 적습니다.
- 수치와 설명은 덱을 만들 때 ai-wiki 세션에 다시 확인합니다.

## 변경 이력

- 2026-12-10: ai-wiki 요청 45 사실 확인 결과와 반영 내용을 더하고, "MCP에서 CLI로 옮기는 흐름"을 "MCP와 함께 CLI + skill을 낸다"로 고침
- 2026-12-10: 장 구성을 분야별에서 구현 방식 일곱 갈래로 바꿈. LLM Wiki(01) · Archify(02) 대표, claude-seo를 결합(07)으로, Cloudflare를 본문(05)으로
- 2026-12-09: 화면을 띄우는 skill 비교(평가 뷰어 · HyperFrames Studio · MoNooNoM · webapp-testing · unslop)를 더하고 9-4에 평가 뷰어 쪽을 넣음(9장 11분)
- 2026-12-08: skill-creator 발동 루프 실행 결과(병렬 측정 버그와 수정 후 결과)를 더하고 9-3 · 9-4 흐름에 반영함
- 2026-12-08: 9장 자료 분석(skill-creator 공개판 구조와 두 루프, MoNooNoM 배포 구조와 11-05 평가 결과)과 9장 흐름을 더함
- 2026-12-08: 문서 작성. 인터뷰 다섯 차례의 답, 정한 것과 대안, 장별 구성안(10장 + 부록), 남은 일
