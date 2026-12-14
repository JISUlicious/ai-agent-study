# 기획: 최신 AI 에이전트 구성요소 둘러보기

새 발표 덱의 기획 문서입니다(2026-12-14 사용자 요청). 슬라이드는 아직 만들지 않습니다.

## 요청

- 이전의 "AI Agent 구성요소" 덱([presentation-slides.md](presentation-slides.md), 67쪽)은 LLM에서 시작해 최신 에이전트로 올라가는 방향이었습니다.
- 이번에는 새 파일에서 **최신 에이전트를 먼저 놓고, 주요 구성요소를 순서대로 짚어 봅니다.**
- 청중: 개발을 직접 해 보지 않은 바이브코더, 또는 개발 지식이 조금 있는 에이전트 초급자.

## 핵심 메시지

> 에이전트는 모델 하나가 아니라, 모델을 감싼 여러 부품(하니스)이 한 번의 요청을 처리하는 구조다.
> 내가 쓰는 명령과 파일(CLAUDE.md, /compact, 권한 모드, /mcp …)은 그 부품을 조정하는 손잡이다.

청중이 가져갈 것:

1. 요청 하나가 에이전트 안에서 어떤 순서로 처리되는지 말할 수 있다.
2. 화면에서 보이는 동작(도구 호출 표시, 승인 팝업, 압축 알림 등)이 어느 부품의 일인지 안다.
3. 결과가 이상할 때 어느 부품을 만져야 하는지(지시 파일, 권한, 컨텍스트, 검증) 짐작할 수 있다.

## 청중과 작성 원칙

| 청중의 특징 | 작성 원칙 |
|---|---|
| 에이전트를 매일 쓰지만 안쪽 구조는 모름 | 실제 화면 · 명령에서 출발해 부품으로 들어감 |
| 코드를 읽기 어려움 | 코드 대신 그림과 실제 화면 문구. 필요하면 짧은 설정 파일 예시까지만 |
| 용어가 낯섦 | 통용 용어는 원래 표기로 쓰고, 처음 나올 때 한 줄로 풀이 |
| 하니스마다 이름이 다름 | 대표 하니스 하나를 기준으로 쓰고, 다른 하니스의 이름은 괄호로 병기 |

기존 작성 기준([presentation-slides.md](presentation-slides.md) "디자인과 작성 기준")을 따릅니다: 키워드와 짧은 한 줄, 그래프는 한 층만, 은유 금지, 제목은 용어와 명사, 핵심 노드 하나만 포인트 컬러.

## 이전 덱과의 차이

| 덱 | 방향 | 청중 | 이번 덱과의 관계 |
|---|---|---|---|
| AI Agent 구성요소 (67쪽) | LLM → Tool → ReAct → … → 범용 에이전트, 아래에서 위로 | 에이전트를 처음 다루는 개발자 | 장 단위 그림 재사용 후보 |
| LLM에서 AI Agent로 (26쪽) | X → 모델 → y 한 줄이 커지는 과정 | 같음 | 마지막 장(범용 에이전트 구조)을 지도 후보로 |
| AI 에이전트: 개념 · 기능 · 구성요소 (35쪽) | 개념 → 기능 → 개발자가 만드는 모듈 | 초중급 엔지니어 | 구성요소 묶음과 근거 재사용 |
| **이번 덱** | **완성된 에이전트에서 출발해 한 턴의 흐름을 따라감** | **바이브코더 · 초급자** | 사용자 접점(명령 · 파일 · 화면)을 부품과 잇는 것이 새로 더하는 부분 |

새로 더하는 부분은 [harness-vs-lecture-structure.md](harness-vs-lecture-structure.md)에서 정리한 "이전 강의 구조에 없던 사용자 기능"(사람 쪽 접점, 세션 바깥 실행, 확장의 포장 · 설정)과 겹칩니다.

## 순서를 정하는 방법

세 안을 비교했습니다(해석).

| 안 | 순서 | 장점 | 약점 |
|---|---|---|---|
| **A. 한 턴의 흐름 (추천)** | 요청 → 컨텍스트 조립 → 모델 호출 → 도구 요청 → 권한 → 도구 실행 → 결과 반영 → 반복 → 압축 → 멈추기 전 검증 → 답 → 저장 | "Enter를 누르면 무슨 일이 일어나나"라는 이야기 하나로 이어짐. 각 부품이 일하는 자리에서 등장 | Skills, MCP, Hook 같은 확장이 흐름 중간에 끼어 처음 듣는 사람에게 많아 보일 수 있음 |
| B. 안쪽에서 바깥으로 | 모델 → 루프 → 도구 → 컨텍스트 → 확장(skill, MCP, hook) → 운영 | 핵심과 확장의 구분이 선명함 | 개념 · 기능 · 구성요소 덱의 3부와 겹침. 순서의 이유가 청중에게 덜 와닿음 |
| C. 사용자가 처음 만지는 순서 | 설치 → 지시 파일 → 권한 모드 → plan → MCP · skill → goal | 실습형 발표에 맞음 | 부품의 구조보다 사용법 안내에 가까워짐 |

A를 기본으로 하고, 맨 앞에 전체 지도 한 장, 맨 뒤에 루프 바깥(세션 · 확장 포장 · 서피스) 한 묶음을 둡니다. 흐름의 근거는 [agent-components-implementation.md](agent-components-implementation.md) "한 턴의 순서"와 [harness-architecture.md](harness-architecture.md) "턴 흐름"입니다.

## 공통 예시

바이브코더가 가장 많이 하는 작업인 웹 앱 기능 추가를 씁니다: **"회원가입 페이지 만들어줘"**. 이 요청 하나를 모든 장에서 따라갑니다(예: 컨텍스트 장에서는 CLAUDE.md의 "Next.js · Tailwind 사용", 권한 장에서는 `npm install` 승인, 검증 장에서는 테스트 실행).

## 구성안 (초안)

장마다 세 칸을 기본으로 둡니다: **무엇인가**(한 줄 정의) · **어떻게 동작하나**(그림) · **내가 만지는 곳**(명령 · 파일 · 화면). 쪽수는 1시간 기준 예상입니다.

| 순서 | 구성요소 | 흐름에서의 자리 | 내가 만지는 곳 (대표: Claude Code) | 쪽 |
|---|---|---|---|---|
| 0 | 도입 | "회원가입 페이지 만들어줘"를 보냈을 때 화면에 보이는 것 | 실제 진행 화면 | 2 |
| 1 | 전체 지도 | 모델 + 하니스, 한 턴의 흐름 | — | 1 |
| 2 | LLM | 판단을 맡는 엔진. 다음 토큰 예측, 학습 시점 이후는 모름 | /model, /effort | 2 |
| 3 | 에이전트 루프 | 생각 → 행동 → 관찰을 도구 호출이 없을 때까지 반복 | 진행 표시, Esc로 멈춤, 도는 중에 끼어들기(steering) | 2 |
| 4 | 컨텍스트 조립 | 매 턴 모델에 들어가는 것: system prompt, 지시 파일, 도구 목록, 대화 | CLAUDE.md · AGENTS.md, /context | 2 |
| 5 | Skills | 이름 · 설명만 두고 필요할 때 본문을 읽는 지시서 | /skills, /이름으로 직접 부르기 | 2 |
| 6 | 계획 · 할 일 | 실행 전에 단계를 세우고, 하면서 할 일 목록을 갱신 | Plan 모드(Shift+Tab), 할 일 목록 표시 | 2 |
| 7 | 도구 | 모델이 부르고 하니스가 실행: 파일 읽기 · 쓰기, 명령 실행, 검색 | 도구 호출 표시, 변경점(diff) | 2 |
| 8 | 권한 · 샌드박스 | 도구 실행 전에 허용 · 확인 · 거부를 정하고, 실행 범위를 격리 | 권한 모드(Shift+Tab), 승인 팝업, allow · deny 규칙 | 2 |
| 9 | MCP | 외부 서비스(DB, 디자인 툴, 이슈 트래커)를 도구로 연결 | /mcp, MCP 설정 | 2 |
| 10 | Sub-agents | 도구로 띄우는 또 하나의 루프. 따로 일하고 요약만 돌려줌 | /agents, 서브에이전트 정의 파일 | 2 |
| 11 | Hooks | 단계 사이에 자동으로 끼어드는 규칙(차단, 문맥 추가, 자동 실행) | /hooks, 설정 파일 | 2 |
| 12 | Compaction | 기록이 길어지면 오래된 부분을 요약으로 바꿈 | /compact, 자동 압축 알림 | 2 |
| 13 | 검증 · Goal | 끝났다고 하기 전에 확인하고, 목표까지 다시 돌림 | /goal, 리뷰 명령, 테스트 실행 지시 | 2 |
| 14 | 세션 · 메모리 | 대화를 저장해 이어 쓰고 되돌리고, 세션을 넘는 기억을 파일로 남김 | /resume, /rewind, /memory | 2 |
| 15 | 루프 바깥 | plugin으로 묶어 설치, 백그라운드 실행, 스케줄, 여러 서피스(CLI · IDE · 앱 · 웹) | /plugin, /schedule, 백그라운드 작업 | 2 |
| 16 | 정리 | 지도 다시 보기 + "이상할 때 만질 곳" 표 | — | 2 |

합계 약 34쪽(표지 · 목차 포함 약 36쪽).

## 장 형식 예시: 권한 · 샌드박스

| 칸 | 내용 |
|---|---|
| 무엇인가 | 모델이 부른 도구를 실행해도 되는지 정하는 단계와, 실행이 닿는 범위를 좁히는 격리 |
| 어떻게 동작하나 | 도구 요청 → 규칙 확인(allow · ask · deny) → ask면 사용자 승인 → 격리된 환경에서 실행 → 결과를 모델에 돌려줌(거부도 결과로 돌아감) |
| 내가 만지는 곳 | 권한 모드 순환(Shift+Tab), 승인 팝업, 규칙 파일. 예시: `npm install`은 허용, `rm -rf`는 거부 |

## 근거 자료 (저장소 문서)

| 구성요소 | 근거 문서 |
|---|---|
| 전체 흐름 · 지도 | [agent-components-implementation.md](agent-components-implementation.md), [harness-architecture.md](harness-architecture.md) |
| 사용자 접점(명령 · UI) | [harness-user-features.md](harness-user-features.md), [harness-vs-lecture-structure.md](harness-vs-lecture-structure.md) |
| Hooks | [hook-points.md](hook-points.md), [hook-uses.md](hook-uses.md) |
| Skills · MCP · plugin | [harness-extension-cases-mcp-skills.md](harness-extension-cases-mcp-skills.md), [harness-builtin-integration.md](harness-builtin-integration.md) |
| 모듈 구분과 정의 | [concept-function-component-research.md](concept-function-component-research.md), [sources/agent-modules-mapping.md](sources/agent-modules-mapping.md) |
| LLM · 루프 · 컨텍스트 그림 | [presentation-slides.md](presentation-slides.md)(67쪽 덱), [llm-to-ai-agent-deck.md](llm-to-ai-agent-deck.md) |

## 확인할 사실

슬라이드를 만들기 전에 ai-wiki나 analysis-docs로 다시 확인할 것들입니다.

- 대표 하니스의 명령과 단축키가 지금도 같은지(/goal, /rewind, /agents, /hooks, Shift+Tab 순환, 권한 기본값 auto). 조사 기준일이 2026-12-02라 발표일 기준으로 다시 봐야 합니다.
- 하니스별 같은 기능의 다른 이름(예: AGENTS.md · CLAUDE.md, /compact · /compress, /btw · /side).
- 검증 · Goal 장에서 "완료를 누가 판정하는지"의 하니스별 차이([harness-user-features.md](harness-user-features.md) "/goal 도입 순서").

## 정할 것

| 항목 | 추천 | 이유 |
|---|---|---|
| 발표 시간 | 1시간(약 36쪽) | 이전 발표와 같은 길이로 가정 |
| 대표 하니스 | Claude Code, 다른 하니스 이름은 괄호로 병기 | 사용자 기능 조사에서 기능 범주가 가장 많이 채워짐([harness-user-features.md](harness-user-features.md)) |
| 순서 | A안(한 턴의 흐름) | 위 비교 |
| 디자인 | 시안 D(이전 두 덱과 같음) | 장 그림을 옮겨 쓰기 쉬움 |
| 실제 화면 | 장마다 화면 캡처 한 장 넣기 | 청중이 아는 화면에서 부품으로 들어가기 위해. 캡처는 발표자가 준비하거나 Claude가 자리만 표시 |
| 파일 | `agent-walkthrough-slides.html` | 새 파일(사용자 요청) |

## 변경 이력

- 2026-12-14: 문서 작성
