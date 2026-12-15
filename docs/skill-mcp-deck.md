# "AI 에이전트 활용" 발표 덱

제목: AI 에이전트 활용, 부제: Skill과 MCP를 통한 다양한 에이전트 확장 사례(2026-12-11 사용자 지정. 앞 제목은 "엑셀부터 Blender까지", 부제 "구현 방식별 Agent Skills · MCP 활용"). 기획과 인터뷰 답은 [skill-mcp-talk-plan.md](skill-mcp-talk-plan.md), 사례 근거는 [skill-mcp-creative-cases.md](skill-mcp-creative-cases.md)에 있습니다.

## 상태

- 2026-12-09: 초안 완성. [skill-mcp-slides.html](../skill-mcp-slides.html), [skill-mcp-slides.pdf](../skill-mcp-slides.pdf) (본문 34쪽 + 부록 5쪽 = 39쪽).
- 2026-12-10: 장을 구현 방식 일곱 갈래로 다시 나눔. 본문 41쪽 + 부록 4쪽 = 45쪽.
- 2026-12-15: 사례 그림 쪽 다섯을 넣어 본문 45쪽 + 부록 4쪽 = 49쪽(아래 "동작 예시 그림 쪽").
- 2026-12-15: 부록을 배포 · 이식과 보안 주의 두 쪽으로 줄여 본문 45쪽 + 부록 2쪽 = 47쪽(hook 활용 · 출처 쪽 삭제).
- 2026-12-15: 제작 사례의 MoNooNoM 평가 쪽을 지워 본문 44쪽 + 부록 2쪽 = 46쪽.
- 2026-12-10: 사용자 요청으로 같은 HTML을 아티팩트 "엑셀부터 Blender까지"로 올림(비공개): https://claude.ai/artifact/6oMmPsTEawfEvMpVNbLrWA . 아티팩트 규칙에 따라 `<meta name="claude:search">`를 더했습니다. 덱을 고치면 `build.py` 실행 후 같은 아티팩트에 다시 올립니다.
- 2026-12-11: 사용자 지시로 표지와 2~9쪽 문구 · 도식을 고침(아래 "2026-12-11 수정"). 같은 날 사용자 결정으로 07 대표를 n8n-mcp + n8n-skills로 바꿈(아래 "07 대표를 n8n으로"). 같은 아티팩트에 다시 올리고 이름도 "AI 에이전트 활용"으로 바꿈.
- 2026-12-10: 재구성 때 새로 넣은 사실을 ai-wiki 요청 45로 확인하고 고침(→ talk-plan "사실 확인 (요청 45)"). 분야별 판에 있던 수치 전체를 다시 확인한 것은 아닙니다. 사례 화면 이미지 대신 도식을 썼습니다.

## 만드는 방식

사용자 요청("이전과 같은 스타일, 같은 기능의 html")에 따라 앞 발표([llm-to-ai-agent-deck.md](llm-to-ai-agent-deck.md))의 디자인과 조작 기능을 그대로 씁니다.

- **원본은 스크립트**: `tools/skill_mcp_slides/build.py`가 쪽 내용을 담고, 실행하면 저장소 루트에 `skill-mcp-slides.html`을 씁니다.
  - `common.css` · `controls.html`: 앞 덱 HTML에서 그대로 옮긴 틀과 조작 코드(넘기기, `#번호` 이동, 목록 G, 펜 P · 지우기 C, 리허설 R, 인쇄용 CSS).
  - `theme.css`: 시안 D(#EDEDEA 바탕, #F0591E 포인트, 알약 노드, Space Grotesk + Noto Sans KR)와 이 덱의 칸 · 표 · 흐름 · 장 표지 부품.
- **앞 덱과 다른 점**
  - claude.ai Slides 아티팩트를 거치지 않았습니다. 앞 덱은 다이어그램 한 장을 장마다 키워 가는 구조라 아티팩트 편집기가 맞았지만, 이번은 표 · 카드 · 흐름이 많은 40쪽 넘는 덱이라 스크립트 한 곳에서 고치는 편이 빠릅니다. 아티팩트가 필요하면 이 HTML을 올리면 됩니다.
  - 리허설 시간을 쪽마다 30초에서 60초로 바꿨습니다(발표 45분, 표지 뒤 40쪽 가운데 장 표지 9쪽은 빨리 넘김). 처음 39쪽 판에서는 75초였습니다. 게이지 한도도 ±120초에서 ±300초로.
  - 갈래마다 장 표지(큰 갈래 번호, 갈래 이름, 대표 사례, 용도 중심 부제, 저장소 주소)를 둡니다. 수치 세 개는 2026-12-11에 사용자 요청으로 뺐습니다.
- **PDF**: 로컬 서버로 띄운 HTML을 헤드리스 Chrome `--print-to-pdf`로 내보냅니다. 장 표지가 인쇄 때도 flex로 놓이게 인쇄용 규칙을 하나 더했습니다.
- **검증**(45쪽 판, 2026-12-10): 내장 브라우저에서 새 쪽을 눈으로 보고, 스크립트로 본문이 꼬리 문장(850px) 아래로 내려가거나 오른쪽 여백을 넘는 요소가 없는지 확인했습니다. PDF는 쪽 수(45)와 축소 이미지로 확인했습니다.

## 쪽별 구성안 (2026-12-10, 구현 방식별)

장과 시간은 [skill-mcp-talk-plan.md](skill-mcp-talk-plan.md)의 장별 구성안을 따릅니다. 사례 화면 이미지는 아직 확보하지 않아 도식으로 대신합니다. 분야별로 나눴던 39쪽 판은 git 이력과 이 문서의 변경 이력에 남깁니다.

| 쪽 | 장 | 제목 | 화면 |
| --- | --- | --- | --- |
| 1 | 표지 | AI 에이전트 활용 | 제목, 부제 "Skill과 MCP를 통한 다양한 에이전트 확장 사례", 발표자 · 날짜 |
| 2 | 도입 | 에이전트 활용 분야 | 3 + 3칸(위키, 다이어그램, HTML 영상, Workspace, 클라우드, PCB · 3D). SEO는 뺌. 꼬리: "코딩 에이전트에 Skill과 MCP를 구성해 다양한 분야의 기능으로 확장한다" |
| 3 | 도입 | 모델과 확장 | 에이전트 → (Skill, MCP) → 기능들 순서. SEO는 뺌. 꼬리: "같은 모델과 에이전트에 다양한 확장 기능을 부여"(2026-12-14 사용자 문구). 말할 문장: "오늘은 확장을 붙이는 방식 일곱 가지를 본다" |
| 4 | Skill · MCP | Agent Skills | 폴더 구성, 설명(늘 컨텍스트에) · 본문(절차 · 판단 지시) · 자원(데이터 · 에셋 · 스크립트). 꼬리: "특화된 기능의 절차와 규칙을 담은 작업 명세서" |
| 5 | Skill · MCP | MCP | 클라이언트(에이전트, "에이전트 내부에서 MCP 서버에 접속 및 호출") ↔ 서버(날씨 서버의 예: `get_forecast` 지역 날씨 예보 · `get_alerts` 기상 특보) → 바깥 시스템(날씨 API). 꼬리: "에이전트에게 도구를 제공하는 표준 연결 방식" |
| 6 | Skill · MCP | Skill과 MCP의 역할 | Skill = 작업 지시서, MCP = 작업 도구. 꼬리: "에이전트의 기능을 확장하는 표준 기술" |
| 7 | Skill · MCP | 구현 사례 | 구현 방향 · 사례 · 작업 흐름 표(분야 열 뺌). 사례 열은 대표를 맨 앞에 굵게 두고 보조 사례를 이어 씀(2026-12-14 사용자 지시로 대표 · 보조 두 열을 합침, 표 글자 크기도 보통으로). 꼬리: "Skill과 MCP의 기능 범위에 따라 다양한 구현 방식. 필요에 따라 함께 동작하도록 구성"(2026-12-14 사용자 문구. 다른 꼬리처럼 끝 마침표는 뺌) |
| 8 | 01 문서 중심 Skill | LLM Wiki | 장 표지: 부제 "개인화 위키 구축을 위한 자료 요약 및 정리 자동화", 수치 없음 |
| 9 | 01 | LLM Wiki 구조 | 발표자 구현의 파일 트리(CLAUDE.md, Skill 5개 파일, sources/, wiki/ 아래 폴더. 쪽수는 뺌) + ingest · query · lint. 꼬리: "index, log, 문서 간 참조 링크로 연결된 위키를 구성" |
| 10 | 01 | 지식을 담는 방식 | humanizer(★79k, SKILL.md 한 파일) vs LLM Wiki(폴더 내 문서 정리 · 관리 · 검색 방법 기술). 보조 사례 칸 없음. 꼬리: "작업 수행에 필요한 지식과 절차를 문서만으로 구성" |
| 11 | 02 스크립트 탑재 Skill | Archify | 장 표지: 부제 "아이디어나 코드베이스로부터 HTML 구조도 작성과 검사 자동화", 수치 없음 |
| 12 | 02 | Archify 파이프라인 | candidate.json → finalize(스키마 → 생성 → 정적 → 브라우저) → HTML + receipt. 라우터 SKILL.md, 수리 절차, 보고 규칙 |
| 13 | 02 | 결과 검사 스크립트 | Anthropic Office Skills(docx · xlsx · pptx, OOXML) vs Archify. 보조 사례 칸 없음. 꼬리: "지식과 절차는 문서로, 엄격한 규칙은 스크립트로" |
| 14 | 03 앱 탑재 Skill | HyperFrames | 장 표지: 부제 "HTML 기반 영상 제작과 로컬 화면을 통한 사람 검토", 수치 없음 |
| 15 | 03 | HTML 영상 제작 | 장면 → 검사 → Studio 검토 → MP4. 주소를 주고 기다림, 클릭한 요소를 읽음 |
| 16 | 03 | 검토 화면 | Studio · skill-creator 평가 뷰어 · MoNooNoM 표. 02와 다른 점(사람이 함께 고치는 동안 기다림) |
| 17 | 04 CLI 연동 Skill | Google Workspace CLI | 장 표지: 부제 "Gmail · Drive · Calendar 등 Workspace 업무의 명령 실행과 Skill 자동 생성", 수치 없음 |
| 18 | 04 | 명령 생성 | Discovery 문서 → 실행 시점에 명령 |
| 19 | 04 | Skill 자동 생성 | 매시간 skill 95개, 위험 메서드 제외. CLI + Skill을 함께 내는 곳(Playwright · Chrome DevTools, Marketing Skills CLI 69개) |
| 20 | 05 API 연동 MCP | Cloudflare MCP | 장 표지: 부제 "클라우드 관리 API 2,594개를 도구 3개와 코드로 검색 · 호출", 수치 없음 |
| 21 | 05 | Code Mode | search → execute → 결과만. 약 200만 · 1,170,523 · 약 1,100 토큰 비교. 곁들임 Docker MCP Gateway, Composio |
| 22 | 06 앱 조종 MCP | Blender · Figma | 장 표지: 부제 "3D 모델링 · UI 디자인 앱을 대화형으로 조작", 수치 없음(2026-12-14 KiCad를 빼면서 23쪽 "KiCad MCP 기능"을 지움) |
| 23 | 06 | Blender 조종 | 코드 실행, look, 에셋 · 3D 생성, 채팅 안 뷰포트 |
| 24 | 06 | 플러그인 + MCP 중계 구조 | Blender 소켓 · Figma WebSocket. 주의: Blender 소켓 인증 없음 |
| 25 | 07 Skill · MCP 결합 | n8n-mcp + n8n-skills | 장 표지: 부제 "워크플로 자동화 도구 n8n의 노드 지식 MCP와 작성 절차 Skill 결합", 수치 없음 |
| 26 | 07 | 플러그인 구성 | n8n-skills 플러그인(Skill 15개 · hook) → n8n-mcp 서버(도구 29개) → n8n 인스턴스. 문서 · 검증 도구 7개(연결 없이), 관리 도구 22개(API 키 필요). 노드 4,104개 · 템플릿 2,352개 DB(2026-12-15 갱신, 이전 3,870) |
| 27 | 07 | 호출 시점의 Skill 연결 | 라우터 Skill → 전문 Skill 14개. hook(세션 시작 주입, MCP 도구 7종 호출 직전 안내) · 규칙 · 평가 사례 68개. 보조 사례 claude-seo, Knowledge Work Plugins |
| 28 | 공통 패턴 | 판단 · 실행 · 지식의 위치 | 일곱 대표 사례 표 |
| 29 | 공통 패턴 | 규모 대응 방식 | 도구 검색 · 지식 검색 · 조건부 읽기 · 생성한다 |
| 30 | 공통 패턴 | Skill의 단계적 확장 | LLM Wiki: index.md → 검색 스크립트 → qmd CLI · MCP → 위키 MCP 서비스. 말할 문장: "글로 시작해 막히는 곳에 도구를 더한다" |
| 31 | 제작 사례 | 직접 만든 Skill | 장 표지(번호 자리에 +): 부제 "엑셀 협업 Skill MoNooNoM 제작과 skill-creator를 통한 평가 · 개선", 수치 없음 |
| 32 | 제작 사례 | xlsx와 MoNooNoM | 02 xlsx vs 03 MoNooNoM, 발동 경쟁 |
| 33 | 제작 사례 | MoNooNoM 구성 | 파일 64개 · 1.75만 줄, 원본 하나 → 세 배포 경로 |
| 34 | 제작 사례 | MoNooNoM 평가 | 11-05 표, 원본 덮어쓰기, allowed-tools로 조용히 꺼짐 |
| 35 | 제작 사례 | skill-creator 구성 | SKILL.md 485줄, 에이전트 3, 스크립트 8, 평가 뷰어 |
| 36 | 제작 사례 | 평가 루프 | 품질 루프와 발동 루프 |
| 37 | 제작 사례 | 측정 오류 | 병렬 6% → 고친 뒤 35/36 |
| 38 | 제작 사례 | 작성 요령 | 네 가지. 반복 코드 번들이 01 → 02로 옮기는 순간 |
| 39 | 맺음 | 내 업무 Skill 양식 | 도구 칸: 처음엔 글만, 반복되면 스크립트, 사내 드라이브는 MCP |
| 40 | 맺음 | 같은 모델, 다른 일 | 메시지 반복, 질의응답 |
| A1 | 부록 | 배포 · 이식 | npx skills, spec-kit, Impeccable, Financial Services, MoNooNoM |
| A2 | 부록 | hook 활용 | context-mode, claude-mem, planning-with-files |
| A3 | 부록 | 보안 주의 | 로컬 서버, 코드 실행, skill의 바깥 연결(Archify), 약관 위험 |
| A4 | 부록 | 출처 | 갈래별 대표와 곁들임 저장소, ★ 기준일 |

### 구성에서 정한 것

- **제목은 설명형 라벨, 주장은 꼬리 문장으로**: 구성안의 "말로 PCB를 설계한다" 같은 주장형 제목을 "KiCad MCP 기능"처럼 짧은 명사구로 바꾸고, 주장은 쪽 아래 설명 문장(말할 문장)으로 옮겼습니다. 사용자가 앞 기획안에서 제목을 고친 방식(도입만 질문형)을 따랐습니다.
- **장 이름**: 메타 줄의 장 이름은 도입, Skill · MCP, 갈래 이름 일곱 개, 공통 패턴, 제작 사례, 맺음, 부록입니다. 갈래 이름은 짧은 명사구에 꼬리를 맞췄습니다(01~04는 "… Skill", 05 · 06은 "… MCP", 07은 "결합").
- **40쪽 예시**: "주간 매출 보고"는 양식을 보여 주려고 지어낸 예시입니다. 실제 사례가 아닙니다.

- **갈래마다 장 표지 + 두세 쪽**: 장 표지에서 "무엇이 되나"를 먼저 보이고, 다음 쪽에서 그 갈래의 구조를 봅니다. 구현 방식이 장의 기준이 되면서 "구현은 부록으로"(인터뷰 답 7)보다 구조 그림이 본문에 더 들어왔습니다. 대신 코드 대신 흐름도로 그립니다.
- **Cloudflare를 부록에서 본문으로**: 05 API 연동 MCP의 대표라서 MCP 다이어트 쪽(옛 A1)을 05 장으로 옮기고 부록은 4쪽이 됐습니다.
- **검토 화면 쪽을 03으로**: 앱 탑재 Skill의 핵심이 사람이 보는 화면이라 제작 사례 장에서 옮겼습니다.
- **2장은 세 쪽**: 독립 발표라 skill과 MCP를 처음 듣는 사람이 있습니다. "머리와 손"은 핵심 메시지 후보에서 떨어졌지만 설명 비유로는 씁니다.
- **제작 사례 장이 가장 깁니다(장 표지 포함 8쪽)**: 청중 목표 "만들기"와 발표자 본인 프로젝트를 여기에 모았습니다. 시연이 없으므로 표와 그림으로 보여 줍니다.

## 2026-12-11 수정

사용자가 표지와 2~9쪽 문구를 직접 정해 줬습니다. 정한 문구는 그대로 쓰고, 맞춤법(수천 개, API)과 문장 끝만 덱 문체에 맞췄습니다.

- 2쪽 카드 문구를 사용자 문구로 바꿨습니다. 사용자가 따로 말하지 않은 Workspace 카드는 남기고 문장 끝만 "처리"로 맞췄습니다.
- 3쪽에서 CLI · 스크립트 노드를 뺐습니다. 사용자가 준 순서가 "에이전트 - (skill, mcp) - (기능들)"이라 두 노드만 둡니다.
- 5쪽 함수 예시는 처음에 KiCad MCP의 실제 도구 이름(`search_tools` 등)을 썼습니다. 2026-12-14 사용자가 "청자에게 더 친숙한 단순한 예시"를 요청해, MCP 공식 빠른 시작의 날씨 서버(`modelcontextprotocol/quickstart-resources`의 `weather.py`, `gh api`로 확인)에 있는 도구 두 개 `get_forecast` · `get_alerts`로 바꿨습니다. 이 서버가 부르는 API는 미국 기상청(api.weather.gov)이라, 바깥 시스템 설명은 "기상청" 대신 "기상 예보 · 특보 데이터"로 적었습니다(한국 청중이 한국 기상청으로 읽지 않게). 캘린더 · 메일 같은 예도 생각했지만, 실제로 있는 공식 예제라 이름을 그대로 보여 줄 수 있는 쪽을 골랐습니다.
- 9쪽 파일 트리의 폴더와 쪽수는 2026-12-11 `gh api`로 본 `wiki-on-ai-and-agents` 기준입니다(sources 867, concepts 397, entities 278, queries 32, comparisons 13, 최상위 3개 = 1,590). 원본 `sources/`는 `.gitignore`로 저장소에 없습니다.
- "갈래"라는 말은 7쪽 표에서만 "구현 방향"으로 바꿨습니다. 29쪽 표 머리와 31쪽 제목 등 다른 쪽은 그대로입니다.

### 10쪽 이후 문장 다듬기 (2026-12-11)

사용자가 "고친 거 스타일 참고해서 뒷부분도 문장 한 번씩 다듬어 달라"고 했습니다. 사용자가 직접 고친 앞쪽 문구에서 본 규칙을 10쪽부터 부록까지 적용했습니다. 사실과 수치는 바꾸지 않았습니다.

- **하단 문구**: 대비 · 주장형 두 문장("결정적인 검사는 스크립트로 뺀다. 모델의 감에 맡기지 않는다.")을 그 쪽 내용을 요약하는 명사 종결 한 줄로 바꿨습니다("모델은 초안 작성, 형식 검사와 렌더링은 스크립트가 처리"). 앞쪽에서 제가 "~한다"로 바꿨던 2 · 7 · 9쪽 문구도 사용자 원문처럼 명사 종결로 되돌렸습니다.
- **카드 본문**: "~한다" 서술을 개조식 명사 종결로 바꿨습니다(수정, 기록, 수록, 검색 · 호출).
- **은유를 일반 용어로**: "눈 · 재료" → "렌더 확인 · 에셋 · 3D 생성", "들이밀듯이" → "적극적으로", "얇은 중계" → "중계", "곁들임" → "보조 사례"(7쪽 표의 열 이름과 맞춤), "갈래" → "구현 방향"(29쪽 표 머리, 31쪽 제목, 부록 출처).
- **제목**: 은유 · 대구형 제목 네 개만 설명형으로 바꿨습니다(10 · 13 · 29 · 31쪽). 나머지 제목은 그대로입니다.
- **장 표지**: 8쪽처럼 모든 장 표지의 수치 세 개를 지우고, 부제를 용도 중심("~ 자동화", "~ 대화형으로 조작")으로 바꿨습니다. Cloudflare는 수치가 핵심이라 부제에 "API 2,594개를 도구 3개"를 남겼습니다. 지운 수치(★ 등)는 git 이력과 위 구성안의 옛 판에 있습니다.
- **그대로 둔 것**: 3쪽 하단 문구(사용자가 도식만 고치고 문구는 두었음), 41쪽 맺음 큰 문장("에이전트를 바꾸는 건 모델보다 확장이다"), 표 안의 짧은 셀.

### 07 대표 사례 후보 (조사만, 2026-12-11)

사용자가 SEO를 2 · 3쪽에서 빼면서 07 대표를 다른 사례로 찾아 달라고 했습니다. 하위 에이전트가 `gh api`로 후보를 보고, Atlassian 수치는 직접 다시 확인했습니다.

| 후보 | 저장소 · ★(12-11) | Skill과 MCP | 판단 |
| --- | --- | --- | --- |
| Atlassian(Jira · Confluence) | atlassian/atlassian-mcp-server · 1,214 | SKILL.md 21개(현행 15 + v1 6), `.mcp.json`이 원격 서버 `mcp.atlassian.com/v2/mcp`. SKILL.md가 `createJiraIssue` 같은 도구 이름을 단계마다 부름 | 추천. 벤더 공식, 분담이 글로 보이고, "회의록 → Jira 할 일"을 누구나 알아들음 |
| Notion | makenotion/claude-code-notion-plugin · 521 | SKILL.md 13개 + 원격 Notion MCP | 친숙하지만 SKILL.md가 도구 이름을 일부러 쓰지 않음 |
| n8n-mcp + n8n-skills | czlonkowski · 23k / 6.8k | 도구 이름을 가장 촘촘히 부름 | 결합 근거는 가장 강하나 n8n을 모르는 청중이 많음. 보조로 유지(조사 때 판단) |

대안으로 본 Supabase · Hugging Face · Stripe · Sentry는 개발자 대상이라, Figma 공식 가이드는 06과 겹쳐서 뺐습니다. 대표를 바꾸면 26~28쪽, 29쪽 표, A4 출처를 함께 고칩니다.

### 07 대표를 n8n으로 (2026-12-11)

사용자가 "n8n으로 가자. 나름 자동화 도구로 유명세를 타서 괜찮을 것 같다"고 정했습니다. 조사 때 걱정한 "n8n을 모르는 청중"보다 n8n 자체의 인지도(n8n-io/n8n ★213k)를 더 봤습니다. Atlassian은 추천안이었지만 고르지 않았습니다.

`gh api`로 두 저장소를 직접 보고 쪽을 새로 짰습니다(2026-12-11).

- **n8n-mcp**(czlonkowski, ★23,370, MIT): 도구 29개. `src/mcp/tools.ts`의 문서 · 검증 도구 7개(`search_nodes`, `get_node`, `validate_node`, `validate_workflow`, `search_templates` 등)는 n8n 연결 없이 내장 DB로 동작하고, `tools-n8n-manager.ts`의 관리 도구 22개(`n8n_create_workflow`, `n8n_update_partial_workflow`, `n8n_test_workflow`, `n8n_manage_credentials` 등)는 n8n API 키가 필요합니다. README 기준 노드 3,870개(코어 809 + 커뮤니티 3,061), 템플릿 2,352개(2026-12-11 확인). 2026-12-15 README는 노드 4,104개(코어 810 + 커뮤니티 3,294)로 갱신됨. DB(SQLite `data/nodes.db`)는 npm 패키지 · Docker 이미지에 미리 들어 있고, n8n-skills 플러그인의 `mcp.json`은 개발자 호스팅 서버(`api.n8n-mcp.com`)를 등록합니다. n8n 공식이 아닌 커뮤니티 서버이고, n8n에도 내장 MCP 서버가 따로 있습니다(README의 비교 표).
- **n8n-skills**(같은 저자, ★6,783, MIT, 플러그인 v1.39.0): SKILL.md 15개 = 라우터 `using-n8n-mcp-skills` + 전문 Skill 14개. `mcp.json`이 원격 서버 `api.n8n-mcp.com/mcp`를 등록합니다. `hooks/hooks.json`에 SessionStart(라우터 Skill 주입), PreToolUse 7개(예: `n8n_create_workflow` 직전 `n8n-workflow-patterns` 안내), PostToolUse 1개가 있습니다. hook 스크립트는 n8n-io/skills(Apache-2.0)에서 가져와 고친 것이라고 적혀 있습니다. `evaluations/` 아래 평가 사례 JSON 68개.
- Skill 문서 전체에서 MCP 도구 이름이 나오는 줄은 771줄(`get_node` 182회, `validate_node` 72회 등)입니다. "Skill이 MCP 도구 사용 절차를 안내"하는 결합을 가장 분명히 보여 주는 근거라 7쪽 작업 흐름도 그렇게 적었습니다.
- hook은 Skill · MCP 밖의 장치지만(부록 A2), 이 사례에서는 MCP 호출 시점에 Skill을 연결하는 역할이라 28쪽에 넣었습니다. README가 hook은 Claude Code 플러그인 설치에서만 동작한다고 밝힙니다.
- claude-seo는 보조 사례로 내려 28쪽 보조 사례 칸과 7쪽 표, A4 보조 목록에 남겼습니다. 29쪽 07 행은 "n8n · Skill 15개 + hook · n8n-mcp 도구 29개 · 노드 · 템플릿 DB"입니다.
- 2 · 3쪽(활용 분야)에는 사용자가 SEO를 뺀 뒤 07에 해당하는 분야가 없습니다. 워크플로 자동화를 더할지는 사용자에게 물었습니다.
- 이 수치는 ai-wiki로 따로 확인하지 않았고 저장소를 직접 본 값입니다.

### KiCad · Ableton · Ghidra 제외 (2026-12-14)

사용자가 "kicad, ableton, ghidra도 빼자"고 했습니다. 고친 곳:

- 23쪽 "KiCad MCP 기능"을 지웠습니다. 본문 40쪽 + 부록 4쪽 = 44쪽이 되어, 위 쪽별 표의 24쪽 이후 번호를 하나씩 당겼습니다.
- 06 장 표지: "Blender · Figma", 부제 "3D 모델링 · UI 디자인 앱을 대화형으로 조작". 7쪽 표 06 행은 "**Blender · Figma** · Unity", 중계 구조 쪽 하단 문구는 "Unity도 같은 구조".
- 2쪽 카드: "PCB 설계 · 3D 장면" → "3D 장면 · UI 디자인", 본문 "설계도나 3D 모델링을…"의 "설계도"를 "UI 디자인이나"로 바꿨습니다(PCB가 빠져 "설계도"가 가리킬 것이 없어짐). 3쪽 노드 "PCB · 3D" → "3D · UI 디자인".
- 판단 · 실행 · 지식 표 06 행: "Blender · Figma · 대화 · MCP + 앱 안 플러그인 · 렌더 확인 · 에셋 검색". 이전의 "번들 Skill"과 "도구 분류"는 KiCad 것이라 뺐습니다(Blender MCP 저장소에는 SKILL.md가 없음).
- 규모 대응 방식의 "도구 검색" 예: KiCad 도구 263개 대신 "n8n: 노드 3,870개 → `search_nodes`"를 넣었습니다(2026-12-15에 4,104개로 갱신).
- A4 출처에서 KiCAD-MCP-Server를 뺐습니다. 검색 설명 메타의 쪽 수도 44쪽으로.
- 7쪽 04 행 작업 흐름: "셸의 CLI → 원격 API" → "셸에서 CLI 명령 실행". 사용자가 "Playwright CLI가 원격 API냐"고 물어 확인해 보니, Playwright CLI와 Chrome DevTools는 로컬 브라우저를 조작하므로 원격 API 설명은 Google Workspace CLI에만 맞았습니다. "CLI → 원격 API · 브라우저"(대상을 모두 적기)와 함께 제안했고, 사용자가 대상을 빼는 짧은 쪽을 골랐습니다.
- Knowledge Work Plugins는 Anthropic 저장소(`anthropics/knowledge-work-plugins`, ★38k, Claude Cowork용 지식 노동자 플러그인 모음)라고 사용자에게 답했습니다.

### 9 · 10 · 13쪽 (2026-12-14)

사용자 지시로 고쳤습니다. 문구는 사용자가 준 그대로이고, "AI 글쿠 → AI 티가 많이 나는"은 10쪽의 "AI 글투"를 바꾼 것으로 읽었습니다.

- **9쪽**: 파일 트리와 카드 제목에서 페이지 수를 뺐습니다. query 카드와 하단 문구를 사용자 문구로.
- **10쪽**: humanizer 첫 항목, LLM Wiki 셋째 항목("지시문 1,220줄, 스크립트 없음")을 바꾸고 K-Dense 보조 사례를 지웠습니다. K-Dense는 7 · 29쪽과 A4 출처에 남아 있습니다.
- **13쪽**: UI/UX Pro Max 대신 Anthropic Office Skills를 왼쪽에 두고 보조 사례 칸을 지웠습니다. UI/UX Pro Max는 7 · 29쪽과 A4에 남아 있습니다. "검색" 사례가 없어져 제목을 "검색 스크립트와 검사 스크립트"에서 "결과 검사 스크립트"로 바꿨습니다(사용자 지시가 아닌 판단).
- **13쪽 근거**(`anthropics/skills` ★207,909, `gh api`로 2026-12-14 확인): docx · pptx는 압축을 풀어 XML을 직접 고친 뒤 `scripts/office/validate.py`로 XSD 검사, xlsx는 openpyxl로 편집하고 `scripts/recalc.py`로 수식 재계산. 지운 보조 사례 칸의 "XSD 117개"는 같은 39개가 세 Skill에 복사된 것을 모두 센 수라, 새 문구에는 개수를 쓰지 않았습니다.

### 모바일 확대 때 다시 불러오는 것처럼 보이던 문제 (2026-12-11)

사용자가 "HTML 슬라이드를 확대만 하면 자꾸 리로드된다"고 알렸습니다. 덱 스크립트에는 페이지를 다시 불러오는 코드가 없어서, 원인을 두 가지로 봤습니다.

- **확대가 바로 풀림**: `fit()`이 `innerWidth` · `innerHeight`로 배율을 정하고 `resize` 때마다 다시 계산했습니다. 모바일에서 손가락으로 확대하면 `innerWidth`가 확대한 만큼 줄어 `resize`가 나므로, 슬라이드가 그만큼 다시 작아져 처음 화면으로 돌아간 것처럼 보였습니다. 확대와 무관한 레이아웃 뷰포트 크기(`document.documentElement.clientWidth` · `clientHeight`)를 쓰도록 바꿨습니다(`controls.html`).
- **당겨서 새로고침**: 확대한 채 아래로 끌면 브라우저나 앱의 당겨서 새로고침이 실제로 페이지를 다시 불렀을 수 있습니다. `html, body`에 `overscroll-behavior: none`을 넣었습니다(`common.css`).
- 대안으로 `visualViewport`로 확대 여부를 보고 그때만 맞춤을 건너뛰는 방법도 있었지만, 레이아웃 뷰포트를 쓰면 창 크기 변경은 그대로 따라가고 확대만 무시하므로 더 단순한 쪽을 골랐습니다.
- 확인: 내장 브라우저 모바일 크기(375×812)와 데스크톱 크기에서 배율이 맞고 `overscroll-behavior`가 `none`인 것을 봤습니다. 손가락 확대는 내장 브라우저로 재현할 수 없어 휴대폰에서는 확인하지 못했습니다.

### 동작 예시 그림 쪽 (2026-12-15)

사용자 지시("덱에 넣어보자")로 [demo-screenshots.md](demo-screenshots.md)의 그림 다섯 장을 사례마다 한 쪽씩 넣었습니다. 본문 45쪽 + 부록 4쪽 = 49쪽입니다. 새 쪽 뒤의 번호는 위 쪽별 표와 달라집니다.

| 쪽 | 제목 | 놓은 자리 | 그림 |
|---|---|---|---|
| 10 | LLM Wiki 화면 | "LLM Wiki 구조" 뒤 | 사용자 Obsidian 화면. 상태 표시줄과 "1,590개 파일" 줄을 잘라냄(9쪽에서 페이지 수를 뺀 것과 맞춤) |
| 14 | Archify 결과 | "Archify 파이프라인" 뒤 | `jus` 세션이 만든 .jus(adk-cc) 구조도의 도식 부분 |
| 18 | HyperFrames 결과 | "HTML 영상 제작" 뒤 | 처음엔 직접 만든 6초 소개 영상의 한 장면. 사용자 지시로 강아지 두 마리 애니메이션 영상(8초)으로 교체, 이어서 같은 프로젝트를 연 HyperFrames Studio 화면을 나란히 추가(영상 · 화면 위, 요청 · 결과 · Studio 칸 아래) |
| 27 | Blender MCP 화면 | "Blender 조종" 뒤 | MCP for Blender README의 Codex 앱 화면(대화창 옆 실시간 뷰포트). 처음엔 game004 캐릭터 렌더였으나 사용자 지시로 교체 |
| 32 | n8n 워크플로 화면 | "호출 시점의 Skill 연결" 뒤 | n8n README 화면. 브라우저 테두리를 잘라내고 출처 표기 |

- 쪽 구성: 왼쪽에 그림, 오른쪽에 "요청 · 결과" 칸.
- Blender 쪽은 처음에 game004 캐릭터 렌더를 넣고 "MCP 대신 명령줄 실행으로 제작"이라고 밝혔습니다. 사용자가 "블렌더 MCP 공식 이미지로 쓰자"고 해 공식 README의 `assets/codex-screenshot.png`로 바꿨습니다. 같은 저장소의 애드온 패널 그림(`addon-instructions.png`)보다 26쪽 "채팅 안 뷰포트" 설명과 맞아서 이 그림을 골랐고, 사용자가 동의했습니다.
- 그림은 `tools/skill_mcp_slides/img/`에 JPEG로 줄여 두고(장당 90~220KB), `build.py`의 `shot()`이 base64로 HTML에 넣습니다. 덱이 한 파일이어야 아티팩트와 PDF에 그대로 쓸 수 있어서입니다. 대안인 별도 파일 참조는 로컬 미리보기 · 아티팩트 · PDF 경로를 모두 맞춰야 해서 택하지 않았습니다. HTML은 약 1.2MB가 됐습니다.
- `theme.css`에 `.shot`(테두리, 둥근 모서리, 그림자, 가운데 정렬) 추가.
- 18쪽 영상: `build.py`의 `clip()`이 MP4(1280×720, 약 400KB)와 정지 그림을 base64로 넣습니다. 소리 없이 반복 재생하고, 인쇄 주소(`?print=`)에서는 재생하지 않아 PDF에 정지 그림(6.2초 장면)이 찍힙니다. `autoplay` 속성을 쓰면 PDF에 영상 첫 장면(빈 들판)이 찍혀서 스크립트로 재생을 시작하게 했습니다. HTML은 약 1.5MB가 됐습니다.
- 확인: 49쪽 전체 넘침 검사 통과, 새 쪽 다섯을 1920×1080 화면으로 봄, PDF 49쪽, 아티팩트 새 버전 게시.

### Cloudflare Code Mode 도구 수 확인 (2026-12-15)

사용자가 24쪽 "약 1,100토큰"이 지금 도구 몇 개의 값인지, 지금 도구의 토큰 수를 세어 볼 수 있는지 물었습니다.

- README 비교 표의 "Code mode 3개 · 약 1,100토큰"은 2026-02-20 커밋 값입니다. `docs`(2026-06), `whoami`(2026-10)는 그 뒤에 추가됐습니다([sources/ai-wiki-cloudflare-mcp-token-table.md](sources/ai-wiki-cloudflare-mcp-token-table.md)).
- `src/server.ts`(gh api로 읽음)를 보면 Code Mode에서 지금 등록되는 도구는 README 도구 표의 4개(`docs`, `search`, `execute`, `whoami`)보다 많습니다. `submit_feedback`과 MCP Apps 3개(Worker 다이어그램, 사용량 알림, D1 Studio)의 도구도 함께 등록되고, 클라이언트가 MCP Apps를 선언하면 생성 도구가 더 붙습니다.
- 서버(`mcp.cloudflare.com/mcp`)는 로그인 없이 `initialize`에 401을 돌려줘 실제 `tools/list`를 받을 수 없었습니다.
- 정확히 세려면 Cloudflare 계정으로 로그인한 클라이언트에서 `tools/list`를 받거나, 저장소를 받아 의존성을 설치하고 `createServer()`를 직접 실행해야 합니다. 토큰을 셀 기준(README가 쓴 토크나이저)도 원문에 없습니다. 둘 다 하지 않았습니다.
- 대신 사용자 제안("tool description으로 들어간 텍스트를 뽑아서 토큰 세보면 되잖아")대로 소스에서 README 도구 표의 4개 정의를 다시 맞췄습니다(main `742354f`, 2026-12-15). `docs` · `whoami`는 소스에 MCP 형식 정의(`DOCS_TOOL`, `WHOAMI_TOOL`)가 그대로 있고, `search` · `execute`는 설명 템플릿에 상수(`CLOUDFLARE_TYPES`, `SPEC_TYPES`, 제품 목록 173개 중 앞 30개, 계정 안내, 결과 상한 안내)를 채우고 입력 형식을 zod 정의대로 JSON으로 옮겼습니다. 결과: [sources/cloudflare-mcp-tools4.json](sources/cloudflare-mcp-tools4.json).
- 크기(JSON 한 줄 기준): docs 1,585자, search 2,872자, execute 5,196자, whoami 1,129자, 합계 10,790자. 토크나이저가 없어 근사만 냄: 글자 수 ÷ 4로 약 2,700, 단어 · 기호 조각 수로 약 3,200. README 표의 약 1,100(2026-02, 도구 3개)보다 2~3배 큼. 설명이 그 뒤 길어진 영향으로 보임(추론). execute 설명이 가장 큼(요청 형식 타입 선언, 업로드 안내, 예제 코드).

## 변경 이력

- 2026-12-15: 사용자 지시로 부록 A2 "악의적 지시문" 칸의 "스킬"을 덱 표기 "Skill"로 맞춤
- 2026-12-15: 사용자 지시로 부록 A2 "악의적 지시문" 칸을 사용자 문구 두 줄로 줄임("외부 명령 실행을 유도하는 악성 지시사항이 포함된 스킬이 ClawHub에 다수 배포됨", "스킬 설치 및 실행 전에 반드시 검증 필요"). 수치와 Cisco 사례를 빼면서 출처 줄도 "ClawHub 사례: Koi Security ClawHavoc 조사(2026-02), 2026-12-15 ai-wiki 확인"으로 줄임
- 2026-12-15: 사용자 선택(새 칸)으로 부록 A2에 "악의적 지시문" 칸 추가. ai-wiki 확인으로 초안을 고침: "스크립트 없이"는 원문에 없어 "외부 명령 실행을 유도"로, 'Twitter' Skill · openclaw-core는 Koi 원문이 아니라 1Password 글 출처이고 Koi 341개 포함 여부가 확인되지 않아 빼고, 대신 본문 지시로 데이터를 몰래 보낸 Cisco 사례("What Would Elon Do?")를 넣음. 수치: ClawHub 2,857개 중 341개 악성(Koi, 2026-02-01), 2026-02-16 갱신 824개. 범주별 수는 합이 맞지 않아(345) 쓰지 않음. 하단 문구에 "Skill 지시문"을 더하고 출처 줄 추가 (→ docs/sources/ai-wiki-clawhavoc-factcheck.md)
- 2026-12-15: 사용자 지시로 부록 A2 "로컬 서버" 칸에서 "MoNooNoM: URL 토큰" 줄 삭제. "Skill의 바깥 연결"에 악의적 지시문(ClawHub 악성 Skill 등) 추가는 사용자 결정 대기
- 2026-12-15: 사용자 선택(갈래 추가)으로 43쪽 순환 도식의 "Skill 작성"과 "평가" 사이에 점선 칸 "MCP 작성(기능이 더 필요하면)"을 넣음. 대안: "Skill · MCP 작성" 한 칸으로 묶기(추천했으나 선택 안 됨), 그대로 두기. 하단 문구는 그대로
- 2026-12-15: 사용자 지시로 39쪽 skill-creator의 폴더 구조 칸과 주요 기능 칸을 같은 크기(폭 · 높이)로 맞춤
- 2026-12-15: 사용자 지시로 33~44쪽 정리(47쪽 → 46쪽). 33쪽 03 지식 칸을 "사전 정의된 장면 및 효과 에셋"으로. 34쪽 예시에서 덱에서 뺀 보조 사례(UI/UX Pro Max, K-Dense)를 지우고 본 사례로 교체(지식 검색: LLM Wiki · HyperFrames `catalog` · Blender 에셋 검색, 조건부 읽기: Archify · n8n 라우터 Skill). 35쪽 제목 "단계적 확장", 흐름을 "Skill 문서화(자주 하는 작업) → 스크립트 추가(규칙 · 반복 기능) → CLI · API 스크립트로 확장 또는 로컬 서버 · MCP 연결 → 외부 MCP 연결"로, 원문의 권고 · 발표자 구현 칸 삭제. 38쪽 MoNooNoM 구성을 시연 그림(저장소 docs/guide/images/monoonom-agent.png) + 문서 · 에이전트 CLI · 내장 서버 스크립트 · OOXML 스크립트 네 칸으로 다시 짜고 하단 문구를 앞부분 "Skill 폴더 하나에 웹앱 전체를 포함"만 남김(근거: JISUlicious/monoonom main 8b44963의 SKILL.md, xl.py, scripts/server/*.py 머리 주석). 39쪽 MoNooNoM 평가 삭제. 40쪽(이제 39쪽) skill-creator: 오른쪽 수치(18개 파일 · 약 5,650줄)와 트리 안 개수를 지우고 "주요 기능" 칸(초안 작성, Skill 있음 · 없음 평가, 평가 뷰어, 반복 · 블라인드 비교, 설명 최적화, 패키징)을 넣음. 최신판 확인: 공개판 anthropics/skills의 skill-creator 마지막 내용 변경은 2026-03-06(b0cbd3d), SKILL.md 485줄. Claude 앱 내장판(SKILL.md 517줄)은 더 새로워 테스트 케이스를 `evals/<케이스>/` 폴더(prompt.md · case.yaml · graders/)로 저장하고 grader.md · viewer.html도 다름. 덱의 기능 목록은 두 판에 공통. 44쪽(이제 43쪽) 표를 순환 도식 "반복되는 에이전트 프롬프트 발생 → Skill 작성 → 평가 → Skill 배포 → 다시 처음으로"로 바꾸고 하단 문구 교체
- 2026-12-15: 사용자 지시로 33쪽 표 06 지식 칸 "렌더 확인 · 에셋 검색" → "렌더 규칙 · 에셋 검색", 03 지식 칸 "블록 레지스트리"에 작은 설명 "장면 · 효과 약 450개, 검색 후 소스로 설치" 추가. 근거: heygen-com/hyperframes main b07954d의 `registry/`(blocks 213개 = 자체 타임라인을 가진 장면, components 239개 = 장면에 붙이는 효과 조각, 항목마다 HTML + registry-item.json(이름 · 설명 · 태그 · 길이 · 변수)), `skills/hyperframes-registry/SKILL.md`(`hyperframes catalog --query`로 로컬 검색, `hyperframes add`로 `compositions/`에 고칠 수 있는 소스로 설치). 정정: 요청 39 답과 skill-mcp-creative-cases.md의 "레지스트리 블록마다 SKILL.md"는 사실과 다름. 레지스트리 안 SKILL.md는 7개뿐이고 항목 설명은 registry-item.json(일부 TEMPLATE.md)
- 2026-12-15: 사용자 선택(31쪽에만 남기고 선택 기능임을 분명히)으로 hook 정리. 30쪽 흐름 · 33쪽 표에서 hook 삭제("Skill 15개"만). 31쪽 제목 "호출 시점의 Skill 연결" → "라우터 Skill과 선택적 hook"(제목이 hook을 전제하고 있어 함께 바꿈), hook 칸을 "hook(선택)" · 머리표 "Claude Code · Codex 플러그인 설치 시에만"으로, "MCP 도구 7종 호출 직전" → "MCP 도구 호출 전후", "호출 차단 없음" 추가, 하단 문구 "Skill이 MCP 도구의 사용 절차를 안내. hook은 플러그인 설치 시 더해지는 선택 기능", 출처 줄 추가. 대안: 모두 빼기(사례 핵심은 남지만 원 저장소가 hook을 주요 구성으로 소개해 사실 누락), 그대로 두기(덱 범위와 어긋남)
- 2026-12-15: 사용자 질문으로 n8n-skills hook의 배포 형태 확인(main f370a6c). `.claude-plugin/plugin.json` · `marketplace.json`과 `hooks/hooks.json`을 둔 Claude Code 플러그인이고, 루트에 agent-plugins.org 스키마의 `plugin.json`도 있음. README 222행: hook은 Claude Code / Codex 플러그인 설치에서만 동작, Claude.ai에 Skill만 올리면 설명 기반 활성화만 되고 hook 안내는 없음, 모든 hook은 실패해도 통과(fail open)하고 도구 호출을 막지 않음. 즉 "강제"는 차단이 아니라 맥락 주입 · 안내
- 2026-12-15: 사용자 지시로 33쪽 하단 문구를 "절차와 판단 근거는 문서, 실행은 스크립트와 MCP 도구"로 교체
- 2026-12-15: 사용자 지시로 24쪽 세 수치 설명을 단위 중심으로 바꿈(토큰(OpenAPI 명세 원문) · 토큰(전체 도구 스키마) · 토큰(Code Mode 도구 4개)), 31쪽 보조 사례(claude-seo · Knowledge Work Plugins) 삭제. 사용자 질문으로 n8n-skills hook을 원본(czlonkowski/n8n-skills main f370a6c, hooks/hooks.json)에서 다시 확인: SessionStart 1개(라우터 Skill 주입, startup · resume · clear · compact), PreToolUse 7개 항목이 도구 이름 9개(get_node, n8n_create_workflow, n8n_update_partial/full_workflow, validate_workflow, n8n_validate_workflow, n8n_test_workflow, n8n_instances, n8n_manage_credentials)에 걸림, PostToolUse 1개(validate_workflow 뒤 관련 Skill 안내). README도 "hooks enforcement layer"로 소개. 덱의 "MCP 도구 7종"은 정확히는 7개 항목 · 9개 도구. hook을 덱에 남길지는 사용자 결정 대기
- 2026-12-15: 사용자 선택으로 22쪽 "Skill 자동 생성"을 실제 워크플로에 맞춤. 흐름에 "변경 시 PR(병합 후 main 반영)" 칸을 넣고, 하단 문구를 "매시간 Skill을 다시 생성하고, 바뀐 내용은 PR로 올려 CLI와 Skill 버전을 일치"로, 출처 줄에 건너뜀 · PR 조건을 적음. 34쪽 카드도 "Skill 95개를 매시간 재생성 · PR"로. 근거: generate-skills.yml은 바로 커밋하지 않고 chore/sync-skills PR을 엶(docs/sources/ai-wiki-gws-generate-skills.md)
- 2026-12-15: 사용자 지시로 24쪽 하단 문구에 둘째 줄 "여러 호출건을 묶어 하나의 코드로 작성하고 실행" 추가(첫 줄은 그대로)
- 2026-12-15: 사용자 선택(근사값으로 충분)으로 24쪽 셋째 수치를 "약 1,100 / Code Mode 도구 3개(docs 포함)"에서 "약 3,000 / Code Mode 도구 4개"로, 둘째 설명에 "2,594개"를 넣고, 출처 줄에 값별 근거(README 표 · 2026-12-15 소스 근사)를 나눠 적음. 23쪽 장 표지 부제도 "도구 4개"로. "docs 포함"은 근거가 없었고 1,100은 도구가 3개이던 2026-02 값이라 바꿈(위 "Cloudflare Code Mode 도구 수 확인")
- 2026-12-15: "Cloudflare Code Mode 도구 수 확인" 절 추가(지금 도구는 4개보다 많고, 로그인 없이는 토큰 수를 셀 수 없음)
- 2026-12-15: 사용자 선택(ai-wiki 제안 문구)으로 30쪽 "데이터" 상자를 "노드 4,104개 · 템플릿 2,352개 DB를 미리 만들어 서버에 포함. 플러그인의 mcp.json은 개발자 호스팅 서버(api.n8n-mcp.com)를 등록하고, 로컬 실행(npx/Docker)도 가능"으로 교체. 이전 문구는 DB가 어느 서버에 있는지 모호했고 노드 수(3,870)가 2026-12-11 갱신 전 값이었음. 34쪽 "도구 검색" 칸의 노드 수도 4,104로 맞춤. 근거: [sources/ai-wiki-n8n-mcp-db-location.md](sources/ai-wiki-n8n-mcp-db-location.md)
- 2026-12-15: 사용자 지시로 18쪽 "요청" 칸을 "작업: HTML과 SVG로 애니메이션을 구성"으로, 하단 문구를 "결과물을 확인하고 추가 작업하는 UI를 함께 제공"으로. 22 · 24쪽 "보조 사례" 상자 삭제(22쪽 "제외" 상자는 유지), 두 쪽은 세로 가운데로. 06장을 Blender만으로: 장 표지 제목 "Blender" · 부제 "3D 모델링 앱을 대화형으로 조작" · 저장소 줄 Blender만, 28쪽 Figma 흐름과 "Unity도 같은 구조" 삭제, 도입 개요 표와 요약 표의 Figma · Unity도 함께 삭제. 20쪽 Google Workspace CLI는 유지
- 2026-12-15: 사용자 지시로 맺음 · 부록 정리. 45쪽 제목을 표지와 같은 "AI 에이전트 활용"으로, 큰 문구를 "Skill과 MCP로 에이전트의 기능을 확장"으로, 부제를 사용자 문구로. 부록 A1 "배포 · 이식"은 npx skills와 Claude Code Marketplace(plugin) 두 줄만 남기고 하단 문구를 "Skill과 plugin의 배포 · 설치 경로"로(나머지 줄이 빠져 기존 문구 "원본 하나를 하니스마다…"가 맞지 않음). hook 활용 · 출처 쪽 삭제, 보안 주의 쪽(A3 → A2)의 "제외한 사례" 상자 삭제, 부록 두 쪽은 세로 가운데로. 47쪽이 됨
- 2026-12-15: 사용자 지시("hyperframes 내장된 UI의 스크린샷도 같이 넣자")로 18쪽에 HyperFrames Studio 화면을 영상 옆에 추가. 쪽을 늘리지 않으려고 영상 · 화면을 높이 400px로 줄이고 칸 셋을 아래에 둠
- 2026-12-15: 사용자 지시로 여러 쪽 수정. 11쪽 humanizer 첫째 항목을 "AI 티가 많이 나는 문서를 수정하는 방법을 기술"로, 14쪽 하단 문구를 "HTML로 구성된 코드베이스의 구조도"로, 18쪽 그림을 강아지 애니메이션 영상으로, 19쪽은 하단 문구의 MoNooNoM 안내 · 점선 상자("02와 다른 점") · MoNooNoM 줄 강조를 빼고 열 제목을 "에이전트가 하는 일"로, 표를 세로 가운데로. 20쪽 장 표지 저장소 줄은 주소만 남김("Community CLI" 설명 삭제)
- 2026-12-15: 사용자 지시로 13쪽 "라우터 SKILL.md" 칸을 "개별 단위 작업에 필요한 파일들과 그 파일의 사용 조건을 명시"로 교체(이전 문구: "160줄. 참고 문서 11개(2,517줄)마다 읽을 조건을 명시")
- 2026-12-15: 사용자 지시로 11쪽 humanizer 둘째 항목 "설치와 함께 지식도 배포"를 "Skill 안에 AI 티가 나는 패턴을 정보로 포함"으로 교체('배포'가 서비스 배포로 읽히는 문제)
- 2026-12-15: 사용자 지시로 27쪽 그림을 MCP for Blender 공식 화면으로 바꾸고 제목을 "Blender MCP 화면"으로
- 2026-12-15: 사용자 지시로 사례 그림 쪽 다섯(10 · 14 · 18 · 27 · 32쪽)을 넣어 49쪽이 됨(위 "동작 예시 그림 쪽")
- 2026-12-14: 사용자 지시로 9 · 10 · 13쪽 수정(페이지 수 삭제, 문구 교체, 13쪽 왼쪽을 Anthropic Office Skills로, 보조 사례 칸 삭제, 13쪽 제목 "결과 검사 스크립트")
- 2026-12-14: 사용자 지시로 7쪽 하단 문구를 "Skill과 MCP의 기능 범위에 따라 다양한 구현 방식. 필요에 따라 함께 동작하도록 구성"으로 바꿈
- 2026-12-14: 사용자 선택으로 7쪽 04 행 작업 흐름을 "셸에서 CLI 명령 실행"으로 고침(Playwright CLI · Chrome DevTools는 원격 API가 아님)
- 2026-12-14: 사용자 지시로 KiCad · Ableton · Ghidra를 덱에서 뺌. KiCad 쪽을 지워 44쪽이 됨(아래 "KiCad · Ableton · Ghidra 제외")
- 2026-12-14: 사용자 지시로 7쪽 표의 대표 사례 · 보조 사례 열을 "사례" 한 열로 합침(대표를 맨 앞에 굵게)
- 2026-12-14: 사용자 지시로 3쪽 하단 문구를 바꾸고, 5쪽 MCP 예시를 날씨 서버(`get_forecast` · `get_alerts` → 날씨 API)로, 클라이언트 카드 문구를 사용자 문구로 바꿈
- 2026-12-11: 사용자 보고로 모바일에서 확대하면 다시 불러오는 것처럼 보이던 문제를 고침(배율을 레이아웃 뷰포트로 계산, 당겨서 새로고침 막기)
- 2026-12-11: 사용자 결정으로 07 대표를 claude-seo에서 n8n-mcp + n8n-skills로 바꿈(26~28쪽 새로 짬, 7 · 29쪽 표, A4 출처). claude-seo는 보조 사례로
- 2026-12-11: 사용자 요청으로 10쪽부터 부록까지 문장을 앞쪽 수정 문체(명사 종결 하단 문구, 일반 용어)로 다듬고 장 표지 수치를 모두 지움

- 2026-12-11: 사용자 지시로 제목을 "AI 에이전트 활용"으로 바꾸고 2~9쪽 문구 · 도식을 고침(5쪽 클라이언트 · 서버 · 함수 구조, 9쪽 파일 트리). 07 대표 후보 조사 결과를 적음

- 2026-12-10: HTML 덱을 아티팩트로 올리고 링크를 적음
- 2026-12-10: 요청 45 확인으로 9 · 19 · 21 · 31쪽 문구를 고침(LLM Wiki 출처와 표현, CLI + Skill, Marketing Skills 69개, Composio 앱 1,000개 이상)
- 2026-12-10: 사용자 요청("보조 사례들을 표에 같이 보여줘")으로 7쪽 일곱 갈래 표에 보조 사례 열을 더함. 06의 보조 사례는 본문 꼬리 문장에만 있던 Unity · Ableton · Ghidra
- 2026-12-10: 장을 구현 방식 일곱 갈래로 다시 나눔(본문 41쪽 + 부록 4쪽 = 45쪽). LLM Wiki · Archify · Cloudflare 쪽 추가, claude-seo를 결합 장으로, 검토 화면을 03으로, 리허설 60초

- 2026-12-09: 사용자 요청으로 앞 덱과 같은 디자인 · 기능의 HTML과 PDF 초안(39쪽)을 만듦. 만드는 방식, 제목을 설명형으로 바꾼 것, 리허설 75초를 적음
- 2026-12-09: 9-4에 "사람이 보는 화면도 skill 안에"(30쪽)를 넣어 본문 34쪽이 됨. 21쪽에 HyperFrames Studio 한 줄
- 2026-12-08: 문서 작성. 쪽별 구성안(본문 33쪽 + 부록 5쪽)과 구성에서 정한 것
