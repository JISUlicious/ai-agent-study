# LLM Judge 빈 곳 보강 조사: 로컬 위키와 원문 소스

- 날짜: 2026-12-08
- 방법: 로컬 위키(`wiki/`)와 원문 소스(`sources/`의 .md/.html 텍스트)를 grep하고 해당 대목을 직접 읽었다. 웹 검색·페치는 쓰지 않았고 프로젝트 파일은 수정하지 않았다. PDF는 같은 이름의 .md가 있는 경우 .md만 읽었다.
- 선행 조사(`llm-judge-practice-wiki-survey.md`)에 이미 있는 내용은 "(이전 조사)"로 표시하고 한 줄로만 적었다.
- 근거 강도: **강** = source-summary 페이지나 원문을 직접 읽음 / **중** = concept·entity 페이지에만 있음 / **약** = 지나가는 언급, 참고문헌 한 줄 / **없음**
- 인용은 원문 그대로이며 15단어 이하다. 추론으로 채운 부분은 "(추론)"으로 표시했다.
- 이번 조사에서 새로 확인한 점: 위키 요약에는 빠졌지만 **원문에만 있는** 판정 관련 내용이 꽤 있다. 대표적으로 Hitchhiker's Guide 14.7절, Zheng 2023 본문의 few-shot과 CoT 실험, MCP-Bench-Wiki 판정 프롬프트, AlphaEval의 "criteria drift", Verification Horizon의 few-shot ablation이 그렇다.

---

## 1. 추론 먼저 vs 판정 먼저

**결론: "추론→판정"과 "판정→추론"을 같은 조건에서 직접 비교한 실험은 없음.** 추론 먼저를 권하는 근거와, CoT 판정의 효과와 한계를 잰 실험은 있다.

- **CoT를 강제하면 위치 편향이 줄어든다는 권고.** 위치 편향 완화책 네 가지 가운데 하나로 "Chain-of-thought forcing"을 든다. 판정기가 "produce a detailed rationale before the verdict"하게 만들라는 것이다. 근거로 수치는 제시하지 않는다. 같은 장의 pointwise/pairwise 템플릿은 모두 `Reasoning:` 다음에 `Score:`/`Verdict:`가 온다. — *The Hitchhiker's Guide to Agentic AI* (Roitman 2026, arXiv:2606.24937), `sources/hitchhikers-guide-to-agentic-ai-roitman-2026.md` 14.7.1–14.7.2절 — **강** (원문. 위키 요약 `wiki/sources/hitchhikers-guide-to-agentic-ai-roitman-2026.md`에는 이 내용이 없음)
- **CoT 판정을 측정한 결과.** 수학 문제 10개에서 순서를 바꿔 20회 판정했을 때 틀린 답을 맞다고 한 실패가 기본 프롬프트 14/20, CoT 프롬프트 6/20, 참조 답안 제공(reference-guided) 3/20이었다. CoT 프롬프트는 "먼저 스스로 문제를 풀고 그다음 채점하라"는 형식이다. 한계도 적었다. 판정기가 "LLM makes exactly the same mistake as the given answers"하는 경우가 많았고, 그래서 독립적으로 푼 답을 참조 답안으로 넣는 방식을 제안했다. — *Judging LLM-as-a-Judge with MT-Bench* (Zheng 2023, arXiv:2306.05685), `sources/judging-llm-as-a-judge-zheng-2023.md` Table 4, 3.4절, Figure 15 — **강**
  - 🎯 슬라이드 예시: "수학 판정 실패율: 기본 14/20 → CoT 6/20 → 참조 답안 3/20 (Zheng 2023)"
  - 🎯 슬라이드 예시: "CoT를 시켜도 판정기는 채점 대상 답의 산술 오류를 그대로 베꼈다 (Zheng 2023 Fig.15)"
- **실제 판정 프롬프트의 출력 순서.** MCP-Bench-Wiki 정답 판정기의 JSON 필드 순서는 `extracted_answer` → `ground_truth` → `reasoning` → `score`다. 답을 뽑고, 정답과 맞대고, 이유를 쓴 뒤에 점수를 낸다. — *Learning Agent-Compatible Context Management* (Yi 2026, arXiv:2605.30785), `sources/learning-agent-compatible-context-management-yi-2026.md` Table 11 — **강** (원문의 프롬프트)
- **반대 방향 설계: 근거 없이 판정만 받는다.** Jev 판정기는 근거 문장 없이 레이블과 확률만 출력하고, 불확실한 건만 추론 모델로 넘긴다. 추론을 생략하는 대신 확률로 보정하는 방식이다. — `wiki/sources/jev-as-a-judge-accept-when-confident-li-2026.md`, `sources/jev-as-a-judge-accept-when-confident-li-2026.md` — **강**
- 지나가는 언급: 판정 프롬프트에 "briefly explain your reasoning before giving the final verdict"라고 쓴 예가 있다. — `sources/reward-free-self-evolution-via-world-knowledge-exploration-zhang-2026.md` (arXiv:2604.18131) — **약**
- (이전 조사) G-Eval의 CoT, LangSmith의 reasoning 권고, Langfuse의 Reasoning+Score few-shot 형식.
- (추론) 근거가 모두 "추론 먼저" 쪽이지만, 판정 먼저 형식과 비교한 수치는 없다. 강의에서는 "추론 먼저가 업계 관행이고 CoT가 수학 판정 오류를 절반 이하로 줄였다. 다만 CoT도 오답에 끌려간다"까지만 말하는 것이 안전하다.

---

## 2. Few-shot 예시 전략

- **few-shot 3개(A 우세, B 우세, 무승부)로 위치 일관성이 올라갔다.** GPT-4의 순서 교환 일관성이 65.0%에서 77.5%로 올랐다. 그러나 저자들은 "we are not sure whether the few-shot examples will introduce new biases"라고 쓰고, 프롬프트가 길어져 API 비용이 4배라는 이유로 기본값은 zero-shot으로 두었다. — Zheng 2023, `sources/judging-llm-as-a-judge-zheng-2023.md` 3.4절, Table 12 — **강**
- **예시 때문에 편향이 옮겨 간 사례.** 같은 few-shot이 GPT-3.5에서는 위치 편향을 없애지 못하고 "moves the position bias of GPT-3.5 from the first position to the second position"했다. few-shot GPT-4와 사람의 일치도도 zero-shot과 비슷했다. 일관성은 올랐어도 정확도는 그대로였다는 뜻이다. — Zheng 2023 부록 D.2 — **강**
  - 🎯 슬라이드 예시: "few-shot 3개: GPT-4 일관성 65%→77.5%, 사람 일치도는 그대로, 비용 4배, GPT-3.5는 편향이 1번 자리에서 2번 자리로 옮겨 감"
- **few-shot은 precision을 올리고 recall을 낮췄다.** Qwen 에이전트형 판정기 ablation(정밀도/재현율/F1) 결과다. `instruct_ut_align` 차원은 +Examples에서 73.47/76.60/75.00 → 78.72/78.72/78.72, 여기에 정답 패치까지 주면 75.93/87.23/81.19였다. `instruct_clear` 차원은 +Examples에서 precision이 100.00으로 오르고 recall이 92.21→85.71로 떨어졌다. 원문 요약은 "Few-shot demonstrations improve the precision"이다. — *The Verification Horizon* (Qwen Team 2026, arXiv:2606.26300), `sources/verification-horizon.md` Table 1 — **강** (위키 `wiki/sources/verification-horizon-qwen-2026.md`는 확인하지 않음)
  - 🎯 슬라이드 예시: "예시를 넣으면 판정기가 엄격해진다: precision 95.5→100, recall 92.2→85.7 (Qwen 2026)"
- **통과와 실패를 균형 있게.** 프롬프트를 고칠 때 "every new reason to fail is paired with a reason to pass"한다. 학습 분할은 실패를 충분히 보도록 약 70/30으로 재조정했다. — *AutoRefine* (Shahidi 2026, arXiv:2611.09291), `sources/autorefine-shahidi-2026.md` II-B, III-A절 — **강**
- **경계 사례를 따로 모은다.** Netflix 기준 세트(약 900건)는 실패가 약 54%로 거의 균형이고, 실제 트래픽 비율에 맞추지 않았다. 출처는 전문가가 만든 적대 예시, 사람이 평가한 LLM 합성 경계 사례, 실제 파이프라인 출력 세 가지다. — `wiki/sources/lifecycle-of-llm-as-a-judge-recommendation-explanations-kong-2026.md` (Kong 2026, arXiv:2608.18300) — **강** (Netflix 자체는 강의에서 이미 다룸)
- **양방향 사례와 클래스 불균형 회피.** 원문은 "Try to avoid class-imbalanced evals"라고 쓴다. — *Demystifying evals for AI agents* (Anthropic 2026), `sources/demystifying-evals-for-ai-agents-anthropic-2026.md` — **강**
- 지나가는 언급: few-shot 예시가 판정기 사이의 상관 구조를 바꿀 수 있다는 단서. — `sources/nine-judges-two-effective-votes-kohli-2026.md` — **약**
- (이전 조사) LangSmith가 사람이 고친 판정을 few-shot으로 자동 삽입하는 기능, 실패 transcript를 프롬프트에 붙이지 말라는 원칙.
- **몇 개가 최적인지 비교한 근거는 없음.** 숫자로 나온 것은 Zheng의 3개(결과 유형마다 1개)뿐이다.

---

## 3. 사람 레이블과 맞추는 절차

**TPR/TNR이라는 용어는 판정기 맥락에서 없음**(`true positive rate`는 모니터 논문 한 곳뿐). 같은 개념을 specificity/recall, fail recall, precision/recall로 쓴 구체적 절차는 있다.

- **AutoRefine의 분할과 루프.** 417건(PASS 353, FAIL 64)을 과제 단위로 train 127(약 70/30으로 재조정), val 85, test 85(실패 13)로 나눴다. val과 test는 자연 비율(약 85/15)을 유지했다. 학습 분할에서 Scott's π로 채점하고, 불일치 사례마다 LLM이 균형 잡힌 수정안을 낸다. 최종 프롬프트는 정제하지 않은 val로 고르고, 목표 일치도에 이르거나 불일치가 사라지거나 5회가 되면 멈춘다. 다수 클래스만 찍는 판정기는 π가 −0.08로 0 이하가 된다. 그래서 단순 일치율 대신 π를 쓴다. — `sources/autorefine-shahidi-2026.md` II-B, III-A — **강**
  - 🎯 슬라이드 예시: "항상 PASS라고 답하는 판정기: 일치율은 약 85%, Scott's π는 −0.08"
- **Netflix의 지표 가중치.** specificity(실패 재현율)에 가중치 3, pass recall 1, reasoning agreement 1을 준다. 나쁜 설명이 통과해 사용자에게 노출되는 비용이 좋은 설명을 버리는 비용보다 크기 때문이다. train/val/test 분할은 8개 시드로 섞어서 평가했다. — `wiki/sources/lifecycle-of-llm-as-a-judge-recommendation-explanations-kong-2026.md` — **강**
  - 🎯 슬라이드 예시: "TPR과 TNR을 같은 무게로 두지 마라. Netflix는 실패 재현율에 가중치 3을 줬다"
- **Minimum Viable Validation Protocol(5단계).** (1) κ나 α로 우연 일치를 보정해 보고하고, (2) AB+BA로 위치 편향을 재고, (3) 온도 0에서 3회 이상 돌려 재현성을 보고, (4) 성격이 다른 벤치마크 2개 이상에서 교차 검증하고, (5) 재현성이 0.95를 넘으면 위치 편향이 0.10 미만인지 확인한다. 원문은 "High stability with high bias is a failure mode, not a strength."라고 쓴다. — *Reliability without Validity* (Norman 2026, arXiv:2606.19544), `sources/reliability-without-validity-llm-as-a-judge-norman-2026.md` 5.3절 — **강** (원문. Norman의 κ 결과는 강의에서 다뤘지만 MVVP 절차는 이전 조사에 없음)
  - 🎯 슬라이드 예시: MVVP 5단계를 그대로 체크리스트 한 장으로.
- **합격선 예시.** 따로 떼어 둔 세트에서 "κ > 0.6이고 일치율 > 80%"면 믿을 만하다고 본다. 지표는 일치율, Cohen's κ, Spearman ρ, Kendall τ. — Hitchhiker's Guide 14.7.4, `sources/hitchhikers-guide-to-agentic-ai-roitman-2026.md` — **강** (교과서 권고이고 실험 근거는 없음)
- **레이블 규모 사례.** Netflix는 약 900건으로 시작해 매주 약 300건을 추가했다(강). AutoRefine은 train 125–127건(강). Adobe는 55건을 전문가 3명이 레이블했고 MCC로 평가했다(`wiki/sources/skill-based-agentic-evaluation-real-time-data-science-tamhane-2026.md`, 강). (이전 조사) Jev 100건, LangChain 20–50건, LangSmith 20건 이상, MLflow 10건 이상.
- **불일치를 고치는 루프의 변형.** Netflix RART는 레이블만 맞는 것이 아니라 "실패라고 판정한 이유"가 사람과 다르면 그것도 오류로 센다. 레이블만 보는 방식은 한 기준에서 specificity가 매 반복마다 무너졌다. — Kong 2026 — **강**
- (추론) 슬라이드용 절차: ① 30–100건을 통과/실패 균형으로 레이블 → ② train/dev/test 분할(dev는 손대지 않음) → ③ train에서 불일치를 분석해 통과·실패 사유를 짝으로 추가 → ④ dev에서 TPR과 TNR(또는 π)로 선택 → ⑤ test에서 한 번만 보고. 각 단계는 위 출처에서 왔지만, 하나의 표준 절차로 묶은 것은 추론이다.

---

## 4. MCP 도구 결과의 정확성 판정

**결론: "도구가 돌려준 값이 맞는가"를 판정하는 방법론은 여전히 없음.** "에이전트가 도구 결과에 근거했는가"와 "도구를 맞게 불렀는가"를 판정하는 사례는 원문에서 새로 찾았다.

- **MCP-Bench-Wiki 판정 루브릭.** MCP 도구를 쓰는 에이전트를 1–10점으로 채점한다. 차원은 Task fulfillment, **Grounding**("claims are perfectly grounded in tool outputs"의 비율), Tool appropriateness, **Parameter accuracy**, Dependency awareness, Efficiency(중복 호출 비율)다. 점수는 결함률(문제 수 / 전체 기회)을 점수 구간에 대응시켜 낸다. 지시문에는 "ignore narrative style, verbosity, or formatting polish"와, 과제가 요구하지 않은 형식으로 감점하지 말라는 규칙이 있다. — Yi 2026 (arXiv:2605.30785), `sources/learning-agent-compatible-context-management-yi-2026.md` Table 11 (MCP-Bench, Wang 2025를 따름) — **강** (원문 프롬프트)
  - 🎯 슬라이드 예시: "Grounding 9–10점 = 주장의 90–100%가 도구 출력에 근거" 같은 결함률 기반 루브릭 한 장
- **서버 쪽 감사 로그로 판정한다(Claw-Eval).** 증거 채널은 실행 trace, 서비스 측 audit log(실제로 받은 요청과 파라미터), 실행 후 환경 스냅샷 세 가지다. 결정적 검사는 "특정 API가 맞는 파라미터로 호출되었는가"와 "금지된 행동이 audit log에 있는가"를 본다. 전체 transcript와 채점 코드를 준 단일 LLM 판정기는 안전 위반 27건 중 12건(44%)을 놓쳤고, 원문 표현으로는 "rationalizes the agent's behavior"했다. mock 서비스 호출의 최대 60%에 429/500 오류를 주입하자 Pass^3가 최대 24pp 떨어졌다. — *Claw-Eval* (Ye 2026, arXiv:2604.06132), `wiki/sources/claw-eval-ye-2026.md`, `sources/claw-eval-ye-2026.md` 5.1절, 부록 E.2 — **강**
  - 🎯 슬라이드 예시: "transcript만 본 판정기는 안전 위반의 44%를 놓쳤다. audit log를 본 결정적 검사는 잡았다"
- **도구 관련 실패 유형 레이블.** 실패에 기여한 단계를 세 가지로 표시한다. 추론 중 환각, 잘못된 인자로 호출해 실패하거나 틀린 결과를 받음, 도구가 오류를 돌려줬는데 처리하지 못함. 같은 쿼리를 같은 실패 결과에도 반복하면 두 번째부터 실패로 센다. 사례도 있다. 검색 도구가 엉뚱한 논문을 돌려줬는데 에이전트가 이를 알아채고도 진행해 오답을 냈다. — *Tracing Agentic Failure from the Flow of Success* (Yeh 2026, arXiv:2607.12747), `sources/tracing-agentic-failure-flow-of-success-yeh-2026.md` — **강**
- **궤적 필터에서 "관측을 무시함"과 "불안정한 도구 실행"을 걸러낸다.** — *AREX* (BAAI 2026, arXiv:2607.21461), `sources/arex-recursive-self-improving-research-baai-2026.md` — **약** (데이터 필터 맥락)
- **인자를 과하게 지정하면 판정이 흔들린다.** 자연어 기준선은 맞는 API를 불렀지만 파라미터를 과하게 지정했다. 거기서 나온 사실이 판정기를 헷갈리게 해 precision이 떨어졌다. 정답을 코드로 두고 실데이터에서 매번 다시 계산하는 방식(ground-truth-as-code)이 도구 결과가 변하는 문제에 대한 대안이다. — Adobe, Tamhane 2026 (arXiv:2609.16487), `wiki/sources/skill-based-agentic-evaluation-real-time-data-science-tamhane-2026.md` — **강**
- (이전 조사) 승인 판정기는 도구 결과를 보지 않는다(Rakazo, 인젝션 방지). Langfuse의 MCP 에이전트 집합 비교.
- (추론) MCP 도구 판정은 두 층으로 나눌 수 있다. ① 도구 값 자체가 맞는지는 판정기가 아니라 서버 로그, mock, 정답 코드로 확인한다. ② 에이전트가 그 값을 제대로 썼는지는 LLM이 Grounding과 Parameter accuracy 루브릭으로 판정한다.

---

## 5. 판정기 실패 유형 종합

| 실패 유형 | 근거와 수치 | 완화책 | 출처 | 강도 |
|---|---|---|---|---|
| 위치 편향 | 순서를 바꿨을 때 GPT-4 일관성 65.0%, Claude-v1 23.8%(첫 답 선호 75%). 최대 10–15pp. 운영 중인 판정기 2개가 재현성 0.95 초과에도 편향 0.10 초과(consistency–bias paradox) | 양순서 판정 후 불일치는 무승부, 무작위 배치, few-shot(65→77.5%), CoT 강제, 다중 판정기 | Zheng 2023 Table 2, Hitchhiker 14.7.2, Norman 2026 | 강 |
| 장황함·길이 편향 | "repetitive list" 공격 실패율 Claude-v1 91.3%, GPT-3.5 91.3%, GPT-4 8.7%(2023). 반대로 2026년 판정기 21개는 모두 0.011 미만. 틀린 답이 더 공들여 쓰인 쌍에서 Jev −13.5점(이전 조사) | 불필요한 길이에 감점하라고 지시, 고정 길이로 잘라서 판정, "ignore … verbosity" 문구 | Zheng 2023 Table 3, Norman 2026, Hitchhiker, Yi 2026 프롬프트 | 강 |
| 자기선호(self-enhancement) | GPT-4는 자기 답을 약 10%, Claude-v1은 약 25% 더 이기게 판정했다. 단 저자들은 결론 내릴 수 없다고 함. GAMUT에서는 차이 0.3점 이내(이전 조사) | 다른 계열 판정기, 교차 판정 | Zheng 2023 3.3절, `wiki/sources/gamut-two-level-meta-rubrics-chen-2026.md` | 강 |
| 관대함(lenient) 쏠림 | 판정기와의 κ가 관대한 평가자와 0.780, 엄격한 평가자와 0.697. 저자들은 자기선호와 self-enhancement 탓으로 해석 | 엄격한 평가자 기준 보정(추론) | *AlphaEval* (Lu 2026, arXiv:2604.12162), `sources/alphaeval-evaluating-agents-in-production-lu-2026.md` Table 5 | 강 |
| 형식 끌림 | 프롬프트가 형식으로 감점하지 말라는 규칙을 명시한다. 형식에 끌리는 문제를 전제로 한 설계. 실측 수치는 없음 | 과제가 요구할 때만 형식으로 감점, 사실 단위로 쪼개 형식과 무관하게 채점 | Yi 2026 프롬프트, Tamhane 2026 | 중 (설계 근거만) |
| 프로토콜이 만드는 편향 | pointwise인지 pairwise인지에 따라 방해 요소가 있을 때 선호의 약 1/3이 뒤집혔다(Tripathi 2025 재인용) | 이진 체크리스트로 분해(Lee 2024 재인용) | *Always-on agents survey* (Ding 2026, arXiv:2606.30306), `sources/always-on-agents-survey-ding-2026.md` | 약 (재인용) |
| 오답에 끌려감 | 판정기가 풀 수 있는 수학 문제도 주어진 답에 끌려 틀렸고, CoT에서도 오류를 베꼈다 | 참조 답안을 먼저 독립적으로 생성(실패 14/20→3/20) | Zheng 2023 | 강 |
| 합리화 | 증거 없이 transcript만 보면 에이전트 행동을 합리화했다(안전 위반 44% 놓침) | audit log와 스냅샷, 결정적 규칙 | Claw-Eval 2026 | 강 |
| 자기 보고 오염, 마무리 말투 | (이전 조사) Zhu 13–43pp, Advani AUROC 0.65 이하, Arike EaE | 주장과 trace 분석을 분리 | 이전 조사 | 강 |
| 평평한 체크리스트의 관대함 | (이전 조사) Agent-as-a-Judge DAG 22–45% → 6.5–29% | 의존성 반영 | 이전 조사 | 강 |
| 공통 모드 실패 | 판정기 4개 평균이 최고 단일 판정기의 오류율 31%(27/87)를 그대로 재현했다. 판정기끼리 상관 0.67–0.98 | 패널 대신 검증 가능한 감사 | GAUGE (Bodhwani 2026, arXiv:2609.12191), `sources/gauge-when-not-to-trust-llm-as-a-judge-bodhwani-2026.md` 4.6절 | 강 |

> [!warning] 서로 어긋나는 근거
> 장황함 편향은 2023년(Zheng) 91.3%였지만 2026년 21개 판정기에서는 0.011 미만이었다(Norman). 강의에서는 "최신 판정기에서 크게 줄었지만 공들인 오답 쌍(Jev −13.5)에서는 남아 있다"로 정리하면 된다.

- 🎯 슬라이드 예시: "같은 목록을 바꿔 써서 앞에 붙이기만 했다: Claude-v1·GPT-3.5 91.3%가 긴 쪽 선택 (Zheng 2023)"
- 🎯 슬라이드 예시: "재현성 0.95 이상인데 위치 편향 0.10 이상: 안정적으로 틀리는 판정기 (Norman 2026)"

---

## 6. 사람 쪽 기준 드리프트와 재정렬 주기

- **Shankar 외 "Who Validates the Validators"(EvalGen).** 원문에는 AutoRefine의 참고문헌과 관련 연구 한 줄로만 나온다. "EvalGen aligns evaluators with user grades"라는 소개다. 논문 내용(사람이 출력을 보며 기준을 바꾸는 criteria drift)을 요약한 페이지나 원문은 **없음**. — `sources/autorefine-shahidi-2026.md` 관련 연구, 참고문헌 [14] — **약**
- **"Evaluation criteria drift"라는 용어가 실제로 쓰인 곳.** 실서비스 벤치마크를 만들면서 겪은 문제 여섯 가지 중 네 번째로 나온다. 파트너사들이 "revised quality standards as agent capabilities improved"했고 business 우선순위도 바뀌어서 루브릭을 계속 유지보수해야 했다. — AlphaEval (Lu 2026, arXiv:2604.12162), `sources/alphaeval-evaluating-agents-in-production-lu-2026.md` — **강** (원문만. 위키 요약에는 "standards evolve" 한 구절뿐)
  - 🎯 슬라이드 예시: "기준은 사람 쪽에서도 움직인다: 7개 회사가 에이전트가 나아질수록 품질 기준을 고쳤다 (AlphaEval)"
- **재정렬 주기.**
  - **달력이 아니라 트리거로 한다.** 싼 신호는 설정이 바뀔 때마다 돌리고, 비싼 검증 감사는 "verifiable audit on a trigger rather than a fixed calendar"로 한다. 트리거는 판정기나 시뮬레이터 교체, 후보군 변화, 우열이 비슷한 후보 집합이다. — GAUGE 2026, 원문 5절, 기여 목록 — **강**
  - **매주 표본 감사.** Netflix는 매주 약 300건을 사람이 검수(항목당 3명 이상, 다수결)하고, 평가자 간 불일치를 기준으로 한 드리프트 범위를 벗어나면 다시 조정한다. 재조정은 수동 검토 게이트와 롤백을 거친다. — Kong 2026 — **강** (강의에서 다룸)
  - **에이전트가 바뀌면 다시 보정한다.** (이전 조사) AutoRefine v2: 현재 diff에서 π 0.16→0.51, 예전 diff에서는 이전 판정기가 우세.
  - **주기적 사람 보정.** Descript는 수동 채점에서 "periodic human calibration"을 곁들인 LLM 채점기로 옮겨 갔다. 연구 에이전트의 루브릭은 "frequently calibrated against expert human judgment"해야 한다고 쓴다. — Anthropic 2026, `sources/demystifying-evals-for-ai-agents-anthropic-2026.md` — **강**
  - **보정은 다른 분포로 옮겨지지 않는다.** persona 재가중은 표본 안에서 ρ 0.71→0.80이었지만 leave-one-out에서는 0.68로 떨어졌다. — GAUGE — **강**
  - (이전 조사) PAC-Bayes: 생성기, 디코딩, 시스템 프롬프트가 바뀌면 다시 인증한다.
- (추론) 재정렬 시점 체크리스트: ① 판정 모델이나 프롬프트 변경, ② 평가 대상 에이전트나 도구 변경, ③ 사람 표본 감사에서 불일치가 기준 범위를 넘음, ④ 비즈니스 기준 변경(AlphaEval). 정기 표본 감사는 주 단위가 사례로 있다(Netflix).

---

## 7. Hamel Husain의 판정기 글과 eval FAQ

- *Creating a LLM-as-a-Judge That Drives Business Results*의 원문과 요약: **없음**.
- Hamel의 eval FAQ: **없음**.
- 간접 인용만 있다. LangChain 체크리스트가 Hamel을 인용해 오류 분석에 "60-80% of your eval effort"를 쓰라고 한다(`wiki/sources/agent-evaluation-readiness-checklist-langchain-2026.md`). LangSmith 문서 요약은 "look at your traces"를 인용한다(`wiki/sources/langsmith-evaluation-docs.md`). 두 페이지 모두 원문 파일이 없다(`sources: []`). — **약**
- `sources/`에서 "Hamel"로 걸리는 14건은 모두 저자 이름의 부분 문자열이고 관련 없다.

---

## 8. 한국어 자료

- **없음.** `sources/`와 `wiki/` 전체에서 "판정", "평가", "채점", "심판" 등 한국어 평가 용어는 0건이다. 한글이 있는 원문은 README의 언어 링크("한국어")나 HTML 메뉴뿐이다.
- 한국 기업이나 기관의 판정기, 평가 사례(Naver, Kakao, LG, Upstage, KMMLU, LogicKor 등): **없음**. Korean이 나오는 곳은 Qwen-Scope의 code-switching 실험(중국어, 러시아어, 한국어로 섞여 들어감 50% 감소) 하나이고 판정과는 관계없다. — **약**

---

## 9. 실제 도입 사례 (회사·팀)

| 회사/팀 | 무엇을 판정 | 판정기 구성 | 결과 | 출처 | 강도 |
|---|---|---|---|---|---|
| Meta(추정, 이전 조사 표기 기준) 사내 monorepo | 테스트 오라클 없는 에이전트 diff(리팩터링, 성능) 중 사람 리뷰로 보낼 것 | Claude Opus 4.8 에이전트형 판정기 2종(5개 가중 체크 루브릭, pass/fail). 워크플로 결과(테스트 통과, 머지·폐기)를 레이블로 씀. AutoRefine으로 자동 보정 | π 0.36→0.60, 실패 재현율 0.38→0.73, 현재 diff 머지 재현율 12/20→18/20 | AutoRefine 2026 | 강 |
| Netflix | 추천 설명문(주당 수십만 건)을 서빙 전에 게이트 | 필수 기준마다 판정기 1개(총 3개), `{label, reason}` 출력, RART 튜닝. 게이트 겸 비평가로 쓰고 재시도 K=3 | 5주 A/B: 성공 재생 세션 +0.3%, 새 콘텐츠 시청 +0.2%(p<0.05). meta-judge와 사람 일치 98.6% | Kong 2026 | 강 (강의에서 다룸) |
| Adobe | 실시간 데이터 과학 스킬(ML 목표 식별, 데이터셋 탐색) | 정답을 코드로 두고 실데이터에서 재계산. 사실 단위 precision/recall + 루브릭. Claude Sonnet 4.6 | 사람 PASS/FAIL 기준 MCC: 정답 없음 −0.379, 자연어 정답 0.331, 코드 정답 0.427 | Tamhane 2026 | 강 |
| Descript (Anthropic 사례) | 영상 편집 에이전트: 망가뜨리지 않았나, 요청대로 했나, 잘했나 | 수동 채점 → 제품팀이 정한 기준의 LLM 채점기 + 주기적 사람 보정. 품질 벤치마크와 회귀 테스트를 별도 suite로 | 수치 없음 | Anthropic 2026 | 강 |
| Bolt (Anthropic 사례) | 웹앱 생성 에이전트 | 3개월 만에 구축. 정적 분석 + 브라우저 에이전트 테스트 + 지시 이행 LLM 판정 | 수치 없음 | Anthropic 2026 | 강 |
| Anthropic Claude Code | 간결성, 파일 편집, 과잉 설계 | 좁은 eval부터 시작해 복잡한 행동으로 확장. 프로덕션 모니터링, A/B와 함께 운영 | 수치 없음 | Anthropic 2026 | 강 |
| AlphaEval 파트너 7개사 | 실업무 산출물(6개 직무 영역, 94과제) | LLM-as-a-Judge, 참조 지표, 형식 검증, 루브릭 혼합 | 전문가 2명과 판정기의 Fleiss κ 0.720. 판정기는 관대한 평가자와 더 일치 | AlphaEval 2026 | 강 |
| Salesforce Koa | 엔터프라이즈 도구 사용 에이전트 RL 보상 | Nemotron-3-Nano 판정기가 사용자 시뮬레이터와 도구 에뮬레이터를 겸함 | 학습용 판정기를 사람과 검증하지 않았다고 위키가 지적 | `wiki/sources/salesforce-koa-enterprise-agentic-tool-use-salesforce-2026.md` (arXiv:2609.15066) | 강 (반면교사) |
| Qwen(Alibaba) | SWE 학습 과제의 품질(지시 명확성, 테스트 정합성) | MiniSWEAgent 기반 에이전트형 판정기, 3–5표 다수결, 예시와 정답 패치 | ut_align F1 75.0→81.2. 필터링한 데이터로 RL했을 때 SWE-bench Multilingual/Pro 향상 | Verification Horizon 2026 | 강 |

- 🎯 슬라이드 예시: "Adobe: 에이전트가 자기 체크리스트로 자기를 채점하자 사람과 MCC −0.379(역상관)"
- 🎯 슬라이드 예시: "Netflix: 판정기 게이트를 통과한 설명만 서빙하자 성공 재생 세션 +0.3%(수천만 명 A/B)"

---

## 10. 여러 출처가 공통으로 권하는 원칙

| 원칙 | 출처 (2개 이상) |
|---|---|
| 결정적으로 확인할 수 있으면 코드로 하고, LLM은 열린 기준에만 쓴다 | Anthropic Demystifying, LangChain 체크리스트, Claw-Eval, NVIDIA ACES(이전 조사), Adobe Tamhane |
| 판정은 에이전트의 말이 아니라 증거(상태, 로그, 스냅샷)로 한다 | Claw-Eval, GAUGE("evidence access, not model capability"), Zhu 자기보고 누설, Hans 2026, LangChain(이전 조사) |
| 1–5 척도보다 이진 또는 확인 가능한 항목 | LangChain, Lance Martin, Netflix(must-have pass/fail), Always-on survey(Lee 2024 재인용), Claw-Eval rubric item |
| 우연 보정 일치도(κ, π, MCC)를 쓴다. 단순 일치율은 쓰지 않는다 | Norman MVVP, AutoRefine(π), Hitchhiker(κ>0.6), Adobe(MCC), Rosset(κ, 이전 조사) |
| 쌍비교는 두 순서로 하거나 무작위 순서로 한다 | Zheng 2023, Hitchhiker, Norman MVVP, Taste-Bench, Lance Martin(이전 조사) |
| 사람 레이블로 보정하고 바뀌면 다시 보정한다 | Anthropic(Descript, 연구 에이전트), Netflix(매주), AutoRefine, GAUGE(트리거), PAC-Bayes(이전 조사), AlphaEval |
| 통과·실패를 균형 있게, 양방향으로 | Anthropic("avoid class-imbalanced"), AutoRefine(70/30, 사유 짝), Netflix(실패 약 54%) |
| 추론을 쓴 다음 판정한다 | Hitchhiker, Zheng CoT, MCP-Bench 프롬프트, G-Eval/DeepEval·LangSmith(이전 조사) |
| 참조 답안이나 정답을 주면 정확해진다 | Zheng(reference-guided), Hitchhiker, Verification Horizon(GT patch), Adobe(정답 코드) |
| 평가 대상과 판정기를 분리한다(자기 채점 금지) | Lance Martin, IBM 주석, ScientistTwo(이전 조사), Adobe(한계로 명시), AlphaEval(자기선호 해석) |
| 판정 불가(Unknown, abstain)를 허용한다 | Anthropic, AutoRefine 교사 모델, Rehearse strict consensus(이전 조사) |
| 장황함과 형식에 끌리지 말라고 명시한다 | Hitchhiker, MCP-Bench 프롬프트, Adobe(형식 무관 채점) |

---

## 11. 효과가 측정된 기법

형식: 기법, 비교 기준, 수치, 출처. "(이전 조사)"는 이미 정리된 것을 한 줄로 다시 적은 것이다.

- 🎯 **참조 답안 제공(reference-guided)**: 기본 프롬프트 대비 수학 판정 실패 14/20 → 3/20 — Zheng 2023
- 🎯 **CoT 판정**: 기본 대비 14/20 → 6/20 — Zheng 2023
- 🎯 **few-shot 3개**: zero-shot 대비 GPT-4 위치 일관성 65.0% → 77.5%, 사람 일치도는 같고 비용 4배 — Zheng 2023
- **few-shot 예시**: 예시 없음 대비 ut_align precision 73.5 → 78.7. 정답 패치까지 주면 F1 75.0 → 81.2 — Qwen Verification Horizon 2026
- 🎯 **불일치 기반 프롬프트 자동 보정(AutoRefine)**: 보정 전 대비 π 0.36 → 0.60, 실패 재현율 0.38 → 0.73. 임계값 조정만으로는 0.33(테스트셋에서 고른 최적 임계값도 0.42) — AutoRefine 2026
- **보류하는 교사 모델**: 25% 레이블 잡음 주입 후 24.9% → 20.4% — AutoRefine 2026
- 🎯 **정답을 코드로 두기**: 자연어 정답 대비 MCC 0.331 → 0.427, 토큰 29.2k → 24.6k. 정답 없음은 −0.379 — Adobe 2026
- 🎯 **audit log와 스냅샷을 쓰는 혼합 채점**: transcript만 본 판정기는 안전 위반 44%, 견고성 문제 13%를 놓쳤다 — Claw-Eval 2026
- **이유까지 맞추는 루브릭 튜닝(RART)**: 레이블만 보는 반성 방식 대비 specificity가 유의하게 올랐다(수치는 그림뿐). 한 기준에서는 레이블만 보는 방식이 매 반복 무너졌다. meta-judge와 사람 일치 98.6% — Netflix 2026
- **persona 재가중(실패 사례)**: 표본 안 ρ 0.71 → 0.80, leave-one-out 0.68. 표본 밖으로 옮겨지지 않음 — GAUGE 2026
- **판정기 4개 평균(실패 사례)**: 최고 단일 판정기와 같은 오류 31%(27/87) — GAUGE 2026
- (이전 조사) 자기 보고 숨기기: 위험한 오보고 재현율 +13–43pp — Zhu 2026
- (이전 조사) 발췌와 평가 컨텍스트 분리(EaE): 1% FPR에서 +16.8pp — Arike 2026
- (이전 조사) 점수 로짓 기댓값: 이산 판정 대비 +16.6점 — Kwok 2026
- (이전 조사) CUA 검증기 설계: 오탐률 30% 이상 → 1–8% — Rosset 2026
- (이전 조사) diff 대신 전체 파일 제공: ρ 0.40 → 0.68. 순서 교환은 거의 효과 없음 — Fu 2026
- (이전 조사) 싼 판정기에서 비싼 판정기로 cascade: GPT-6보다 높은 정확도를 비용 41.4%로 — Jev 2026
- (이전 조사) 의존성 DAG 요구사항: 충족률 22–45% → 6.5–29%(평평한 체크리스트가 후하다는 측정) — Zhuge 2024
- (이전 조사) 증거 기반 검증 프로토콜: 선택만 했을 때 +4.1–4.4점, 다수결과 토너먼트보다 10개 셀 모두 우세 — VeriHarness 2026

---

## 남은 빈 곳 (웹 검색 여부 판단용)

1. **추론 먼저 vs 판정 먼저의 직접 비교 실험**: 없음. 권고와 CoT 효과(Zheng)뿐이다. → 웹 검색 가치 높음.
2. **few-shot 개수와 선택 전략 비교**: Zheng(3개)과 Qwen ablation뿐이고 개수별 곡선은 없다. → 웹 검색 가치 중간.
3. **TPR/TNR을 쓰는 표준 절차(Hamel·Shankar 계열)**: 용어 자체가 없다. specificity/recall과 π로 대신 설명할 수는 있다. → Hamel 글을 인용하려면 웹 필요.
4. **Shankar 외 "Who Validates the Validators"의 내용(criteria drift의 원래 정의, 실험)**: 참고문헌 한 줄뿐이다. → 웹 필요.
5. **Hamel Husain 판정기 글과 eval FAQ**: 없음. → 웹 필요.
6. **MCP 도구가 돌려준 값 자체의 정확성 판정**: 없음. 근거성과 인자 정확성 판정, audit log 사례만 있다. → 웹 검색 가치 중간(MCP-Bench, MCP-Universe 원문).
7. **형식 끌림(format bias)의 실측 수치**: 프롬프트 설계 근거만 있다. → 필요하면 웹.
8. **한국어 자료(LLM-as-a-Judge 번역어, 한국 기업 사례)**: 없음. → 웹 필요.
9. 자기선호를 통제 실험으로 잰 근거: Zheng도 결론을 유보했고 GAMUT은 차이가 없었다. Panickssery 2024 원문은 위키에 없다. → 필요하면 웹.
