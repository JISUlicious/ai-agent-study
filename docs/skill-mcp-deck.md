# "엑셀부터 Blender까지" 발표 덱

부제: 구현 방식별 Agent Skills · MCP 활용(2026-12-10에 "분야별"에서 바꿈). 기획과 인터뷰 답은 [skill-mcp-talk-plan.md](skill-mcp-talk-plan.md), 사례 근거는 [skill-mcp-creative-cases.md](skill-mcp-creative-cases.md)에 있습니다.

## 상태

- 2026-12-09: 초안 완성. [skill-mcp-slides.html](../skill-mcp-slides.html), [skill-mcp-slides.pdf](../skill-mcp-slides.pdf) (본문 34쪽 + 부록 5쪽 = 39쪽).
- 2026-12-10: 장을 구현 방식 일곱 갈래로 다시 나눔. 본문 41쪽 + 부록 4쪽 = 45쪽.
- 2026-12-10: 사용자 요청으로 같은 HTML을 아티팩트 "엑셀부터 Blender까지"로 올림(비공개): https://claude.ai/artifact/6oMmPsTEawfEvMpVNbLrWA . 아티팩트 규칙에 따라 `<meta name="claude:search">`를 더했습니다. 덱을 고치면 `build.py` 실행 후 같은 아티팩트에 다시 올립니다.
- 2026-12-10: 재구성 때 새로 넣은 사실을 ai-wiki 요청 45로 확인하고 고침(→ talk-plan "사실 확인 (요청 45)"). 분야별 판에 있던 수치 전체를 다시 확인한 것은 아닙니다. 사례 화면 이미지 대신 도식을 썼습니다.

## 만드는 방식

사용자 요청("이전과 같은 스타일, 같은 기능의 html")에 따라 앞 발표([llm-to-ai-agent-deck.md](llm-to-ai-agent-deck.md))의 디자인과 조작 기능을 그대로 씁니다.

- **원본은 스크립트**: `tools/skill_mcp_slides/build.py`가 쪽 내용을 담고, 실행하면 저장소 루트에 `skill-mcp-slides.html`을 씁니다.
  - `common.css` · `controls.html`: 앞 덱 HTML에서 그대로 옮긴 틀과 조작 코드(넘기기, `#번호` 이동, 목록 G, 펜 P · 지우기 C, 리허설 R, 인쇄용 CSS).
  - `theme.css`: 시안 D(#EDEDEA 바탕, #F0591E 포인트, 알약 노드, Space Grotesk + Noto Sans KR)와 이 덱의 칸 · 표 · 흐름 · 장 표지 부품.
- **앞 덱과 다른 점**
  - claude.ai Slides 아티팩트를 거치지 않았습니다. 앞 덱은 다이어그램 한 장을 장마다 키워 가는 구조라 아티팩트 편집기가 맞았지만, 이번은 표 · 카드 · 흐름이 많은 40쪽 넘는 덱이라 스크립트 한 곳에서 고치는 편이 빠릅니다. 아티팩트가 필요하면 이 HTML을 올리면 됩니다.
  - 리허설 시간을 쪽마다 30초에서 60초로 바꿨습니다(발표 45분, 표지 뒤 40쪽 가운데 장 표지 9쪽은 빨리 넘김). 처음 39쪽 판에서는 75초였습니다. 게이지 한도도 ±120초에서 ±300초로.
  - 갈래마다 장 표지(큰 갈래 번호, 갈래 이름, 대표 사례, 수치 세 개, 저장소 주소)를 둡니다.
- **PDF**: 로컬 서버로 띄운 HTML을 헤드리스 Chrome `--print-to-pdf`로 내보냅니다. 장 표지가 인쇄 때도 flex로 놓이게 인쇄용 규칙을 하나 더했습니다.
- **검증**(45쪽 판, 2026-12-10): 내장 브라우저에서 새 쪽을 눈으로 보고, 스크립트로 본문이 꼬리 문장(850px) 아래로 내려가거나 오른쪽 여백을 넘는 요소가 없는지 확인했습니다. PDF는 쪽 수(45)와 축소 이미지로 확인했습니다.

## 쪽별 구성안 (2026-12-10, 구현 방식별)

장과 시간은 [skill-mcp-talk-plan.md](skill-mcp-talk-plan.md)의 장별 구성안을 따릅니다. 사례 화면 이미지는 아직 확보하지 않아 도식으로 대신합니다. 분야별로 나눴던 39쪽 판은 git 이력과 이 문서의 변경 이력에 남깁니다.

| 쪽 | 장 | 제목 | 화면 |
| --- | --- | --- | --- |
| 1 | 표지 | 엑셀부터 Blender까지 | 제목, 부제 "구현 방식별 Agent Skills · MCP 활용", 발표자 · 날짜 |
| 2 | 도입 | 같은 모델로 무엇까지 할 수 있을까? | 일곱 갈래 결과를 4 + 3칸으로(위키, 다이어그램, 영상, Workspace, 클라우드, PCB · 3D, SEO). 말할 문장: "달라진 것은 붙인 skill과 MCP다" |
| 3 | 도입 | 모델과 확장 | 모델 하나에 skill · MCP · CLI가 붙는 그림. 말할 문장: "오늘은 확장을 붙이는 방식 일곱 가지를 본다" |
| 4 | Skill · MCP | Agent Skills | 폴더 구성, 세 단계 로딩(설명 → 본문 → 자원) |
| 5 | Skill · MCP | MCP | 에이전트 ↔ MCP 서버 ↔ 앱 · SaaS · DB |
| 6 | Skill · MCP | Skill과 MCP의 역할 | 머리와 손. 말할 문장: "사례는 둘을 섞는 비율이 다 다르다" |
| 7 | Skill · MCP | 일곱 갈래 | 갈래 · 대표 사례 · 보조 사례 · 분야 · 일이 일어나는 곳 표. 말할 문장: "위로 갈수록 skill 안, 아래로 갈수록 바깥" |
| 8 | 01 문서 중심 Skill | LLM Wiki | 장 표지: skill 파일 5개 · 스크립트 0, 위키 1,590쪽, 커밋 158개 |
| 9 | 01 | LLM Wiki 구조 | sources → 에이전트 → wiki, ingest · query · lint, CLAUDE.md · index.md · log.md. 말할 문장: "한 번 정리한 지식을 계속 고쳐 쓴다" |
| 10 | 01 | 지식을 싣는 Skill, 쌓는 Skill | humanizer(★79k, SKILL.md 한 파일) vs LLM Wiki. 곁들임 K-Dense 참조 문서 82개 |
| 11 | 02 스크립트 탑재 Skill | Archify | 장 표지: ★107k, 다이어그램 10종, 조건부 참고 문서 11개 |
| 12 | 02 | Archify 파이프라인 | candidate.json → finalize(스키마 → 생성 → 정적 → 브라우저) → HTML + receipt. 라우터 SKILL.md, 수리 절차, 보고 규칙 |
| 13 | 02 | 입력 쪽 스크립트, 출력 쪽 스크립트 | UI/UX Pro Max(검색) vs Archify(검사). 곁들임 anthropics xlsx · docx |
| 14 | 03 앱 탑재 Skill | HyperFrames | 장 표지: ★97k, HTML, Studio |
| 15 | 03 | HTML 영상 제작 | 장면 → 검사 → Studio 검토 → MP4. 주소를 주고 기다림, 클릭한 요소를 읽음 |
| 16 | 03 | 검토 화면 | Studio · skill-creator 평가 뷰어 · MoNooNoM 표. 02와 다른 점(사람이 함께 고치는 동안 기다림) |
| 17 | 04 CLI 연동 Skill | Google Workspace CLI | 장 표지: ★33k, HN 953, skill 95개 |
| 18 | 04 | 명령 생성 | Discovery 문서 → 실행 시점에 명령 |
| 19 | 04 | Skill 자동 생성 | 매시간 skill 95개, 위험 메서드 제외. CLI + Skill을 함께 내는 곳(Playwright · Chrome DevTools, Marketing Skills CLI 69개) |
| 20 | 05 API 연동 MCP | Cloudflare MCP | 장 표지: 엔드포인트 2,594개, 도구 3개, 약 1,100토큰 |
| 21 | 05 | Code Mode | search → execute → 결과만. 약 200만 · 1,170,523 · 약 1,100 토큰 비교. 곁들임 Docker MCP Gateway, Composio |
| 22 | 06 앱 조종 MCP | KiCad · Blender · Figma | 장 표지: ★3.8k, ★38k, ★7.1k |
| 23 | 06 | KiCad MCP 기능 | 회로도 → 제조 출력, IPC API, 도구 263개를 21개 분류와 search_tools로 |
| 24 | 06 | Blender 조종 | 코드 실행, look, 에셋 · 3D 생성, 채팅 안 뷰포트 |
| 25 | 06 | 플러그인 + MCP 중계 구조 | Blender 소켓 · Figma WebSocket. 주의: Blender 소켓 인증 없음 |
| 26 | 07 Skill · MCP 결합 | claude-seo | 장 표지: ★35k, 확장 11종, 서브에이전트 20개 |
| 27 | 07 | 확장 11종 | MCP 등록 5종 · 스크립트 6종, 확장마다 skill 하나 |
| 28 | 07 | 감사 분담 | 서브에이전트 20개. 곁들임 n8n-mcp + n8n-skills, Knowledge Work Plugins |
| 29 | 공통 패턴 | 판단 · 실행 · 지식의 자리 | 일곱 대표 사례 표 |
| 30 | 공통 패턴 | 규모 대응 방식 | 찾게 한다 · 검색하게 한다 · 조건을 붙인다 · 생성한다 |
| 31 | 공통 패턴 | 갈래를 옮겨 가는 Skill | LLM Wiki: index.md → 검색 스크립트 → qmd CLI · MCP → 위키 MCP 서비스. 말할 문장: "글로 시작해 막히는 곳에 도구를 더한다" |
| 32 | 제작 사례 | 직접 만든 Skill | 장 표지(번호 자리에 +) |
| 33 | 제작 사례 | xlsx와 MoNooNoM | 02 xlsx vs 03 MoNooNoM, 발동 경쟁 |
| 34 | 제작 사례 | MoNooNoM 구성 | 파일 64개 · 1.75만 줄, 원본 하나 → 세 배포 경로 |
| 35 | 제작 사례 | MoNooNoM 평가 | 11-05 표, 원본 덮어쓰기, allowed-tools로 조용히 꺼짐 |
| 36 | 제작 사례 | skill-creator 구성 | SKILL.md 485줄, 에이전트 3, 스크립트 8, 평가 뷰어 |
| 37 | 제작 사례 | 평가 루프 | 품질 루프와 발동 루프 |
| 38 | 제작 사례 | 측정 오류 | 병렬 6% → 고친 뒤 35/36 |
| 39 | 제작 사례 | 작성 요령 | 네 가지. 반복 코드 번들이 01 → 02로 옮기는 순간 |
| 40 | 맺음 | 내 업무 Skill 양식 | 도구 칸: 처음엔 글만, 반복되면 스크립트, 사내 드라이브는 MCP |
| 41 | 맺음 | 같은 모델, 다른 일 | 메시지 반복, 질의응답 |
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

## 변경 이력

- 2026-12-10: HTML 덱을 아티팩트로 올리고 링크를 적음
- 2026-12-10: 요청 45 확인으로 9 · 19 · 21 · 31쪽 문구를 고침(LLM Wiki 출처와 표현, CLI + Skill, Marketing Skills 69개, Composio 앱 1,000개 이상)
- 2026-12-10: 사용자 요청("보조 사례들을 표에 같이 보여줘")으로 7쪽 일곱 갈래 표에 보조 사례 열을 더함. 06의 보조 사례는 본문 꼬리 문장에만 있던 Unity · Ableton · Ghidra
- 2026-12-10: 장을 구현 방식 일곱 갈래로 다시 나눔(본문 41쪽 + 부록 4쪽 = 45쪽). LLM Wiki · Archify · Cloudflare 쪽 추가, claude-seo를 결합 장으로, 검토 화면을 03으로, 리허설 60초

- 2026-12-09: 사용자 요청으로 앞 덱과 같은 디자인 · 기능의 HTML과 PDF 초안(39쪽)을 만듦. 만드는 방식, 제목을 설명형으로 바꾼 것, 리허설 75초를 적음
- 2026-12-09: 9-4에 "사람이 보는 화면도 skill 안에"(30쪽)를 넣어 본문 34쪽이 됨. 21쪽에 HyperFrames Studio 한 줄
- 2026-12-08: 문서 작성. 쪽별 구성안(본문 33쪽 + 부록 5쪽)과 구성에서 정한 것
