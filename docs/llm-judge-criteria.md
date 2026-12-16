# LLM Judge 평가 기준(criteria) 설계

- 목적: 강의 "AI Agent 관찰과 평가" 14쪽 "LLM Judge 구성"에서 **무엇을 기준으로 채점하나**를 보충한다. 판정 모델을 만드는 법은 [llm-judge-practice.md](llm-judge-practice.md), 사례와 효과가 측정된 기법은 [llm-judge-evidence.md](llm-judge-evidence.md)에 있다. 기준 자체는 주제가 달라서 따로 둔다.
- 방법: ai-wiki 요청 43(2026-12-08). 위키 요약과 원문 소스를 찾았고 웹은 쓰지 않았다. 원 답변: [sources/ai-wiki-req43-llm-judge-criteria.md](sources/ai-wiki-req43-llm-judge-criteria.md).
- 근거 강도: **강**(원문이나 요약 페이지를 직접 읽음), **중**, **약**. 🎯는 슬라이드에 쓸 만한 것, (추론)은 출처를 합쳐 정리한 것이다.

## 1. 기준을 만드는 법

- 🎯 **Microsoft CUA verifier의 다섯 규칙**(Rosset 2026, 강)
  1. 과제에 없는 기준(phantom criteria)을 넣지 않는다. LLM이 만든 루브릭은 요구하지 않은 조건을 끼워 넣어 제대로 끝낸 에이전트를 감점한다.
  2. 기준끼리 독립으로 둔다. 겹치거나 종속되면 실수 하나가 여러 기준에서 감점된다.
  3. 루브릭은 궤적을 보기 전에 과제 설명만으로 만든다. 한 번에 만들고 채점하면 에이전트 행동에 맞춘 기준이 생긴다.
  4. 증거를 넣은 판정과 뺀 판정을 두 번 해서 환각을 찾는다.
  5. 조건에 따라 적용이 갈리는 기준은 조건부로 표시하고, 조건이 안 맞으면 분모에서 뺀다.
- **요청을 확인 질문으로 바꾼다**(NorthCUA, 강): 요청과 수락 조건을 하나씩 확인할 수 있는 질문으로 쪼갠다. 내보내기 과제라면 내용, 저장 위치, 형식을 따로 묻는다.
- **루브릭 작성자에게 정답을 숨긴다**(Falck, 강): 정답을 보면 서식 같은 겉모습이 기준이 된다. 학습 중인 에이전트에게는 루브릭을 숨겨 기준을 노리지 못하게 한다.
- **과제를 해 본 사람이 루브릭을 쓴다**(LifEval, 강): 실패를 루브릭 / 프롬프트·맥락 / 환경 / 모델로 나눠, 루브릭 자체도 실패 원인으로 관리한다.
- **기본 판정기만으로는 부족하다**(MLflow, 강): Groundedness, Safety 같은 내장 판정기는 도메인 기준을 모른다. trace → 사람 피드백 → 오류 분석 → 실패 유형별 판정 → 사람과 정렬 순서로 기준을 만든다.
- **필수 기준과 선택 기준을 나눈다**(Netflix, 강): 필수는 pass/fail로, 문체·관련성은 따로.
- **좋은 기준은 맥락마다 다르다**(Anthropic, 강): "포괄적", "정확"의 뜻이 시장 조사와 과학 보고서에서 다르다.

## 2. 분해: 원자 주장과 체크리스트

- 출력을 원자 주장으로 쪼개는 일은 쉽다(재현율 95% 이상). 어려운 것은 그다음, 증거를 찾고 판단하는 단계다(PROBE, 강).
- 말한 것이 맞는지(precision)만 보면 누락을 못 본다. GAMUT에서 가장 큰 실패는 오류가 아니라 누락이었다(강한 모델도 25% 넘게 누락). 체크를 중요도로 나누고 가중치(0.6/0.3/0.1)를 고정해 사소한 체크가 핵심을 덮지 못하게 했다(Meta GAMUT, 강).
- 🎯 (추론) 에이전트 판정에 옮기면: "말한 것이 맞나"와 "해야 할 것을 했나"를 별개 기준으로 둔다.
- 분해하면 정보가 사라진다. 전문가는 종합적으로 판단하고, 당연해서 명세에 빠진 암묵적 제약도 있다(AlphaEval, 강).

## 3. 기준 설계가 판정 품질을 바꾼 측정 결과

| 무엇을 바꿨나 | 결과 | 출처 |
|---|---|---|
| 🎯 루브릭 설계 개선(독립, 조건부, 생성·채점 분리) | κ 향상분의 약 절반이 루브릭 설계에서 나옴(저자는 일화적이라고 단서). 오탐률 30% 이상 → 1~8% | Rosset 2026 |
| 🎯 과제별 루브릭 vs 범용 프롬프트 | 판정 자기 일관성 τ 0.66 vs 0.46. 사람과의 일치는 0.19 vs 0.15로 조금만 오름 | Falck 2026 |
| 🎯 판정 규칙을 점점 자세히(v1→v4), 과하게(v5) | 정확도 57.9% → 67.4%, 과하게 쓴 v5는 59.6%로 하락. 최적 세분도는 판정 모델의 지시 이행 능력에 달림 | Qwen 2026 |
| 프론트엔드 과제를 체크리스트로(평균 25.9항목) | 사람 순위와 ρ 0.81~0.905. 엄격한 프롬프트로 바꿔도 순위는 같음 | Qwen 2026 |
| 큰 모델이 쓴 엄격한 루브릭을 작은 모델이 적용 | 큰 판정 모델과 r 0.99 | Ho 2026 |
| 정답 기준을 코드로 | MCC 0.427(자연어 0.331, 정답 없음 −0.379). 토큰도 약 70k → 24.6k | Adobe 2026 |
| 문서만 보는 루브릭 점수 vs 실제 효과 | ρ ≈ 0. 정적 기준이 실행 결과를 예측하지 못함 | NVIDIA ACES 2026 |
| 루브릭 제약 대부분을 LLM에 맡김 | 판정 모델을 바꾸자 일치율 62.1%, κ 0.163 | Harness-IF 2026 |
| 루브릭 자동 채점 vs 의사 | 채점기끼리는 ρ 0.869로 일치, 의사와는 9개 축 중 8개에서 불일치 | Schmidgall 2026 |

🎯 (추론) 공통된 교훈: 기준을 잘게 정의하면 **판정끼리의 일관성**은 확실히 오른다. **사람과의 일치**는 조금 오르거나 측정되지 않았거나 오히려 어긋난다. "일관적"과 "타당하다"를 따로 확인해야 한다. 너무 자세히 쓰면 다시 나빠진다.

## 4. 업계 기준 목록

| 출처 | 에이전트·도구 기준 |
|---|---|
| DeepEval | Task Completion, Tool Correctness, Argument Correctness, Step Efficiency, Plan Quality / Plan Adherence(계획을 못 뽑으면 기본 1점 통과하는 함정) |
| MLflow(Databricks) | ToolCallCorrectness, ToolCallEfficiency, Retrieval 3종, Correctness, Completeness, Safety, Guidelines, 다중 턴 판정 |
| LangChain | openevals: CORRECTNESS, HALLUCINATION, TASK_COMPLETION, TOOL_SELECTION, PLAN_ADHERENCE, TRAJECTORY_ACCURACY, PROMPT_INJECTION 등. 체크리스트: 최종 응답 / 궤적 / 상태 변화 |
| NVIDIA NeMo | Tool Call Accuracy, Topic Adherence, Agent Goal Accuracy(이진), Answer Accuracy, Trajectory Evaluation |
| NVIDIA ACES(skill) | security, skill_execution, skill_efficiency, accuracy, goal_accuracy, behavior_check |
| Anthropic | 코딩: 테스트 + 코드 품질 루브릭 + 정적 분석 + 상태 확인 + 필수 도구 호출. 대화: 공감, 설명 명확성, 도구 결과에 근거. 연구: groundedness, coverage, source quality. Descript: 망가뜨리지 않기, 요청한 것 하기, 잘 하기 |
| IBM | Correctness, Helpfulness, Coherence, 응답 시간, 비용 |
| Microsoft Research | Process(하위 목표별 루브릭) / Outcome(이진, "합리적인 사용자가 끝났다고 볼까") |
| Qwen | 코딩 에이전트 부정 행동 6범주: 실행 오류, 의도 오해, 누락, 과잉 행동, 비효율, 소통 |

- 🎯 (추론) 업계 기준은 다섯 묶음으로 모인다: ① 결과·목표 달성 ② 도구 선택·인자 ③ 경로 효율 ④ 근거성(groundedness, hallucination) ⑤ 안전·정책.
- OpenAI, Google Vertex, Azure Foundry, Braintrust, Arize의 기준 정의 원문은 위키에 없다. Ragas는 위키 요약에는 없지만 원문(Roitman 교재)에 계산식이 있다([answer-quality-dimensions.md](answer-quality-dimensions.md)).

## 5. 에이전트 기준의 축

- 결과 vs 과정, 에이전트 탓 vs 환경 탓(Rosset).
- 🎯 안전을 곱하는 관문으로: 점수 = 안전 × (완료 + 견고성). 완료율이 높아도 안전 위반은 만회할 수 없다(Claw-Eval).
- 최종 응답 / 궤적 / 상태 변화(LangChain), 최종 응답 / 궤적 / 한 단계(Langfuse, LangSmith).
- 궤적을 정답 기준으로 쓸지는 의견이 갈린다. Anthropic은 결과를 채점하고, LangChain은 궤적을 효율 신호로만 본다.
- 🎯 (추론) 강의용 5축: **결과(상태로 확인) · 궤적(효율 신호로만) · 도구 사용(선택·인자) · 안전(곱하는 관문) · 효율(비용·지연)**.

## 6. 기준 문장 쓰는 법

| 권고 | 근거 |
|---|---|
| 🎯 모호한 말 대신 관찰 가능한 행동으로 | Roitman 2026(사람 라벨러용 권고, 측정 없음). Anthropic: 모호한 루브릭은 판정을 흔든다 |
| 🎯 등급마다 예시 2개 이상, 경계 사례 포함. 무엇을 판정하지 않는지 명시 | Roitman 2026(권고) |
| 기준은 겹치지 않고 독립적으로, 과제에 없는 기준은 넣지 않음 | Rosset 2026(측정, 일화적) |
| 🎯 정의 / 감점하지 않을 경우 / 전형적 증거 / 등급 설명의 네 부분으로 | Qwen 부록 J의 실제 판정 프롬프트. 예: 검증 명령이 없는데 "검증 완료"라고 하면 감점, 검증 범위를 솔직히 밝히면 감점하지 않음 |
| 🎯 너무 자세히 쓰지 않는다 | Qwen v5(정확도 67.4% → 59.6%) |
| 경로가 아니라 결과를 묻는다: "check_availability를 먼저 불렀나?"가 아니라 "회의가 올바르게 잡혔나?" | LangChain(권고) |
| 체크 하나에 필요한 정보를 다 넣는다 | GAMUT |
| "부정문을 피하라" | 근거 없음 |

- (추론) Qwen 부록 J의 구조는 Roitman의 사람 라벨러 가이드라인과 모양이 같다. 사람용 가이드라인 원칙이 판정 프롬프트에도 쓰인다는 정황이지만 비교 측정은 없다.
- 15쪽 "보고–상태 정합성"과 연결: Qwen의 "검증 주장의 정확성" 기준이 거짓 성공을 기준 문장으로 쓴 예다.

## 7. 강의 반영 후보

- 14쪽에 기준 설계를 한 줄 더한다: "과제에서 기준을 먼저 쓴다(궤적을 보기 전에), 기준은 독립적으로, 관찰 가능한 행동으로, 감점하지 않을 경우도 적는다. 너무 자세히 쓰면 오히려 나빠진다."
- 7쪽 "채점 대상"에 업계 5묶음 또는 강의용 5축을 쓸 수 있다.
- 아직 Docs 기획안에는 반영하지 않았다(사용자 결정 대기).

## 8. 남은 공백(웹 검색 후보, 사용자 승인 후)

1. EvalGen 원문(Shankar 외, UIST 2024): criteria drift의 원래 정의
2. 체크리스트 생성 연구(TICK, CheckEval, RocketEval): 분해 전후 사람 일치도 수치
3. Prometheus·FLASK의 세분 기준 체계: 2026-12-10 원문 확인, [answer-quality-dimensions.md](answer-quality-dimensions.md) 8절
4. 루브릭 보상 연구(Rubrics as Rewards, OnlineRubrics 등)
5. HealthBench·PaperBench 루브릭 설계
6. OpenAI, Google Vertex, Azure Foundry, Arize Phoenix, Braintrust, Ragas의 기준 정의 원문
7. 기준 문장 표현법(부정문, 예시, 등급 설명)의 실험 근거
8. 기준 설계와 위치·장황함 편향의 관계
9. 일관성은 오르는데 사람 일치는 덜 오르는 문제의 후속 연구
10. 한국어 자료

## 변경 이력

- 2026-12-10: Prometheus·FLASK 원문 확인 결과로 공백 목록 갱신
- 2026-12-09: Ragas 정의가 원문에 있다는 요청 44의 정정 반영
- 2026-12-08: ai-wiki 요청 43의 결과로 처음 작성
