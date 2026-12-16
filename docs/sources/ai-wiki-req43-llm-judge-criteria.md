# LLM Judge 평가 기준(criteria) 자체에 대한 조사: 로컬 위키와 원문 소스

- 날짜: 2026-12-08
- 방법: 로컬 위키(`wiki/`)와 원문 소스(`sources/`, PDF는 같은 이름의 `.md`)를 grep하고 직접 읽었다. 웹 검색·페치는 쓰지 않았고 프로젝트 파일은 수정하지 않았다.
- 용도: 강의 "AI Agent 관찰과 평가" 슬라이드 14 "LLM Judge 구성"(FDE 대상). 이번 주제는 **무엇을 기준으로 채점하는가**다.
- 근거 강도: **강** = source-summary 페이지나 원문을 직접 읽음 / **중** = concept·entity 페이지에만 있음 / **약** = 지나가는 언급(참고문헌 한 줄 등) / **없음**
- 표기: 추론은 "(추론)", 슬라이드에 바로 쓸 만한 항목은 🎯. 원문 인용은 저작권 규칙상 하나만 넣고 나머지는 한국어로 풀어 썼다.
- 앞선 두 조사(`llm-judge-practice-wiki-survey.md`, `llm-judge-gaps-wiki-survey.md`)에 이미 있는 내용은 "(이전 조사)"로 한 줄만 적었다.

---

## 0. 이전 조사에서 이미 다룬 기준 관련 항목 (한 줄씩)

- (이전 조사) 이진 pass/fail 권장, 1–5 척도 대신 "확인 가능한 주장" 루브릭 — LangChain 체크리스트, Lance Martin 2026
- (이전 조사) GAMUT 2단 메타 루브릭과 meets/partial/missing/contradicts(−2) 판정
- (이전 조사) 기준마다 판정기를 따로 두기(Anthropic, LangChain의 5개 판정기 사례)와 반대 증거(CUA 검증기는 루브릭 전체를 한 번에 채점하는 편이 나음)
- (이전 조사) ACES `expected_behavior` 평문 기준과 accuracy의 이진 기준 5개
- (이전 조사) MLflow 지시문 4부분(무엇을 평가/무엇을 볼지/어떻게 판정/출력 형식), G-Eval의 criteria→평가 단계 자동 생성
- (이전 조사) Agent-as-a-Judge 의존성 DAG: 평평한 체크리스트 22–45% → 의존성 반영 6.5–29%
- (이전 조사) Netflix RART(이유까지 맞추는 루브릭 튜닝), AlphaEval의 "evaluation criteria drift", EvalGen은 AutoRefine 참고문헌에만 있음
- (이전 조사) MCP-Bench-Wiki 판정 루브릭 6차원(Task fulfillment, Grounding, Tool appropriateness, Parameter accuracy, Dependency awareness, Efficiency)
- (이전 조사) Lee 2024 이진 체크리스트 분해(Always-on survey 재인용), Adobe Tamhane 자기 체크리스트 MCC −0.379

---

## 1. 기준을 정의하고 만드는 방법에 관한 연구

### 1-1. 루브릭 자동 생성: 생성과 채점을 분리한다
- 🎯 **CUA Universal Verifier의 루브릭 생성 규칙 다섯 가지.** (1) *유령 기준(phantom criteria)*: LLM이 만든 루브릭은 과제에 없던 요구사항을 자주 끼워 넣어 분모를 키우고 제대로 끝낸 에이전트를 감점한다. (2) *연쇄 오류*: 기준끼리 논리적으로 독립이 아니면 앞의 실수 하나가 뒤 기준까지 감점시킨다. (3) *생성과 채점 분리*: 한 번의 호출로 루브릭을 만들고 채점까지 하면 에이전트 행동에 맞춘 기준이 생긴다. 그래서 궤적을 보지 않고 과제 설명만으로 루브릭을 먼저 만든다. (4) 스크린샷 증거를 넣은 채점과 뺀 채점을 두 번 해서 환각을 찾는다. (5) *조건부 기준*: "유기농 블루베리, 없으면 일반 블루베리"처럼 현실에 따라 적용 여부가 갈리는 기준은 생성 때 조건부로 표시하고, 조건이 맞지 않으면 분모에서 뺀다. 채점 중에 요청하지 않은 부작용(unsolicited side-effects)을 잡는 기준을 추가하기도 한다. — *The Art of Building Verifiers for Computer Use Agents* (Rosset 외, Microsoft Research, 2026), `wiki/sources/building-verifiers-for-computer-use-agents-rosset-2026.md`, 원문 `sources/building-verifiers-for-computer-use-agents-rosset-2026.md` §3.1, https://arxiv.org/abs/2604.06240 — **강**
- **요청에서 나온 기준은 채점 전에 만든다(NorthCUA).** 과제 충족 루브릭은 요청과 명시된 수락 조건을 "하나씩 확인할 수 있는 질문"으로 바꾼 것이다. 내보내기 과제라면 내용, 저장 위치, 형식을 따로 묻는다. 요청이 명시한 절차도 수락 조건에 넣는다. 위 Rosset 2026을 설계 근거로 인용한다. — *NorthCUA Technical Report* (Zhang 외 2026, arXiv:2611.02102), `wiki/sources/northcua-technical-report-zhang-2026.md`, 원문 `sources/northcua-technical-report-zhang-2026.md` §3.3.2 — **강**
- **루브릭 생성기에게서 정답을 숨긴다(Falck).** 짧은 메타 프롬프트로 Claude Opus 4.7이 과제별 루브릭을 쓴다. 정답 그림은 루브릭 생성기에게 보여 주지 않아서 축 범위나 서식이 아니라 논문의 주장이 기준이 된다. 학습 중인 에이전트에게는 루브릭을 숨겨 기준을 노리지 못하게 한다. 차원은 시각적 충실도, 주장 재현, 구현 충실도, 실험 깊이, 과학적 무결성 다섯 가지다. — *Training AI Scientists to Replicate Research* (Falck 외 2026, arXiv:2608.13331), `wiki/sources/training-ai-scientists-replicate-research-falck-2026.md` — **강**
- **과제와 루브릭을 함께 합성한다(Agent World).** LLM이 과제 설명과 함께 JSON 정답과 구조화된 루브릭을 만들고, 루브릭 조건부 판정기가 기준 r_j마다 따로 충족 여부를 판정해 지시함수로 합산한다. 부록의 기준 예시는 "반품 품목은 배송 완료된 주문에 속해야 한다", "필수 JSON 필드와 값 형식이 맞아야 한다"처럼 관찰 가능한 조건문이다. — *Agent World* (Dong 외 2026, arXiv:2604.18292), 원문 `sources/agent-world-real-world-environment-synthesis-dong-2026.md` — **강**(원문)
- **출판된 논문에서 기준을 뽑고 전문가가 다듬는다(IdeaAnchor).** 동기, 방법, 전체 아이디어 각각에 확인 가능한 기준을 두고 기준 충족률(CSR)로 잰다. 한계도 적혀 있다. 이 방식은 실제로 출판된 아이디어를 재구성했는지를 보상할 뿐, 더 새롭거나 나은 아이디어를 보상하지 않는다. — `wiki/sources/ideaanchor-literature-to-research-ideas-chen-2026.md` (2026) — **강**
- **과제 작성자가 루브릭을 직접 쓴다(LifEval).** 과제를 실제로 해 본 전문가가 자기 과제의 루브릭을 쓰고, 사람 3단계 검토와 모델 루프가 실패를 "루브릭 / 프롬프트·맥락 / 환경 / 모델"로 분류해 수정안을 낸다. 루브릭 자체가 실패 원인 범주로 관리된다. — *LifEval* (Yang 외 2026, arXiv:2611.06687), `wiki/sources/lifeval-personalized-agentic-consumer-tasks-yang-2026.md` — **강**
- **루브릭 발견(rubric discovery) 계열 이름만 있다.** EvalAgents, ARJudge, OnlineRubrics가 "계획" 범주의 루브릭 발견 방법으로, 자기진화형 판정기는 루브릭을 즉석에서 쓴다고 분류만 한다. — *A Survey on Agent-as-a-Judge* (You 외 2026, arXiv:2601.05111), `wiki/sources/agent-as-a-judge-survey-you-2026.md` — **약**(방법 이름만)
- **참고문헌에만 있는 루브릭 생성 연구.** "RL with rubric anchors", "DR Tulu: evolving rubrics", "self-evolving rubrics"(Agent World 참고문헌), "Rethinking rubric generation for improving LLM judge"(Verification Horizon 참고문헌). 본문 설명은 없다. — **약**
- EvalGen, TICK, CheckEval, Prometheus/FLASK의 원 논문 요약은 위키에 **없음**.

### 1-2. 분해: 원자 주장, 체크리스트, 구조화 루브릭
- **원자 주장 분해 자체는 쉽다.** PROBE에서 출력을 원자 주장으로 쪼개는 단계의 재현율은 최신 LLM 전반에서 95% 이상이었다. 병목은 그 다음 단계인 증거 찾기(전부 찾기 약 63–70%)와 증거 판단(Claude-Sonnet-4.5 69.8%)이었다. 분해 기준을 잘 만들어도 각 항목을 판정하는 단계가 약하면 소용이 적다는 뜻이다. — *PROBE*, `wiki/sources/probe-process-benchmark-hallucination-detection-2026.md`, `wiki/queries/describe-probe-in-depth.md` (2026) — **강**
- **형식과 무관한 사실 단위 채점(Adobe).** 응답과 정답을 둘 다 원자 주장으로 쪼개고, 정답은 질문이 묻는 것만 남긴 뒤 precision(낮으면 환각), recall(낮으면 누락), 정확도를 잰다. 범위, 어조, 간결성은 별도 루브릭으로 채점한다. — Tamhane 외 2026(arXiv:2609.16487), `wiki/sources/skill-based-agentic-evaluation-real-time-data-science-tamhane-2026.md` — **강**
- **정밀도만 보는 분해는 누락을 못 본다(GAMUT).** FActScore·VeriScore 계열은 "말한 것이 참인가"만 본다. GAMUT 결과에서 가장 큰 실패는 오류가 아니라 누락이었다(강한 모델도 missing이 25% 넘음). 질문당 이진 체크 평균 15.2개, 중요도별로 Answer-Critical 5.9 / Valuable 5.8 / Context 3.5개다. 가중치는 0.6/0.3/0.1로 전역 고정해 사소한 체크가 많아도 핵심 체크를 덮지 못하게 했다. — `wiki/sources/gamut-two-level-meta-rubrics-chen-2026.md` (Meta, arXiv:2607.19322, 2026) — **강**
  - 🎯 (추론) 에이전트 판정에 옮기면 "말한 것이 맞는가(precision)"와 "해야 할 것을 했는가(recall/coverage)"를 별개 기준으로 둔다.
- **분해하면 정보가 사라진다는 실무 경고.** 전문가는 품질을 종합적으로 판단하므로 검증 가능한 차원으로 쪼개면 불가피하게 정보가 손실된다고 AlphaEval이 적는다. 같은 문단의 다른 과제로 "당연해서 명세에 빠진 암묵적 제약"을 든다. — *AlphaEval* (Lu 외 2026, arXiv:2604.12162), 원문 `sources/alphaeval-evaluating-agents-in-production-lu-2026.md` — **강**(원문)

### 1-3. 과제별 기준 vs 범용 기준
- 🎯 **과제별 루브릭 판정기와 범용 판정기를 직접 비교한 사례(Falck).** 기준선은 같은 모델에 모든 과제에서 같은 프롬프트를 쓴 판정기다. 결과는 2번 절의 수치 참고. 요지는 과제별 루브릭이 **판정 일관성은 크게 올리고, 사람과의 일치는 조금만 올렸다**는 것이다. — Falck 2026 — **강**
- **범용 내장 판정기의 한계.** MLflow 문서는 Groundedness나 Safety 같은 기본 판정기가 도메인 고유 데이터와 기준을 잘 이해하지 못한다고 쓰고, trace 수집 → 사람 피드백 → 오류 분석 → 실패 유형을 판정기로 → 사람과 정렬하는 순서를 권한다. — `wiki/sources/mlflow-genai-evaluation-docs.md` — **강**
- **필수 기준과 선택 기준을 나눈다(Netflix).** 기준을 must-have pass/fail 조건과 더 부드러운 문체·관련성 기준으로 나누고, must-have 기준마다 판정기를 하나씩(총 3개) 둔다. 구체적인 기준 내용은 기밀로 공개하지 않았다. — Kong 외 2026(arXiv:2608.18300), `wiki/sources/lifecycle-of-llm-as-a-judge-recommendation-explanations-kong-2026.md` — **강**
- **좋은 기준의 기준은 과제 맥락에 따라 달라진다.** 연구 에이전트에서 "포괄적", "출처가 충분", 심지어 "정확"이 무엇인지는 시장 조사, 인수 실사, 과학 보고서마다 다르다. — *Demystifying evals for AI agents* (Anthropic 2026), `sources/demystifying-evals-for-ai-agents-anthropic-2026.md`, https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents — **강**

---

## 2. 기준 설계를 바꿨을 때 판정 품질이 얼마나 달라졌나 (측정값)

| 무엇을 바꿨나 | 결과 | 출처 | 강도 |
|---|---|---|---|
| 🎯 루브릭 설계 개선(비중첩, 독립, 조건부 기준, 생성/채점 분리) | 개발 중 Cohen's κ 향상분의 **약 절반**이 루브릭 설계에서 나왔다(저자는 "일화적"이라고 단서). 최종 κ 약 0.7, 사람끼리 일치 수준. 오탐률 30% 이상 → 1–8% | Rosset 2026 §3.1, Fig.1 | 강 |
| 유령 기준이 섞인 예전 루브릭 | 부록 예시에서 유령 기준 2개로 −4점, 3개로 −6점의 부당 감점 | Rosset 2026 부록 A.2 | 강(원문) |
| 자동 연구 에이전트가 루브릭·프롬프트를 설계 | 전문가 품질의 약 70%(κ 약 0.55에서 정체), 시간은 5% | Rosset 2026 | 강 |
| 🎯 과제별 루브릭 판정기 vs 범용 프롬프트 판정기 | 판정기 자기 일관성 Kendall τ 0.66 vs 0.46. 사람과의 일치 τ 0.19 vs 0.15(사람끼리 0.30). 논쟁 쌍에서 사람이 루브릭 판정기 편을 든 비율 63%, 유의하지 않음(p=0.109). 같은 잡음 수준에 범용 판정기는 표본 8회, 루브릭 판정기는 3회 필요 | Falck 2026 | 강 |
| 🎯 판정 규칙을 점점 자세히(v1→v4) 쓰다가 과하게(v5) 씀 | BoN 정확도 57.9 → 67.4%, τ 0.379 → 0.473. 금지 명령 목록과 절차 가드레일을 더한 v5에서 BoN 59.6%로 하락. 저자 결론: 적당히 자세한 규칙은 약한 판정기를 돕지만 지나치게 규정하면 판정 품질이 떨어지고, 최적 세분도는 판정 모델의 지시 이행 능력에 달렸다 | *The Verification Horizon* (Qwen 2026, arXiv:2606.26300), 원문 `sources/verification-horizon.md` Table 6 | 강(원문) |
| 프론트엔드 과제를 체크리스트로 분해(과제당 평균 25.9항목, 6차원) | 사람 순위와 Spearman ρ 0.81–0.905, 판정 모델 간 τ ≥ 0.93. 프롬프트를 엄격하게 바꾸면 절대 점수는 내려가도 순위는 같았다. 사람 평가자끼리의 일치도 올라가고 "보기엔 화려하지만 기능은 틀린" 출력을 선호하는 경향이 줄었다고 서술. 단, 루브릭 없는 판정기와의 수치 비교는 표에 없음 | Verification Horizon §3.1, Table 4 | 강(원문) |
| 질문별 엄격 수락 루브릭을 큰 모델이 쓰고 작은 모델(Qwen-3.5-4B)이 적용 | 큰 판정기(Gemini-3.1-Pro)와 Pearson r 0.99 | `wiki/sources/language-models-can-control-their-own-attention-ho-2026.md` (2026) | 강 |
| 35개 원칙의 디자인 비평 루브릭(구체적 실수 표시) | 디자이너 순위와 r 0.94 | `wiki/sources/frontier-design-benchmark-contra-labs-2026.md` (2026) | 강 |
| 작성자 루브릭 + 백엔드 상태 diff를 보는 채점기 | 30개 표본에서 사람 83.6% vs 채점기 84.2%, r 0.864 | LifEval 2026 | 강 |
| 평평한 이진 체크로 판정(구조는 컴파일 단계에만) | 판정 모델 Gemini와 Claude의 순위 동일, 모델별 점수 차 1.8점 이내, 자기선호 0.3점 이내. 작은 오픈 판정기는 4–11점 후하지만 순서는 거의 유지 | GAMUT 2026 | 강 |
| 정답 기준을 코드로(실데이터에서 재계산) vs 자연어 정답 vs 정답 없음 | MCC 0.427 / 0.331 / −0.379, 사례당 토큰 약 24.6k / 29.2k / 약 70k. 기준을 명확히 하자 **비용도 줄었다** | Tamhane 2026 (이전 조사에 MCC만 있음) | 강 |
| 문서 구조 규칙 점수 vs LLM 문서 루브릭 vs 실제 효과 | 둘 사이 Spearman ρ 0.14, 정적 점수와 실제 실행 향상 사이 ρ −0.018. 정적 기준이 실행 결과를 예측하지 못함 | *Evaluating Skills, Not Just Agents* (NVIDIA ACES, arXiv:2608.20614), `wiki/sources/evaluating-skills-not-just-agents-kevin-2026.md` | 강 |
| 루브릭 제약을 LLM 판정기에 맡김(전체 판정의 86.8%) | 판정 모델을 바꾸자 일치율 62.1%, κ 0.163. 결정적 검사가 다룬 판정은 13.3%뿐 | *Harness-IF* (Huang 외 2026, arXiv:2608.11727), `wiki/sources/harness-if-instruction-following-across-instruction-surfaces-huang-2026.md` | 강 |
| 루브릭 기반 자동 채점기 vs 의사 | 자동 채점기끼리는 ρ 0.869로 일치하지만 의사 평가와는 9개 축 중 8개에서 불일치, 유의한 차이는 "위해 가능성" 하나 | Schmidgall 외 2026(arXiv:2608.26701), `wiki/sources/accelerating-scientific-research-gemini-real-world-schmidgall-2026.md` | 강 |

- 🎯 (추론) 공통된 교훈: 기준을 잘게 정의하면 **판정기끼리의 일관성**(τ, 순위 안정성)은 확실히 오른다. 반면 **사람과의 일치**가 오르는 폭은 작거나(Falck), 측정되지 않았거나(Qwen Table 4), 오히려 벌어진다(HealthBench 의사 평가). "일관적"과 "타당하다"를 따로 확인해야 한다.
- 편향 수치: 기준 설계로 위치·장황함 편향이 얼마나 줄었는지를 직접 잰 위키 근거는 **없음**. Verification Horizon이 루브릭이 "화려하지만 틀린" 출력 선호를 줄였다고 서술할 뿐 수치는 없다(**약**).

---

## 3. 업계 문서와 기술 보고서의 기준 목록

### 3-1. 에이전트·도구 호출·코딩 에이전트 기준 표

| 출처 | 기준 이름 | 기록된 정의(요약) | 강도 |
|---|---|---|---|
| **DeepEval** (`wiki/sources/deepeval-agent-evaluation-docs.md`, https://deepeval.com/docs/getting-started-agents) | Task Completion | trace에서 뽑은 과제와 결과의 정렬 점수, 참조 불필요 | 강 |
| | Tool Correctness | 호출한 도구와 `expected_tools`의 결정적 비교. 사용 가능한 도구 목록을 주면 LLM이 최적성도 보고 둘 중 낮은 값 | 강 |
| | Argument Correctness | 올바른 인자를 쓴 호출 / 전체 도구 호출 | 강 |
| | Step Efficiency | 과제 완료에 꼭 필요하지 않은 행동(중복, 재시도, 우회)을 감점 | 강 |
| | Plan Quality / Plan Adherence | 계획 자체가 좋은가 / 실행이 계획을 따랐는가. 계획을 못 뽑으면 기본 1점 통과(함정) | 강 |
| **MLflow (Databricks)** (`wiki/sources/mlflow-genai-evaluation-docs.md`) | ToolCallCorrectness / ToolCallEfficiency | 사용자 질의에 비춰 도구 호출과 인자가 맞는가 / 중복 없이 효율적인가. 참조 궤적 불필요 | 강 |
| | RetrievalRelevance, RetrievalGroundedness, RetrievalSufficiency | RAG 판정(trace 필요). 정의 문장은 위키에 없음 | 강(이름) |
| | RelevanceToQuery, Correctness, Completeness, Fluency, Safety, Guidelines 등 | 응답 품질 판정기 이름 목록 | 강(이름) |
| | 다중 턴: ConversationCompleteness, RoleAdherence, KnowledgeRetention, UserFrustration 등 | 세션 단위, 실험 기능 | 강(이름) |
| **LangChain** (`wiki/sources/langsmith-evaluation-docs.md`) | openevals 프롬프트: CORRECTNESS, HALLUCINATION, RAG_GROUNDEDNESS, RAG_RETRIEVAL_RELEVANCE, TASK_COMPLETION, TOOL_SELECTION, PLAN_ADHERENCE, TRAJECTORY_ACCURACY, USER_SATISFACTION, PROMPT_INJECTION, PII_LEAKAGE 등 | 이름만 기록. 궤적 매칭 모드는 이전 조사 | 강(이름) |
| **LangChain 체크리스트** (`wiki/sources/agent-evaluation-readiness-checklist-langchain-2026.md`) | Final response / Trajectory / State changes | 궤적은 "기대한 경로가 아니라 타당한 경로인가", 상태 변화는 말이 아니라 실제 일정·DB 행·코드 실행으로 확인 | 강 |
| **NVIDIA NeMo** (`wiki/sources/nvidia-nemo-agentic-metrics.md`, RAGAS 기반) | Tool Call Accuracy, Tool Calling(`function_name_accuracy`, `function_name_and_args_accuracy`) | 참조 도구 호출과 비교, 순서 무시, 판정기 불필요 | 강 |
| | Topic Adherence | 다중 턴에서 주제 유지(f1/precision/recall) | 강 |
| | Agent Goal Accuracy | 목표 달성 이진 0/1, 참조 유무 모두 가능 | 강 |
| | Answer Accuracy | 판정기 2개가 따로 0/0.5/1 채점 후 평균 | 강 |
| | Trajectory Evaluation | 적절한 도구를 올바른 순서로 골랐는가 | 강 |
| **NVIDIA ACES** (arXiv:2608.20614) | security, skill_execution, skill_efficiency, accuracy, goal_accuracy, behavior_check | 결정적 3개 + 판정 3개, 각 1/6. accuracy = 이진 기준 5개(맞는 스킬, 맞는 행동, 정답과 사실 일치, 과제를 실제로 다룸, 실행 가능한 답) | 강 |
| | 정적 스캔 가중치 | Correctness 0.35, Discoverability 0.25, Reliability 0.25, Efficiency 0.15 | 강 |
| **Anthropic** (Demystifying evals 2026) | 코딩: 결정적 테스트 + 코드 품질 LLM 루브릭 + 정적 분석 + 상태 확인 + 필수 도구 호출 | 원문 YAML 예시. 실무에선 단위 테스트 + 코드 품질 루브릭이 주력 | 강(원문) |
| | 대화: 공감, 해결 설명의 명확성, 도구 결과(fetch_policy)에 근거한 응답 | 자연어 assertion 3개 + 티켓·환불 상태 + 10턴 이내 | 강(원문) |
| | 연구: groundedness, coverage, source quality | 주장이 검색 출처로 뒷받침되는가 / 좋은 답이 담아야 할 핵심 사실 / 출처가 처음 검색된 것이 아니라 권위 있는가 | 강 |
| | 사례: Descript의 3차원 | 망가뜨리지 않기, 요청한 것 하기, 잘 하기 | 강(원문) |
| **IBM** (`wiki/sources/ibm-ai-agent-evaluation-tutorial.md`) | Correctness, Helpfulness, Coherence (+ 응답 시간, 비용) | 정확해도 해결책이나 다음 단계가 없으면 도움이 안 됨 / 다중 턴에서 처음부터 끝까지 말이 되는가 | 강 |
| **Microsoft Research** (Rosset 2026) | Process(루브릭 점수) / Outcome(이진) | 과정은 하위 목표별 실행 품질, 결과는 "합리적인 사용자가 끝났다고 볼까" | 강 |
| **Meta** (GAMUT) | Answer-Critical / Valuable / Context | 중요도 등급. 품질 기준은 완전성(누락) 중심 | 강 |
| **Qwen(Alibaba)** (Verification Horizon) | 프론트엔드 6차원: Functional 37.7%, Content 19.0%, Visual 13.3%, Layout 12.9%, UX 9.3%, Technical 7.2% | 과제당 평균 25.9항목 비중 | 강(원문) |
| | 코딩 에이전트 행동 6범주: Execution Error, Misunderstand, Omission, Overaction, Inefficiency, Communication | 범주당 하위 항목 6–9개, 0–4점. 예: "검증 주장의 정확성"(검증 안 하고 통과했다고 말하는가) | 강(원문) |
| **Langfuse** | 내장 지표 없음 | 손으로 쓴 판정 프롬프트. 기대값 키는 response_facts, trajectory, search_term | 강 |
| **Arize** | 이름만 언급(Phoenix/AX 프레임워크) | 기준 정의 없음 | 약 |
| **OpenAI** | HealthBench가 루브릭 데이터셋으로만 등장 | 기준 정의 없음 | 약 |
| **Google, Microsoft(제품 문서), Braintrust, Ragas 원문 정의** | — | — | 없음 |

- 🎯 (추론) 슬라이드용 압축: 업계 기준은 거의 다음 다섯 묶음으로 모인다. ① 결과/목표 달성(Task Completion, Goal Accuracy) ② 도구 선택과 인자(Tool Correctness, Argument Correctness) ③ 경로 효율(Step/ToolCall Efficiency) ④ 근거성(Groundedness, Hallucination) ⑤ 안전·정책(Safety, PII, Prompt Injection). 계획 품질(Plan Quality/Adherence)은 DeepEval에만 있다.
- faithfulness/groundedness의 **정식 정의 문장**(예: Ragas의 계산식)은 위키에 없다. 기록된 정의는 Anthropic의 "주장이 검색 출처로 뒷받침되는가"와 MCP-Bench(이전 조사)뿐이다.

---

## 4. 에이전트 전용 기준 분류 체계 (축)

| 분류 | 축 | 출처 | 강도 |
|---|---|---|---|
| 🎯 결과 vs 과정, 통제 가능 vs 불가 | Outcome(이진) / Process(루브릭). 실패를 에이전트 탓과 환경 탓(로그인 벽 등)으로 나눔 | Rosset 2026 | 강 |
| 🎯 승수형 결합 | 점수 = safety × (α·completion + β·robustness). 안전은 곱하는 관문이라 완료율로 만회할 수 없음. robustness는 오류 주입 후 회복한 도구 비율 | Claw-Eval (Ye 2026, arXiv:2604.06132), `wiki/sources/claw-eval-ye-2026.md` | 강 |
| 과제 충족 + 실행 평가 | 과제 충족(완전/부분/미해결) + 과정 품질, 효율, 부작용, 실패 진단, 판정 불확실성 | NorthCUA 2026 | 강(원문) |
| 보는 범위 3단계 | Final Response(무엇이) / Trajectory(어디서) / Single Step(왜) | Langfuse, LangSmith | 강 |
| trace 3차원 | 최종 응답 / 궤적 / 상태 변화 | LangChain 체크리스트 | 강 |
| 처리 단계 | 중간 단계(도구, 검색) → 최종 단계(목표, 주제, 답) → 전체 궤적 | NVIDIA NeMo | 강 |
| 지표 종류 | 정확성(정확, 도움, 일관) / 응답 시간 / 비용 | IBM | 강 |
| 부정 행동 6범주 | 실행 오류, 의도 오해, 누락, 과잉 행동, 비효율, 소통 | Verification Horizon 부록 J | 강(원문) |
| 그레이더 유형 | 코드 / 모델 / 사람, 그리고 outcome vs transcript | Anthropic 2026 | 강 |
| 요구사항 DAG | 계층적 요구사항 365개 + 선호 125개(부드러운 기준을 따로 판정) | Agent-as-a-Judge (Zhuge 2024, arXiv:2410.10934), `wiki/sources/agent-as-a-judge-zhuge-2024.md` | 강 |
| 스킬 기준 | 보안 / 스킬 실행(활성화, 스크립트, 순서, 오류 회복) / 효율(라우팅, 도구 효율) / 정확성 / 목표 / 행동 | ACES 2026 | 강 |

- 🎯 (추론) 강의용 5축 정리: **결과(상태로 확인) · 궤적(효율 신호로만) · 도구 사용(선택·인자) · 안전(곱하는 관문) · 효율(관측/이상 비율, 비용·지연)**. 근거는 위 표의 Anthropic, LangChain, Claw-Eval, Rosset, DeepEval를 합친 것이다.
- 궤적을 정답 기준으로 쓸지는 업계 의견이 갈린다(Anthropic은 결과 채점, Zhuge는 요구사항 단위 채점, LangChain은 궤적을 효율 지표로만). 위키 concept 페이지가 정리해 두었다. — `wiki/concepts/agent-evaluation.md` — **중**

---

## 5. 기준 문장을 안정적으로 쓰는 법과 그 근거

| 권고 | 근거 내용 | 증거 수준 | 출처 | 강도 |
|---|---|---|---|---|
| 🎯 모호한 말 대신 관찰 가능한 행동으로 | "도움이 됨" 대신 "사용자 질문에 직접 답하고 과제에 필요한 정보를 모두 준다" 식으로 쓴다 | 권고(사람 주석 가이드라인용, 측정 없음) | *Hitchhiker's Guide to Agentic AI* (Roitman 2026, arXiv:2606.24937) 14.2.3, `sources/hitchhikers-guide-to-agentic-ai-roitman-2026.md` | 강(원문) |
| 🎯 등급마다 예시 두 개 이상, 경계 사례 포함 | 위와 같은 절. 복잡한 과제엔 이진 질문 흐름도, "무엇은 보지 말 것"을 명시(예: 문체는 감점하지 말고 사실 정확성만) | 권고 | Roitman 2026 14.2.3 | 강(원문) |
| 모호한 루브릭은 판정을 흔든다 | Anthropic은 과제 모호성이 지표의 잡음이 된다고 쓰고, 같은 원리가 판정 기준에도 적용된다며 이렇게 요약한다: "vague rubrics produce inconsistent judgments". 채점기가 확인하는 모든 것은 과제 설명에서 분명해야 한다 | 권고 + CORE-Bench 사례(경직된 채점 등 수정 후 42→95%) | Anthropic 2026 | 강(원문) |
| 🎯 기준은 서로 겹치지 않고 독립적으로 | 겹치거나 종속된 기준은 잡음과 연쇄 감점을 만든다 | 측정(κ 향상분의 약 절반, 일화적) | Rosset 2026 | 강 |
| 과제에 없는 기준을 넣지 않는다 | 유령 기준이 분모를 키움. 루브릭은 궤적을 보기 전에 과제만으로 만든다 | 측정(부록 예시) | Rosset 2026 | 강 |
| 적용 조건을 기준에 적는다 | 조건부 기준은 조건 불충족 시 분모에서 제외 | 설계 근거 | Rosset 2026 | 강 |
| 🎯 "감점하지 말 것"과 "전형적인 증거"를 같이 적는다 | 각 범주에 행동 정의, 크게 감점하지 말아야 할 경우(검증 범위를 솔직히 밝히고 완료를 주장하지 않은 경우 등), 전형적 증거(검증 명령이 없는데 "검증 완료"라고 함 등), 0–4점 등급별 설명을 둔다 | 실제 판정 프롬프트(효과 수치는 이 부록에 없음) | Verification Horizon 부록 J | 강(원문) |
| 🎯 너무 자세하게 쓰지 않는다 | 금지 목록과 절차를 더한 v5가 v4보다 나빠짐(BoN 67.4 → 59.6%) | 측정 | Verification Horizon Table 6 | 강(원문) |
| 확인 가능한 주장으로, 척도 대신 | 1–5 척도 대신 확인 가능한 주장 목록 | 권고 | Lance Martin 2026 (이전 조사) | 강 |
| 경로가 아니라 결과를 묻는 문장으로 | "check_availability를 create_event 전에 불렀나?"가 아니라 "회의가 올바르게 잡혔나?" | 권고 | LangChain 체크리스트 | 강 |
| 체크 하나에 필요한 정보를 다 넣는다 | 유연 목록은 "다음 중 최소 2개 언급"처럼 선택지를 모두 나열한 독립 체크로 컴파일 | 설계(판정기 간 순위 동일이라는 간접 근거) | GAMUT | 강 |
| 판정 불가 선택지 | "Unknown" 반환 허용 | 권고 (이전 조사) | Anthropic | 강 |
| **부정문을 피하라** | 위키·원문에서 근거를 찾지 못함 | — | — | **없음** |

- (추론) 부록 J의 구조(정의 → 감점 예외 → 관찰 가능한 증거 → 등급 설명)는 Roitman의 사람 주석 가이드라인 권고와 같은 모양이다. 사람용 가이드라인 원칙이 판정 프롬프트에도 쓰인다는 정황이지만, 둘을 비교 측정한 근거는 없다.

---

## 6. 남은 빈 곳 (웹 검색 후보)

1. **EvalGen 원문**(Shankar 외, UIST 2024): criteria drift를 처음 기술하고 사람이 기준을 고르는 인터페이스. 위키엔 참고문헌 한 줄뿐.
2. **체크리스트 생성 연구 원문**: TICK, CheckEval, Lee 외 2024(재인용만 있음), RocketEval 등. 분해 전후 사람 일치도 수치가 필요.
3. **세분 기준 판정 모델**: Prometheus 1/2, FLASK의 기술별 기준 체계와 효과 수치. Prometheus는 이름만 등장.
4. **루브릭 보상 연구**: Rubrics as Rewards(RaR), OnlineRubrics, DR Tulu evolving rubrics, "Rethinking rubric generation"(참고문헌만).
5. **HealthBench와 PaperBench의 루브릭 설계**: 의사가 쓴 기준 수, 가중치, 계층 루브릭 트리. 위키엔 데이터셋 이름만.
6. **업계 문서 원문 정의**: OpenAI Evals/graders, Google Vertex AI Gen AI evaluation 지표, Microsoft Azure AI Foundry 에이전트 평가기, Arize Phoenix 템플릿, Braintrust autoevals, Ragas의 faithfulness·context precision 계산식, DeepEval의 RAG 지표 정의. 위키엔 하나도 없음.
7. **기준 문장 표현법의 실험 근거**: 부정문 회피, 예시 첨부 여부, 등급 설명(anchor) 유무에 따른 일치도 변화. 위키엔 권고만 있고 측정은 Verification Horizon의 과잉 명세 하나뿐.
8. **기준 설계와 편향**: 루브릭 유무에 따라 위치·장황함 편향이 얼마나 달라지는지 수치. 위키엔 없음.
9. **사람 일치도 기준의 타당성**: 일관성은 오르는데 사람과의 일치는 덜 오르는 문제(Falck, HealthBench)를 다룬 후속 연구.
10. **한국어 자료**: 기준 설계에 관한 한국어 문서는 위키에 없음(이전 조사와 같음).
