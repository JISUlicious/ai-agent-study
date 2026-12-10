# Agent Skills · MCP 독창 활용 사례

skill과 MCP를 독특하게 쓴 공개 사례를 발표 자료용으로 모은 문서입니다.

## 요청과 조사 방법

**사용자 요청(2026-12-08)**
1. "다양한 agent skills, MCP 구현 사례를 소개하는 자료를 만들거야. 다양한 분야에서 인기를 끌고있는 것들을 조사해보고 정리해봐."
2. 이어서 범위를 좁힘: "특히 활용 방법이 독창적인것 위주로 보자. 예를 들어 skill의 기능을 극한으로 활용해서 복잡한 기능을 배포/이식/확장성 있게 구현한 사례 등"
3. 사용자 안내: "skill이나 MCP는 analysis-doc 세션에도 정보가 많아"

**보드**: https://claude.ai/artifact/8BieyzZkJFPYaaBDxTDyvn (화이트보드 "Skill · MCP 독창 사례", 비공개)

**문서**: https://claude.ai/artifact/4KLfV6QZucwfHiiKnWN7VX (Docs 아티팩트 "Agent Skills · MCP 독창 활용 사례 조사", 비공개). 보드와 같은 내용을 요약, 유형별 표 다섯 개, 패턴, 분야별 대표, 수치 · 위험 · 출처 순으로 읽히게 풀었습니다. 보드는 한눈에 보는 용도, 문서는 사례마다 "무엇이 독창적인가 / 어떻게 구현했나"를 나란히 읽는 용도입니다. 칸이 좁은 보드 카드에 다 못 넣은 구현 세부(파일 이름, 구조)는 문서에만 있습니다.

**조사 경로**: 두 세션에 같은 유형 기준으로 물었습니다.
- ai-wiki: 인기 근거 쪽을 맡음. 요청 39(skill · MCP 사례)로, 같은 날 다른 세션의 평가 · 관측성 질문도 "요청 39"라서 이렇게 구분합니다.
- analysis-docs: 저장소 파일을 직접 읽은 구현 구조 쪽을 맡음.

**원문 사본**
- ai-wiki 답: [sources/ai-wiki-req39-skill-mcp-cases.md](sources/ai-wiki-req39-skill-mcp-cases.md)
- analysis-docs 답: [sources/analysis-docs-skill-mcp-cases.md](sources/analysis-docs-skill-mcp-cases.md) · [2/2](sources/analysis-docs-skill-mcp-cases-2.md). 원본은 analysis-docs 저장소 `agent-modules/Skills_MCP_독창사례_구현구조.md`이고, 받을 때는 커밋 전이었습니다.

## 고른 기준

**유형 다섯 가지**는 사용자 예시("배포/이식/확장성")를 나눈 것입니다.
1. skill 하나로 앱 수준 기능
2. 이식: 한 원본, 여러 하니스
3. 배포 · 확장: 도구가 skill을 낳는다
4. MCP 독창 사례
5. 개발 밖 분야

**인기 기준**은 앞 사례 문서([harness-extension-cases-mcp-skills.md](harness-extension-cases-mcp-skills.md))와 같습니다. GitHub ★ 1,000 이상이어야 하고, 그 미만이면 HN 반응이나 레지스트리 수치가 클 때만 넣었습니다. 예외는 Cloudflare MCP(★1.2k)와 Docker MCP Gateway(★1.7k)입니다. 둘 다 벤더 공식이고, 패턴(code mode, 동적 서버)의 대표라서 넣었습니다. Cloudflare의 `@cloudflare/codemode`는 npm 주 114만입니다.

**skills.sh 설치 수는 보드에 쓰지 않았습니다.** ai-wiki가 superpowers 복제 저장소 여럿이 같은 skill을 거의 같은 수(각 93만~113만)로 올린 것을 찾았기 때문입니다. 예를 들어 RigorPilot은 ★491인데 skill당 51만입니다. 스타 · HN · npm 다운로드만 썼습니다.

**표시 방식**
- 카드 색으로 벤더 공식(파랑)과 커뮤니티(흰색)를 나눴습니다.
- Google Workspace CLI는 구글 조직 저장소지만, README가 "Community CLI"라고 하고 공식 `gwscli`가 따로 나와 커뮤니티로 표시했습니다.

## 보드 구성과 고려한 대안

- 위에 제목과 요약(흐름 셋)을 둡니다. 그 아래 유형별 섹션 다섯 개를 가로로 놓고, 각 섹션 맨 위에 그 유형이 왜 중요한지 한 줄을 둡니다.
- 그 아래 "사례에서 보이는 패턴" 7개(노랑)와 분야별 분포 한 문단이 옵니다.
- 맨 아래에는 분야별 대표 표(14분야, MCP 대표 / skill 대표)와 "수치 · 위험 · 출처"가 있습니다.
- 대안 1, 분야 × MCP/skill 매트릭스를 주 그림으로 삼는 안: 첫 요청에는 맞았지만, 사용자가 "독창적인 것 위주"로 좁혀서 유형을 주축으로 하고 분야는 표로 내렸습니다.
- 대안 2, 사례를 패턴에 화살표로 잇는 안: 사례 31개와 패턴 7개 사이에 선이 50개 넘게 생겨 읽히지 않습니다. 그래서 패턴 블록마다 대표 사례 이름만 적었습니다.

## 사례 (31건)

★는 2026-12-08 값이고, 모두 이 세션에서 `gh api`로 다시 조회해 두 답과 맞췄습니다(차이 0~7).

| 유형 | 사례 | 구분 | 인기 | 무엇이 독창적인가 |
|---|---|---|---|---|
| ① | HyperFrames (HeyGen) | 공식 | ★97k | HTML로 장면을 쓰면 렌더러가 MP4로 굽는다. 레지스트리 블록마다 SKILL.md. 렌더 전 검토는 로컬 Studio에서(→ talk-plan "화면을 띄우는 skill 비교") |
| ① | UI/UX Pro Max | 커뮤니티 | ★161k | 디자인 지식을 CSV + BM25 검색 스크립트로 넣음. 하니스 26종용 설치 파일 생성 |
| ① | Kami | 커뮤니티 | ★13k | 조판 엔진 전체가 skill 하나, 같은 스크립트를 MCP 서버로도 염. 설치 경로를 보고 갱신 명령을 안내 |
| ① | Anthropic 문서 skill | 공식 | ★206k | OOXML XML 수준 조작(변경 추적 · 댓글), XSD 117개 번들 |
| ① | godogen | 커뮤니티 | ★7.6k · HN 337 | skill 2개로 게임 전체. 모델이 좋아지자 오케스트레이션을 걷어냄 |
| ② | spec-kit (GitHub) | 공식 | ★154k | 명령 원본을 하니스 41종 형식으로 생성, hook 이벤트 이름까지 변환 |
| ② | Impeccable | 커뮤니티 | ★124k | 하니스 폴더 20여 개를 생성하고 Rust 슬롭 탐지 hook까지 이식 |
| ② | BMAD-METHOD | 커뮤니티 | ★56k | 포크 없이 팀 · 개인 TOML로 skill을 덮어씀, hook 어댑터 하나로 4개 하니스 |
| ② | planning-with-files | 커뮤니티 | ★28k | 하니스 폴더 10여 곳 동기화, 계획을 마치기 전 종료를 막는 stop hook |
| ② | Obsidian 공식 skill | 공식 | ★57k | 매니페스트 5종을 한 plugin에, 앱 회사가 자기 파일 형식을 skill로 |
| ② | openskills · HF skills | 커뮤니티 · 공식 | ★11k · ★11k | skill 목록을 AGENTS.md 색인으로 넣어 비지원 하니스에서도 사용 |
| ③ | npx skills (Vercel) | 공식 | ★43k · npm 주 530만 | 하니스 약 80종 설치기, npm 의존성 버전에 맞춘 skill 설치 |
| ③ | Google Workspace CLI | 커뮤니티 | ★33k · HN 953 | CLI 메타데이터로 skill 95개 생성, 매시간 재생성, 위험 메서드 제외 |
| ③ | Playwright CLI · Chrome DevTools | 공식 | ★16k · ★62k | 벤더가 MCP와 함께 CLI + skill을 냄("이동"으로 단정할 근거는 없음, 요청 45), MCP 도구 정의로 CLI 생성 |
| ③ | google/agents-cli · Lark CLI | 공식 | ★6.5k · ★18k | CLI 패키지에 skill을 실음, skill을 만드는 skill |
| ③ | context-mode | 커뮤니티 | ★35k · HN 570 | hook이 큰 출력을 막고 MCP 샌드박스로 돌림 |
| ③ | claude-mem | 커뮤니티 | ★122k | 관찰자 LLM이 기억을 만들고 MCP로 단계적으로 꺼냄 |
| ③ | n8n-mcp + n8n-skills | 커뮤니티 | ★23k · ★6.8k | 노드 DB를 넣은 MCP와 그 사용법 skill을 짝으로 |
| ③ | skill-creator · Skill Seekers | 공식 · 커뮤니티 | ★15k(Seekers) | 있을 때와 없을 때를 비교 채점하는 평가 루프, 18종 원본을 skill로 변환 |
| ④ | Cloudflare MCP | 공식 | ★1.2k | 엔드포인트 2,594개를 도구 3개, 약 1,100토큰으로(Code Mode) |
| ④ | Docker MCP Gateway | 공식 | ★1.7k | 실행 중 mcp-find · mcp-add로 서버를 찾아 붙임 |
| ④ | mcp2cli · mcporter | 커뮤니티 | ★2.5k · HN 146 · ★5.2k | MCP를 CLI · TS 함수로 변환 |
| ④ | Composio | 커뮤니티 | ★31k | 툴킷 1,000개 이상을 메타 도구로 찾고 인증 · 실행 |
| ④ | KiCad MCP (+ GitHub MCP 툴셋) | 커뮤니티 | ★3.8k | 도구 263개를 분류해 search_tools로 찾게 함 |
| ④ | 개발 밖 앱 조종(Blender · Ableton · Figma talk-to · Unity · Ghidra · FreeCAD) | 커뮤니티 | ★3.5k~38k | 앱 안 플러그인이 소켓 서버, MCP는 얇은 중계 |
| ⑤ | Financial Services (Anthropic) | 공식 | ★42k · HN 213 | 한 원본을 Cowork plugin과 Managed Agent로 배포 |
| ⑤ | Claude for Legal | 공식 | ★10k · HN 225 | 첫 실행 인터뷰로 실무 프로필(CLAUDE.md)을 만들고 모든 skill이 읽음 |
| ⑤ | Knowledge Work Plugins | 공식 | ★38k | 제품 대신 `~~분류` 자리표시자, customizer skill이 실제 도구로 채움 |
| ⑤ | Scientific Agent Skills (K-Dense) | 커뮤니티 | ★60k | DB 조회 skill 하나에 참조 문서 82개, 고른 것만 염 |
| ⑤ | Marketing Skills | 커뮤니티 | ★65k | CLI 없는 도구용 단일 파일 CLI 약 70개, 후원사 공개 규칙 |
| ⑤ | claude-seo | 커뮤니티 | ★35k | SEO 감사를 서브에이전트 20개가 분담 |

구현 구조(폴더 · 핵심 파일 · 호출 흐름)는 보드 카드의 "구현" 줄과 원문 사본에 있습니다.

## 두 답을 합친 방법

**겹친 사례(9건)**: UI/UX Pro Max, K-Dense, context-mode, claude-mem, Google Workspace CLI, npx skills, skill-creator, Cloudflare, Financial Services. 수치는 직접 다시 확인한 값으로, 설명은 파일을 직접 읽은 쪽을 따랐습니다.

**수치가 엇갈린 곳**
- Cloudflare MCP: ai-wiki는 "도구 3개, 약 1,100토큰", analysis-docs는 "도구 2개, 약 1k 토큰"이었습니다.
  - cloudflare/mcp README 표를 직접 열어 보니 Code mode는 도구 3개, 약 1,100토큰이었습니다.
  - 같은 표의 다른 값: 전체 스키마 네이티브 MCP는 2,594개 · 1,170,523토큰, 필수 인자만 남긴 것은 244,047토큰, OpenAPI 원문은 약 200만 토큰입니다.
  - 보드에는 README 표 값을 썼습니다.
- K-Dense 스크립트 수: ai-wiki는 776개, analysis-docs는 Python 518개라고 했습니다.
  - git tree에서 직접 세니 .py 파일 771개, `database-lookup/references/` 82개, SKILL.md 177개였습니다.
  - 보드에는 "Python 스크립트 771개, 참조 문서 82개"로 적었습니다.
- Ableton MCP HN: ai-wiki는 123점(Show HN: Ableton Live MCP), analysis-docs는 102점 · 57점이었습니다. 서로 다른 글이라 보드에는 가장 큰 123점을 적었습니다.

**직접 확인한 것**
- 스타 48개 저장소
- Google Workspace CLI의 `generate-skills.yml`에 있는 `cron: "0 * * * *"`(주석 "Hourly — keeps skills in sync with Discovery API changes")
- Impeccable 루트의 하니스 폴더(.claude, .codex, .cursor, .gemini, .grok, .kiro, .opencode, .pi, .qoder, .trae, .hermes, .devin 등)
- Cloudflare README 표
- K-Dense 파일 수

## 넣지 않은 것과 이유

- **oh-my-openagent(★71k)**: 하니스 중립 core와 어댑터 구조는 이식 사례로 좋습니다. 하지만 analysis-docs가 구독 계정 인증 방식이 약관에 맞는지 확인하지 않았다고 해서 뺐습니다.
- **ECC(★319k)**: 트리만 확인했고 구현 설명이 없어 뺐습니다.
- **baoyu-skills(★28k)**: 공유 패키지를 skill마다 복사하는 구조는 독창적입니다. 하지만 danger-* · post-to-* skill이 약관 위험이라 저장소째 소개하지 않았습니다.
- **Healthcare(★472) · Life Sciences(★676)**: Anthropic 공식이지만 스타가 기준 미달이라 보드에 넣지 않았습니다. Life Sciences에는 임상시험 성공 확률을 몬테카를로로 내는 `clinical-trial-forecast`가 있어, 개발 밖 분야를 더 넓힐 때 후보입니다.
- **UTCP code-mode(★1.8k) · TanStack intent(★366)**: 같은 패턴의 Cloudflare와 npx skills로 대표했습니다.
- **교육 분야**: 두 세션 모두 ★1,000을 넘는 교육 특화 사례를 찾지 못했습니다.
- **약관 위험**: slack-mcp-server stealth mode, linkedin · xiaohongshu MCP, notebooklm-skill, 탐지 회피 브라우저 skill. 보드의 "수치 · 위험 · 출처"에 이름만 적었습니다.

## 발표에 쓸 때 주의

- 이 사례로 짠 발표 기획은 [skill-mcp-talk-plan.md](skill-mcp-talk-plan.md)에 있습니다.
- ★는 오늘 누적값입니다. 화제가 됐던 때의 값이 아닙니다.
- HN 점수는 Algolia 검색 결과라 제목이 다른 글은 빠졌을 수 있습니다.
- Cloudflare 토큰 수치는 벤더 README 값입니다. context-mode의 "99% 축소"는 자체 벤치 결과라 보드에 넣지 않았습니다.
- 보안 사례는 code mode와 앱 조종 MCP의 위험을 보여 줍니다. 근거가 약한 것은 "확인 못 함"으로 말하는 게 안전합니다.
  - Cloudflare workerd 취약점 5건(Check Point, 2026-08, 고쳐짐). analysis-docs가 글 앞부분만 읽음.
  - Blender MCP 소켓 서버에 인증 없음(README). 관리자 계정 탈취 HN 글은 상세 미확인.
- 사실 확인이 더 필요하면 ai-wiki 세션에 묻습니다.

## 변경 이력

- 2026-12-10: Playwright CLI · Chrome DevTools 행의 "MCP → CLI 이동"을 "MCP와 함께 CLI + skill"로 고침(ai-wiki 요청 45)
- 2026-12-09: HyperFrames 행에 Studio 검토 단계와 기획 문서 링크를 더함
- 2026-12-08: 발표 기획 문서 링크를 더함
- 2026-12-08: 사용자 요청("조사 결과 아티팩트로 제공해줩봐")으로 같은 내용의 Docs 아티팩트를 만들고 링크를 적음. 저장소 링크 42개를 원문 사본과 대조함
- 2026-12-08: 문서 작성. ai-wiki 요청 39(skill · MCP 사례)와 analysis-docs 답을 합쳐 31건을 다섯 유형으로 고르고 보드를 만듦. 원문 사본을 docs/sources/에 둠
