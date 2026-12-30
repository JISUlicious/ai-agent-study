# 문서 목록

| 문서 | 내용 |
|---|---|
| [docs/llm-to-agent-evo.md](docs/llm-to-agent-evo.md) | 발전 흐름 페이지의 구조, 보드 동기화, 결정 사항, 카드 검증 |
| [docs/whiteboards-and-slides.md](docs/whiteboards-and-slides.md) | claude.ai 화이트보드, 구성요소 슬라이드, 슬라이드 구성 기준, 디자인 시안 |
| [docs/coding-agent-components.md](docs/coding-agent-components.md) | 최신 코딩 에이전트의 구성요소 조사와 발전 흐름 그래프 대조 |
| [docs/agent-component-views.md](docs/agent-component-views.md) | AI 에이전트 구성요소를 여러 관점으로 겹쳐 본 개념 장 후보와 시각화 방향 |
| [docs/agent-components-concept.md](docs/agent-components-concept.md) | 개념 장의 두 줄 구성안(8칸, Persistence는 Memory에 합침), 검토와 비판적 검토, 역사 서술의 근거 확인 |
| [docs/evaluation-elements.md](docs/evaluation-elements.md) | Evaluation에 넣을 평가 요소(Anthropic 평가 글, 구축 가이드, AI-Native SDLC Playbook)와 매트릭스에 더한 넷 |
| [docs/agent-components-implementation.md](docs/agent-components-implementation.md) | 구현 장의 구성요소 14개, 하니스 6개의 보급, 한 턴의 순서, 개념 장과의 대응 |
| [docs/presentation-slides.md](docs/presentation-slides.md) | 발표 "AI Agent 구성요소"(처음 제목 "AI Agent: 구성과 구현") HTML 슬라이드(67쪽): 보는 방법, 디자인과 기준, 구성과 목차, 구성안과 순서 비교, 구현 방식, 구성안에서 바꾼 것, 검토 의견, Verification과 hook 검토 |
| [docs/presentation-fact-checks.md](docs/presentation-fact-checks.md) | 발표 슬라이드의 사실 확인 기록: ai-wiki 요청 11(15개 장), 15(Act-only 실패와 원문 그림), 16(Qwen3.5 템플릿), 17(RAG 검색 방식), 19~21(CoT 예시), 23(초기 에이전트 사례), 28 · 29(Prompt 장, In-context learning), 30(출처 표기 전체 검증), 31(Instruction tuning), analysis-docs의 MCP 스펙 확인 |
| [docs/presentation-fact-checks-transformer.md](docs/presentation-fact-checks-transformer.md) | 사실 확인 기록 중 context window와 Transformer 구조: ai-wiki 요청 18(창 크기를 정하는 구조적 요인), 22(창을 채우는 것과 thinking · 출력), 24(RoPE가 들어가는 자리), 25(최신 LLM의 위치 인코딩) |
| [docs/hook-points.md](docs/hook-points.md) | 하니스 6개의 hook 지점(단계별), hook이 하는 일, hook과 middleware, hook을 감싸는 상자로 그리는 안, 판정 모델을 붙이는 hook, 쓰임 조사 |
| [docs/loop-interventions.md](docs/loop-interventions.md) | 루프 개입 장치 스터디: 내장 단계 · 하니스 확장 · 사용자 hook을 묶은 분류, 하니스별 마지막 결정권, 내장 context 단계 · 기록 · 알림 비교, 루프 지점별 종합(ai-wiki 요청 27) |
| [docs/hook-uses.md](docs/hook-uses.md) | Hook 쓰임 분류 스터디: 기능 분류(8), 하니스별 first-party 기능과 사용자 hook, hook이 아닌 내장 기능, 신뢰도 근거("Put guardrails in hooks"), 구성요소 대응 출처, Hook 섹션 재구성 후보(ai-wiki 요청 26) |
| [docs/verification-hook-review.md](docs/verification-hook-review.md) | Verification을 hook으로 합칠지 검토(2026-11-24), 판정 모델을 붙이는 방법(ai-wiki 요청 13). presentation-slides.md에서 옮김 |
| [docs/concept-function-component-research.md](docs/concept-function-component-research.md) | 새 발표(개념 · 기능 · 구성요소) 조사 |
| [docs/sources/agent-modules-mapping.md](docs/sources/agent-modules-mapping.md) | analysis-docs의 에이전트 구현 모듈 대응표 사본 |
| [docs/harness-user-features.md](docs/harness-user-features.md) | 다음 발표용 조사: 에이전트 하니스의 사용자 기능(UI 항목 · slash command) 하니스 × 범주 표, 공통 구조, 특화 기능, 관찰(ai-wiki 요청 32, Grok Build는 33). 화이트보드 링크 |
| [docs/harness-implementation-evidence.md](docs/harness-implementation-evidence.md) | 하니스 8곳 × 기능 범주 15개를 소스 코드로 확인할 수 있는지: 소스 공개 여부, 판정표, 구현 위치, 구현 방식이 갈리는 지점(ai-wiki 요청 34). 화이트보드 링크 |
| [docs/harness-extension-points.md](docs/harness-extension-points.md) | 하니스 8곳의 사용자 확장 지점 7개 항목(지시 파일, 서브에이전트 정의, 권한 규칙, 스케줄 정의, UI, 코드 확장 API, 기타)의 판정 · 근거 · 확신도, 위키와 현재 코드의 차이(ai-wiki 요청 36 원문) |
| [docs/harness-extension-cases.md](docs/harness-extension-cases.md) | 하니스 확장 지점을 써서 사용자가 실제로 만든 사례: 확장 지점별 선별 표, 복합 사례, 패턴 · 주의, ai-wiki 요청 37 원문(46건 + 복합 14건) |
| [docs/harness-extension-cases-mcp-skills.md](docs/harness-extension-cases-mcp-skills.md) | MCP · Skills · 커스텀 명령 · plugin 활용 사례(analysis-docs 조사에서 16건 선별), 전제 변경 4건(Codex plugin, Claude Code mod, Antigravity plugin 5요소, Grok Build .claude-plugin), 해석 · 공백 |
| [docs/harness-extension-popular.md](docs/harness-extension-popular.md) | 확장 지점별 인기 · SNS 화제 사례(GitHub 스타 · HN 점수)와 화제가 된 사고 · 보안 · 약관 사건, 인기에서 보이는 것(ai-wiki 요청 38 원문) |
| [docs/harness-skill-scripts-mcp.md](docs/harness-skill-scripts-mcp.md) | skill에 로컬 스크립트를 넣어 쓰는 사례(용도별)와 skill + MCP 세트 배포 사례, 하니스별 실행 · 의존 선언 방식, MCP 대신 스크립트 찬반, ClawHub 악성 skill 방식 |
| [docs/skill-mcp-deck.md](docs/skill-mcp-deck.md) | 발표 "AI 에이전트 활용"(옛 제목 "엑셀부터 Blender까지")의 구현 방식 일곱 갈래로 짠 쪽별 구성안(본문 41쪽 + 부록 4쪽), 만드는 방식, HTML · PDF 초안, 07 대표 후보 조사와 n8n 교체 |
| [docs/demo-screenshots.md](docs/demo-screenshots.md) | 덱 주요 사례의 동작 예시 그림(`docs/demo-shots/`): 그림별 출처, 정한 것, 덱에 넣기 전 확인할 것, 설치 위치 |
| [docs/skill-mcp-talk-plan.md](docs/skill-mcp-talk-plan.md) | 사례로 짤 새 발표 "엑셀부터 Blender까지"의 인터뷰 답, 정한 것과 대안, 구현 방식별 장 구성안(일곱 갈래)과 재구성 근거, 9장 자료 분석, 화면을 띄우는 skill 비교 |
| [docs/skill-mcp-creative-cases.md](docs/skill-mcp-creative-cases.md) | skill · MCP 독창 활용 사례 31건(앱 수준 skill, 하니스 이식, 배포 · 확장, MCP 독창 사례, 개발 밖 분야), 패턴 7개, 분야별 대표, 두 답을 합친 방법과 뺀 것(ai-wiki 요청 39 · analysis-docs). 보드 "Skill · MCP 독창 사례" |
| [docs/sources/ai-wiki-req39-skill-mcp-cases.md](docs/sources/ai-wiki-req39-skill-mcp-cases.md) | ai-wiki 요청 39(skill · MCP 사례) 답 사본 |
| [docs/sources/ai-wiki-cli-skill-examples.md](docs/sources/ai-wiki-cli-skill-examples.md) | ai-wiki 답 사본: CLI와 Skill을 함께 제공하는 사례 5개 + 예비 1개(2026-12-15) |
| [docs/sources/ai-wiki-n8n-mcp-db-location.md](docs/sources/ai-wiki-n8n-mcp-db-location.md) | ai-wiki 답 사본: n8n-mcp 노드 · 템플릿 DB 위치와 플러그인이 등록하는 서버(2026-12-15) |
| [docs/sources/ai-wiki-gws-human-or-agent.md](docs/sources/ai-wiki-gws-human-or-agent.md) | ai-wiki 답 사본: Google Workspace CLI(gws)의 대상(사람 · 에이전트), 출력, 인증, 에이전트 기능(2026-12-15) |
| [docs/sources/ai-wiki-cloudflare-mcp-token-table.md](docs/sources/ai-wiki-cloudflare-mcp-token-table.md) | ai-wiki 답 사본: cloudflare/mcp README 토큰 비교 표 수치의 의미와 결과 크기 상한(2026-12-15) |
| [docs/sources/ai-wiki-gws-generate-skills.md](docs/sources/ai-wiki-gws-generate-skills.md) | ai-wiki 답 사본: `gws generate-skills`의 매시간 PR 생성, ClawHub 배포, 로컬 실행 옵션, Discovery 캐시(2026-12-15) |
| [docs/sources/ai-wiki-clawhavoc-factcheck.md](docs/sources/ai-wiki-clawhavoc-factcheck.md) | ai-wiki 답 사본: ClawHub 악성 Skill(ClawHavoc 341 → 824개) 원 출처 · 정의, 'Twitter' Skill 출처, Cisco · Snyk 사례(2026-12-15) |
| [docs/sources/analysis-docs-skill-mcp-cases.md](docs/sources/analysis-docs-skill-mcp-cases.md) | analysis-docs의 Skills · MCP 독창 사례 구현 구조 사본(1/2, 2/2는 [-2](docs/sources/analysis-docs-skill-mcp-cases-2.md)) |
| [docs/harness-builtin-integration.md](docs/harness-builtin-integration.md) | skill · MCP가 하니스 내장 기능(훅 · 승인 · 태스크 · 압축 · 상태줄 · 패널 · 파일 뷰어 · MCP Apps)과 맞물리는 사례, 연동 패턴 5종(호출 · 트리거 · UI 차용 · 대체 · 기록 읽기), 하니스별 개방도 |
| [docs/harness-architecture.md](docs/harness-architecture.md) | 하니스의 추상 구조: 시스템 지도(세션 · 루프 단계 사이 hook 지점 · 백그라운드 실행기 · 미리보기 · 도구 레지스트리 · plugin)와 턴 흐름별 hook 시점(별도 화이트보드) |
| [docs/harness-vs-lecture-structure.md](docs/harness-vs-lecture-structure.md) | 에이전트 구성요소 슬라이드 · "LLM에서 AI Agent로" 덱의 최종 구조에 없는 하니스 사용자 기능(사람 쪽 접점 · 세션 바깥 실행 · 확장 포장)과 단위가 다른 것 |
| [docs/llm-to-ai-agent-deck.md](docs/llm-to-ai-agent-deck.md) | 발표 "LLM에서 AI Agent로"(구조로 뜯어보는 AI Agent) 덱 26쪽: 구성, 디자인, 주요 결정, HTML · PDF 내보내기 |
| [docs/agent-eval-observability.md](docs/agent-eval-observability.md) | 구현 바깥에서 다룰 평가 · 관측성: 채점 계층과 상태 변화, 궤적 평가 논쟁, 벤치마크 함정, LLM 판정 한계, 비결정성, 효율, 안전, trace 구조 · 도구 · 운영 실패 → 평가셋 루프, 위키 공백, 덱 확장 후보, 세 갈래 별도 발표 구성안(ai-wiki 요청 39), 웹 보완(OTel GenAI 규약 · 관측 도구 · Claude Code 관측 기능 · 마스킹 · 프롬프트 레지스트리) |
| [docs/agent-in-use-observation.md](docs/agent-in-use-observation.md) | 사람이 에이전트를 쓰면서 보는 것: "직접 읽어라"는 주장(Anthropic, Böckeler, Hashimoto 등), 관행(diff · 승인 · steer · 되감기 · plan · 비용), 읽기의 한계, 자율성 쪽 주장과 위험 사례(ai-wiki 요청 40), 웹 보완(인물 원문 · 실제 사고 · 사람을 잰 연구) |
| [docs/eval-observation-lecture-plan.md](docs/eval-observation-lecture-plan.md) | 강의 "만든 다음: AI Agent 평가와 관찰" 기획안: 개요, 인터뷰 결정, 핵심 메시지, 수치 원칙, 30쪽 구성(장별 예시 · 근거), 대안, 남은 결정 |
| [docs/eval-observation-deck.md](docs/eval-observation-deck.md) | 발표 "AI Agent 관찰과 평가" HTML 덱(33쪽): 만드는 방식, 검증, 남은 것 |
| [docs/agent-components-intro-plan.md](docs/agent-components-intro-plan.md) | 비개발자용 발표 "AI Agent 구성요소와 동작 흐름" 기획안: 동작 흐름, 흐름 후보 비교, 관통 예시, 20쪽 구성(더 알아보기 2쪽 포함), 구성요소 쪽의 틀, 정한 것 |
| [docs/agent-intro-deck.md](docs/agent-intro-deck.md) | 비개발자용 발표 "AI Agent 구성요소와 동작 흐름" HTML · PDF 덱(20쪽): 만드는 방식, 화면의 약속, 기획안에서 달라진 것, 사실 확인, 남은 것 |
| [docs/agent-intro-deck-review.md](docs/agent-intro-deck-review.md) | 비개발자용 "AI Agent 구성요소와 동작 흐름" 덱 초안의 검토 결과: 고칠 것 6개와 고칠 안, 다시 보니 문제가 아닌 지적, 사실 확인 |
| [docs/slide-writing-style-analysis.md](docs/slide-writing-style-analysis.md) | 사용자가 고친 발표 문구의 수정 전후, 문체 패턴(제목 · 하단 문구 · 낱말 · 근거 · 흐름), 발표 자료 작성 가이드화 검토 |
| [docs/slide-writing-guide.md](docs/slide-writing-guide.md) | 발표 자료 작성 가이드(초안): 제목 · 하단 문구 · 카드 · 낱말 · 근거 · 흐름 · 강조 규칙과 예, 예외, 점검표 |
| [docs/llm-judge-practice.md](docs/llm-judge-practice.md) | LLM Judge 실무 설계: 판정 만드는 법, 사람 라벨과 맞추기, 에이전트 · skill · MCP 판정, 쓰지 말아야 할 때, 쌍대 비교 · 여러 판정, 용어(보고–상태 정합성), 강의 반영안(ai-wiki 요청 41) |
| [docs/llm-judge-evidence.md](docs/llm-judge-evidence.md) | LLM Judge 실제 도입 사례, 여러 출처가 함께 권하는 원칙, 효과가 측정된 기법, 판정 실패 유형, MCP 도구 판정(ai-wiki 요청 42) |
| [docs/sources/ai-wiki-req42-llm-judge-gaps.md](docs/sources/ai-wiki-req42-llm-judge-gaps.md) | ai-wiki 요청 42 원 답변 사본 |
| [docs/llm-judge-criteria.md](docs/llm-judge-criteria.md) | LLM Judge 평가 기준 설계: 기준 만드는 법, 분해, 기준 설계의 측정 효과, 업계 기준 목록, 에이전트 기준 축, 기준 문장 쓰는 법(ai-wiki 요청 43) |
| [docs/sources/ai-wiki-req43-llm-judge-criteria.md](docs/sources/ai-wiki-req43-llm-judge-criteria.md) | ai-wiki 요청 43 원 답변 사본 |
| [docs/answer-quality-dimensions.md](docs/answer-quality-dimensions.md) | 답변 품질 차원(환각 · 근거성 · 충실성 · 사실성 · 완전성)의 분류 체계, 용어 경계, 측정 방법, 에이전트로 옮기기, 차원 분리로 드러난 것(ai-wiki 요청 44), 원 논문 16편 웹 확인 |
| [docs/sources/ai-wiki-req44-answer-quality-dimensions.md](docs/sources/ai-wiki-req44-answer-quality-dimensions.md) | ai-wiki 요청 44 원 답변 사본 |
| [docs/sources/ai-wiki-req46-zhao-2026-factcheck.md](docs/sources/ai-wiki-req46-zhao-2026-factcheck.md) | ai-wiki 요청 46 원 답변 사본: Zhao 2026 원 논문과 수치 확인 |
| [docs/sources/ai-wiki-req46b-zhao-2026-setup.md](docs/sources/ai-wiki-req46b-zhao-2026-setup.md) | ai-wiki 요청 46 후속 원 답변 사본: Zhao 2026 실험 조건(모델 · 스캐폴드 · 벤치마크) |
| [docs/sources/ai-wiki-req47-passk-factcheck.md](docs/sources/ai-wiki-req47-passk-factcheck.md) | ai-wiki 요청 47 원 답변 사본: pass@k · pass^k의 출처와 정의 |
| [docs/sources/ai-wiki-req48-alphaeval-factcheck.md](docs/sources/ai-wiki-req48-alphaeval-factcheck.md) | ai-wiki 요청 48 원 답변 사본: AlphaEval 서지 · 수치 · 점수 의미 확인 |
| [docs/sources/ai-wiki-req52-alphaeval-partners.md](docs/sources/ai-wiki-req52-alphaeval-partners.md) | ai-wiki 요청 52 회신: AlphaEval 파트너 기업 7곳(이름 비공개, 연구팀 전체의 파트너) |
| [docs/sources/ai-wiki-req49-perry-factcheck.md](docs/sources/ai-wiki-req49-perry-factcheck.md) | ai-wiki 요청 49 원 답변 사본: Perry 외 연구 확인(위키에 없음)과 가까운 대안 |
| [docs/sources/ai-wiki-req50-perry-ingest.md](docs/sources/ai-wiki-req50-perry-ingest.md) | ai-wiki 요청 50 원 답변 사본: Perry 외 · METR · Khalid 외 2026 ingest 결과(실험 방법, 결과, 단서) |
| [docs/sources/ai-wiki-req51-efficiency.md](docs/sources/ai-wiki-req51-efficiency.md) | ai-wiki 요청 51 답변 정리: "효율" 쪽의 측정 지표와 증상 → 개선 지점 근거 판정(개입 횟수 약, 지연 근거 없음) |
| [docs/sources/ai-wiki-compaction-factcheck.md](docs/sources/ai-wiki-compaction-factcheck.md) | ai-wiki 답변 사본: "AI Agent 구성요소" 덱 53쪽 Compaction 개념의 사실 확인 |
| [docs/sources/ai-wiki-goal-loop-factcheck.md](docs/sources/ai-wiki-goal-loop-factcheck.md) | ai-wiki 답변 사본: "AI Agent 구성요소" 덱 63쪽 Goal loop의 판정 방식(Claude Code hook, Ralph, 제품별 /goal) 확인 |
| [docs/sources/ai-wiki-req45-skill-mcp-deck-factcheck.md](docs/sources/ai-wiki-req45-skill-mcp-deck-factcheck.md) | ai-wiki 요청 45 원 답변 사본: 구현 방식별 덱에 새로 넣은 사실 확인 |
| [docs/hosting.md](docs/hosting.md) | 정적 페이지를 주소로 공개하는 방법과 대안 |

작업 기록은 [logs.md](logs.md)에 있습니다.
