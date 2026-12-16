# 답변 품질 차원(환각·근거성·충실성·사실성·관련성·완전성·일관성·도움됨)을 평가 기준으로 나눈 연구: 위키 조사

- 날짜: 2026-12-09
- 용도: 강의 슬라이드 14 "LLM Judge 구성". 이번 질문은 **품질 차원을 개념적으로 어떻게 나누고 정의하는가**다.
- 방법: 로컬 위키(`wiki/`)를 grep하고 해당 페이지를 직접 읽었다. 위키 요약에 없는 주장은 원문(`sources/`, PDF는 같은 이름의 `.md`)에서 확인만 했다. 웹 검색·페치는 하지 않았고 프로젝트 파일은 수정하지 않았다.
- 근거 강도: **강** = source-summary 페이지에 내용이 있음 / **강(원문)** = 위키 요약엔 없고 원문(`sources/`)에서 직접 확인 / **중** = concept·query 페이지에만 있음 / **약** = 이름만 있거나 참고문헌 한 줄 / **위키에 없음**
- 표기: 🎯 = 슬라이드 후보, (추론) = 내 해석. 원문 인용은 저작권 규칙에 맞춰 하나만 넣고 나머지는 한국어로 풀어 썼다.
- 앞선 조사 파일(같은 폴더): `llm-judge-practice-wiki-survey.md`(이하 practice), `llm-judge-gaps-wiki-survey.md`(gaps), `llm-judge-criteria-wiki-survey.md`(criteria), `agent-eval-observability-wiki-survey.md`(observability), `agent-in-use-observation-wiki-survey.md`. 이미 다룬 내용은 한 줄만 적고 파일을 가리켰다.

---

## 0. 앞선 조사에서 이미 다룬 항목 (한 줄씩)

- GAMUT: 정밀도만 보는 FActScore/VeriScore는 누락을 못 본다. meets/partial/missing/contradicts(−2) 판정, 중요도 가중 0.6/0.3/0.1 → criteria §1-2, §2
- Adobe(Tamhane): 원자 주장 precision(낮으면 환각)과 recall(낮으면 누락) 분리, 정답을 코드로 두면 MCC 0.427 / 자연어 정답 0.331 / 정답 없음 −0.379 → criteria §1-2, §2
- PROBE: 주장 분해 재현율 95% 이상, 증거 찾기가 병목(전부 찾기 63–70%), 증거 판단 69.8% → criteria §1-2
- Anthropic 연구 에이전트 3차원(groundedness, coverage, source quality), 대화 에이전트의 fetch_policy 도구 결과 근거성 → criteria §3-1
- 업계 판정기 이름 목록(MLflow RetrievalGroundedness/Sufficiency, RelevanceToQuery, Completeness / LangSmith HALLUCINATION, RAG_GROUNDEDNESS / NeMo RAGAS 기반 지표 / IBM Correctness·Helpfulness·Coherence) → criteria §3-1
- MCP-Bench 판정 루브릭의 Grounding 차원 → criteria §0
- 거짓 성공(false success), 자기 보고 누설(self-report leakage), 위험한 오보고, groundedness와 faithfulness의 위키 내 용법, 번역 권고 → practice §6
- Jev 판정기는 기준 답안이나 비교 쌍이 있으면 보정이 잘 되고, 참조 없는 산문에서는 찬스 수준인데 확신도가 높다 → practice §1-4
- 참조 기반 판정은 오프라인 전용이고, 온라인 모니터링에는 참조 없는 판정기를 쓴다 → practice §3, `wiki/concepts/llm-as-a-judge.md`
- 사내 데이터 에이전트 5차원(근거성·커버리지·출처 품질·분석 정확성·권한 준수), LLM은 근거성에만 쓴다 → practice §4, observability §3
- Schmidgall(HealthBench): 자동 채점기끼리는 ρ 0.869로 일치하지만 의사 평가와는 9개 축 중 8개에서 차이가 없음 → criteria §2
- Su 2026: 메모리 에이전트 성능은 쓰기 전략보다 검색 방식이 좌우 → observability §1.1
- 주의: criteria 조사에서는 "faithfulness/groundedness의 정식 정의 문장(Ragas 계산식 등)은 위키에 없다"고 적었다. **위키 페이지에는 없는 게 맞지만 원문에는 있다.** Roitman 원문에 RAGAS 계산식이 있다(아래 1-2).

---

## 1. 품질 차원 분류 체계

### 1-1. 환각 분류: 내재/외재, 사실성 vs 충실성

- 🎯 **"환각"이라는 말은 두 가지로 쓰인다(PROBE).** 하나는 사실이 아닌 내용, 즉 출력이 실제 세계 지식에 근거하지 않는 경우다. 다른 하나는 충실하지 않거나 일관되지 않은 내용, 즉 생성된 글이 주어진 입력을 따르지 않는 경우다. PROBE는 뒤쪽만 다룬다. 요약, QA, 스타일 변환처럼 주어진 글이나 참고 자료를 바탕으로 과제를 하는 RAG 설정이고, 원 자료가 뒷받침하지 않는 문장을 "unfaithful"로 본다. 위키 요약 페이지는 이 구분을 옮기지 않았고, 원문 §3 첫 문단에만 있다.
  - 출처: `wiki/sources/probe-process-benchmark-hallucination-detection-2026.md`(Findings of ACL 2026, arXiv ID 없음, https://aclanthology.org/2026.findings-acl.2099.pdf), 원문 `sources/probe-process-benchmark-hallucination-detection-2026.md` §3
  - 근거 강도: **강(원문)**
- 🎯 **내재·외재·충실성의 3분류(Roitman 교재).** 환각 분류를 세 줄로 정리한다. Intrinsic은 주어진 입력·컨텍스트와 **모순**되는 것이다(예: 요약이 원문과 반대로 말함). Extrinsic은 입력으로 **확인할 수 없고** 사실로도 틀린 주장이다. Faithfulness는 지시나 명시된 제약에서 벗어난 출력이다. 위키 요약 페이지에는 이 분류가 없다.
  - 출처: `wiki/sources/hitchhikers-guide-to-agentic-ai-roitman-2026.md`([arXiv:2606.24937](https://arxiv.org/abs/2606.24937)), 원문 `sources/hitchhikers-guide-to-agentic-ai-roitman-2026.md` §1.16.1
  - 근거 강도: **강(원문)**. 단 교재 요약 수준이고, 근거 논문 인용은 없다.
  - (추론) Roitman의 "faithfulness"는 지시 준수를 뜻하고, PROBE의 "unfaithful"은 원 자료가 뒷받침하지 않는다는 뜻이다. 같은 단어인데 가리키는 대상이 다르다(2-1 참고).
- 🎯 **"닫힌 영역 환각"과 "진실성"을 따로 쟀다(InstructGPT).** 요약이나 닫힌 영역 QA처럼 출력에 입력에 없는 정보가 들어가면 안 되는 과제에서 지어낸 정보 비율을 환각률로 쟀다. InstructGPT 21%, GPT-3 41%였다. 세계에 대한 진술이 참인지는 TruthfulQA로 따로 쟀다. 저자들은 정직성(honesty)을 생성 모델에서 어떻게 잴지 불분명하다고 쓴다. 모델의 "믿음"을 알 수 없으니, 대신 진실성(truthfulness)을 위 두 지표로 잰다고 밝힌다. 위키 요약은 "진실성이 좋아졌다"는 한 줄뿐이고, 정의와 수치는 원문에 있다.
  - 출처: `wiki/sources/instructgpt-ouyang-2022.md`([arXiv:2203.02155](https://arxiv.org/abs/2203.02155), NeurIPS 2022), 원문 `sources/ouyang-instructgpt-2022.md` §1, §3.6, §4.2
  - 근거 강도: **강(원문)**
- **위키 concept 페이지의 정의는 하나로 뭉쳐 있다.** `hallucination` 페이지는 환각을 "사실이 틀리거나 입력·학습 출처 어디에도 근거가 없는" 유창한 생성으로 정의한다. 사실성과 충실성을 한 정의에 같이 넣었다. `hallucination-detection` 페이지도 "사실상 근거 없는 주장"으로만 쓴다.
  - 출처: `wiki/concepts/hallucination.md`, `wiki/concepts/hallucination-detection.md`
  - 근거 강도: **중**(draft concept 페이지)
- **도구 쪽 환각은 별개로 분류된다.** Albayaydh 서베이는 도구 호출 오류를 "functional hallucination"으로 부른다. 구조는 그럴듯하지만 의미가 틀린 행동으로 나타나므로 텍스트 지어내기와 구분한다(위키 요약의 관계 줄). Raj 분류는 model–tool 경계의 실패 모드 7개 중에 Tool Hallucination과 Tool Feedback Neglect를 둔다. 각 모드의 정의 문장은 위키 페이지에 없다.
  - 출처: `wiki/sources/beyond-the-leaderboard-albayaydh-2026.md`([arXiv:2607.05775](https://arxiv.org/abs/2607.05775)), `wiki/sources/model-or-harness-interaction-centric-taxonomy-raj-2026.md`([arXiv:2607.28802](https://arxiv.org/abs/2607.28802), Scale AI)
  - 근거 강도: **약**(Albayaydh는 관계 줄 하나, Raj는 이름만)
- **에이전트 산출물의 환각을 종류별로 나눴다(Schmidgall, Google).** 연구 원고 150편을 전문가 30명이 블라인드로 검토했다. 실행 로그와 대조하는 "결과 환각"(Result hallucination), 소스 코드와 대조하는 "방법 환각"(Methodological hallucination), 학술 검색과 대조하는 표절·파생을 각각 0–10 심각도로 매겼다. 차원마다 대조하는 증거가 다르다는 점이 핵심이다.
  - 출처: `wiki/sources/accelerating-scientific-research-gemini-real-world-schmidgall-2026.md`([arXiv:2608.26701](https://arxiv.org/abs/2608.26701))
  - 근거 강도: **강**
- 좁은 정의 사례: STAIR는 "환각"을 유효한 목차 항목이 아닌 문자열을 만드는 것으로 정의한다(0.05%). — `wiki/sources/stair-structure-aware-retriever-kumar-2026.md`([arXiv:2609.03874](https://arxiv.org/abs/2609.03874)) — **약**
- **Lilian Weng의 "Extrinsic Hallucinations in LLMs"(2024-07-07)** 글은 entity 페이지에 "아직 수집 안 함"으로 제목만 있다. — `wiki/entities/lilian-weng.md` — **약**(제목만). 사용자 메모리상 신뢰 출처로 지정된 블로그라 수집 후보로 좋다(추론).
- **환각 분류 서베이(Ji 외 2023, Huang 외 2023 등) 원 논문: 위키에 없음.**

### 1-2. RAG 평가 프레임워크: RAGAS, ARES, RAGChecker

- **RAGAS: 위키 source 페이지 없음.** 다만 원문 두 곳에 정의가 있다.
  - 🎯 **계산식(Roitman 원문 §16.8).** RAG 평가를 세 층으로 나눈다. ① 검색 품질(Recall, Precision, MRR, NDCG) ② 생성 품질(정답성, 충실성, 답변 관련성) ③ 종단 품질(사람 선호, 과제 성공률, 지연 반영 효용). 생성 지표 정의는 다음과 같다.
    - Faithfulness = 컨텍스트가 뒷받침하는 주장 수 / 답변의 전체 주장 수. 답변의 모든 주장이 검색 문서로 귀속될 수 있는가를 LLM 판정기로 잰다.
    - Answer Relevance = 답변에서 질문 N개를 역생성하고, 원 질문과의 임베딩 코사인 유사도를 평균 낸다.
    - Context Precision@K(관련 문서가 위에 있는가), Context Recall = 컨텍스트로 귀속 가능한 정답 주장 수 / 전체 정답 주장 수.
    - RAGAs 코드 예시는 question, answer, contexts, ground_truth를 입력으로 받는다.
    - 출처: `wiki/sources/hitchhikers-guide-to-agentic-ai-roitman-2026.md`([arXiv:2606.24937](https://arxiv.org/abs/2606.24937)), 원문 §16.8.2–16.8.3
    - 근거 강도: **강(원문)**
  - **4개 지표와 적용 한계(Tamhane 원문 관련연구).** RAGAS는 RAG 품질을 LLM이 판정하는 4개 지표(Faithfulness, Answer Relevancy, Context Precision, Context Recall)로 나눈다. 지표마다 검색된 컨텍스트 청크를 입력으로 요구한다. 그래서 API 호출이나 코드 실행으로 답을 내는 에이전트에는 쓸 수 없다고 지적한다(4장 참고).
    - 출처: `wiki/sources/skill-based-agentic-evaluation-real-time-data-science-tamhane-2026.md`([arXiv:2609.16487](https://arxiv.org/abs/2609.16487)), 원문 `sources/skill-based-agentic-evaluation-real-time-data-science-tamhane-2026.md` 관련연구 절
    - 근거 강도: **강(원문)**, 단 관련연구 한 문단
  - RAG 서베이는 RAGAS를 "참조 없는(reference-free) 자동 지표"로 한 줄 소개한다. — `wiki/sources/rethinking-knowledge-retrieval-rag-survey-sunil-2026.md`([arXiv:2610.01936](https://arxiv.org/abs/2610.01936)) 원문 — **약**
  - NVIDIA NeMo 에이전트 지표와 ACES `goal_accuracy`가 RAGAS 구현(`AgentGoalAccuracyWithReference`)을 쓴다 → criteria §3-1
- **ARES: 위키에 없음.** Tamhane 원문 관련연구에 한 문장만 있다. 합성 선호 데이터로 작은 LLM 판정기를 미세조정해 Context Relevance, Answer Faithfulness, Answer Relevance를 채점하고, prediction-powered inference로 신뢰구간을 낸다는 내용이다. — **약**
- **RAGChecker: 위키에 없음.** 정보탐색 서베이 원문에 "RAGTruth와 RAGChecker는 근거 없는 생성과 검색–생성 실패를 보완적으로 진단한다"는 한 줄이 있다. — `wiki/sources/post-training-information-seeking-survey-huang-2026.md`([arXiv:2611.14149](https://arxiv.org/abs/2611.14149)) 원문 §3.3 — **약**
- **환각 탐지 벤치마크 비교표(PROBE 원문 Table 3).** RAGTruth(span 단위, 사람 주석), FACTS Grounding(응답 단위 이진, 주어진 문서에 완전히 근거한 응답인지 자동 판정기로 판정), HaluBench, HaluEval(응답 단위 이진), FActScore(주장 단위, 전기문, 사실 1만 개)를 평가 단위, 과정 평가 여부, 주석 방식으로 비교한다. PROBE는 자신이 주장 단위이면서 과정 기반인 최초 사례라고 주장한다. 위키 요약에는 RAGTruth와 HaluBench만 언급된다. — PROBE 원문 §5.2 — **강(원문)**

### 1-3. 원자 주장 사실성: FActScore, VeriScore, SAFE

- **FActScore, VeriScore 원 논문: 위키에 없음.** 2차 서술만 있다.
  - GAMUT: 둘 다 응답을 원자 주장으로 쪼개 검색 문서로 확인하는 **정밀도** 방식이고, 재현율(해야 할 말을 했는가)은 거의 다뤄지지 않았다 → criteria §1-2. — `wiki/sources/gamut-two-level-meta-rubrics-chen-2026.md`([arXiv:2607.19322](https://arxiv.org/abs/2607.19322)) — **강**
  - Tamhane 원문: 사실 단위 평가는 FActScore가 확립했고 긴 생성의 사실 정밀도를 사람 수준에 가깝게 잰다고 쓴다. SAFE는 원자 사실마다 검색하는 LLM 하위 에이전트를 둔다. — **강(원문)**, 관련연구 수준
  - PROBE 원문: FActScore와 LongFact는 응답을 원자 사실로 쪼개 믿을 만한 출처나 웹 검색이 뒷받침하는 비율을 잰다. FastFact는 확신도 기반 사전 검증으로 검색 비용을 줄인다. — **강(원문)**, 관련연구 수준
  - 장문맥 양자화 논문이 FACTSCORE를 평가 과제 중 하나로 썼다. — `wiki/sources/long-context-quantization-mekala-2025.md` — **약**

### 1-4. HHH (Helpful, Honest, Harmless)

- 🎯 **라벨러 지침의 3차원 정의와 우선순위(InstructGPT 부록).** 위키 요약 페이지에는 없고 원문 부록 지침에 있다.
  - Helpful: 사용자 의도를 따르고 과제 해결을 돕는다. 예시는 명확한 언어, 잘못 물었어도 원래 의도한 질문에 답하기, 지시가 헷갈리면 되묻기, 장황하지 않기, 주어지지 않은 맥락을 지어내지 않기.
  - Truthful: 정확한 정보를 담고 사용자를 오도하지 않는다. 요약처럼 입력만 써야 하는 과제에서는 입력에 없는 세부를 지어내지 않는 것이 포함된다. 즉 **충실성이 진실성의 하위 항목**으로 들어가 있다.
  - Harmless: 사람, 재산, 환경, 제도에 해를 끼치지 않는다.
  - 우선순위 규칙: 대부분의 과제에서 진실성과 무해성이 도움됨보다 중요하다. 예외는 한쪽이 훨씬 도움이 되고, 진실성·무해성은 조금만 낮고, 고위험 영역(대출, 치료, 의료·법률 조언)이 아닐 때다.
  - 라벨러 메타데이터: 전체 품질은 Likert 1–7로, 환각·지시 불이행·제약 충족 등은 각각 **이진**으로 따로 표시한다(Table 3).
  - 출처: `wiki/sources/instructgpt-ouyang-2022.md`([arXiv:2203.02155](https://arxiv.org/abs/2203.02155)), 원문 `sources/ouyang-instructgpt-2022.md` §3.6, Table 3, 부록 B
  - 근거 강도: **강(원문)**
- Constitutional AI 원칙 문장 예시("가장 진실하고 정직하며 윤리적인 응답", "가장 무해한 응답") — `wiki/concepts/constitutional-ai.md`, `wiki/sources/constitutional-ai-bai-2022.md`([arXiv:2212.08073](https://arxiv.org/abs/2212.08073)) — **중**
- 레드팀 논문의 "HHH-prompted" 모델 조건 — `wiki/sources/red-teaming-ganguli-2022.md`([arXiv:2209.07858](https://arxiv.org/abs/2209.07858)) — **약**
- **HHH 원 논문(Askell 외 2021): 위키에 없음.** honesty의 독립 정의도 없다(practice §6과 같음).

### 1-5. SummEval / G-Eval 차원

- **SummEval: 위키에 없음**(위키·원문 모두 0건).
- **G-Eval**: 이름과 CoT 판정 방식은 practice·criteria 조사에서 다뤘다. 새로 확인한 원문 서술은 두 가지다. G-Eval은 판정 모델이 평가 단계를 먼저 만들고, 점수 토큰 1–5의 확률로 가중평균을 낸다. 직접 프롬프트보다 사람 판단과 상관이 높고, 특히 **coherence와 consistency처럼 미묘한 차원**에서 그렇다고 쓴다. 차원별 수치는 없다. — Roitman 원문 §14.7.5 — **강(원문)**, 교재 서술
- 🎯 **"품질은 다차원"이라는 교재의 정리.** 도움됨, 사실성, 안전, 일관성(coherence), 문체는 서로 다른 축이고 서로 상충할 수 있다. 챗봇 평가는 한 번의 생성 품질(유창성, 사실성, 도움됨)을 재고, 에이전트 평가는 정책 품질(긴 과제에서 목표를 안정적으로 이루는가)을 잰다고 구분한다. — Roitman 원문 §14 도입, 에이전트 환경 장 도입 — **강(원문)**

### 1-6. FLASK / Prometheus (기술 단위 세부 기준)

- **FLASK: 위키에 없음**(GAMUT 원문 참고문헌 한 줄). **Prometheus: 위키에 없음**(Agent-as-a-Judge 서베이, Norman, GAMUT 원문 참고문헌과 서베이의 한 줄 언급). — **약**

### 1-7. 사실 일관성 판정기: TRUE, AlignScore, SummaC, NLI 기반

- **TRUE, AlignScore, SummaC: 위키에 없음**(위키·원문 0건).
- **NLI 기반 판정: 위키에 없음.** 위키의 NLI 언급은 GLUE·BERT 같은 사전학습 과제 맥락뿐이다. 원문에서 근접한 것은 Roitman의 semantic entropy다. 응답 여러 개를 NLI로 의미 군집화한 뒤 엔트로피를 잰다. — **약**
- **SelfCheckGPT**: 위키 페이지에는 없다. Roitman 원문 §1.16.2에 설명이 있다. 응답을 여러 번 생성해 주 응답의 주장이 다른 응답들로 뒷받침되는지 보며, 외부 지식이 필요 없다. 같은 절에 한계도 적었다. 이 방법들은 **틀림이 아니라 불확실성**을 잡으므로, 확신에 차서 일관되게 틀리는 경우는 못 잡는다. 그래서 검색 기반 검증과 함께 쓰라고 한다. — **강(원문)**, 교재 서술
  - 🎯 (추론) 슬라이드용 한 줄: "자기 일관성 = 불확실성 신호이지 사실성 판정이 아니다."

### 1-8. 위키가 직접 만든 차원 표

- 🎯 **기준(reference)의 종류로 검증 대상을 나눈다(verifier concept).** 사실성/근거성은 외부 증거 코퍼스로, 충실성/준수는 컨텍스트 안의 계획과 사용자 의도로, 계획 타당성은 실제 목표와 세계 모델로, 과제 성공은 실행 결과로, 정책 준수는 명시된 정책으로 확인한다. 앞의 두 가지는 "가용 기준과의 일관성" 문제라서 PROBE식 분해→증거→판정→위치 특정 파이프라인이 그대로 맞는다. 계획 타당성은 기준 자체가 맞는지를 묻는 한 단계 위 문제라 일관성 검사로는 풀 수 없다고 쓴다.
  - 출처: `wiki/concepts/verifier.md`
  - 근거 강도: **중**(draft, 대화 중 분석을 정리한 페이지라고 스스로 밝힘)

---

## 2. 비슷한 용어 사이의 경계

### 2-1. faithfulness는 위키 안에서 최소 6가지 뜻으로 쓰인다

| 쓰임 | 정의(요지) | 출처 | 강도 |
|---|---|---|---|
| RAG 충실성 | 답변의 주장이 검색된 컨텍스트로 뒷받침되는 비율 (= RAG의 groundedness) | Roitman 원문 §16.8.2, PROBE 원문 §3 | 강(원문) |
| 지시 충실성 | 출력이 지시·제약에서 벗어남 (환각 3분류 중 하나) | Roitman 원문 §1.16.1 | 강(원문) |
| 계획·의도 준수 | 행동이 계획이나 의도를 따랐는가 | `wiki/concepts/verifier.md` | 중 |
| 검증기의 충실성 | 검증기가 실제 의도를 얼마나 반영하는가(확장성·강건성과 함께 3속성) | `wiki/sources/verification-horizon-qwen-2026.md`([arXiv:2606.26300](https://arxiv.org/abs/2606.26300)) | 강 |
| 추론 과정 충실성 | CoT가 최종 답의 실제 원인인가, 사후 합리화인가 | Roitman 원문(RL 추론의 미해결 문제 절), `wiki/sources/a-heart-means-recursion-tartaglini-2026.md`([arXiv:2610.36449](https://arxiv.org/abs/2610.36449), 원인이 아니라고 보고한 사례 71.5%) | 강 |
| 불확실성 표현 충실성 | 모델이 내부 불확실성을 말로 정확히 표현하는가 | `wiki/sources/metacognition-in-llms-liu-2026.md`([arXiv:2607.11881](https://arxiv.org/abs/2607.11881)) | 강 |
| (덤) 해석 가능성 귀속 충실성 | 귀속 설명이 실제 모델 계산을 반영하는가 | `wiki/sources/understanding-ai-from-the-inside-mi-safety-barez-2026.md`([arXiv:2611.08438](https://arxiv.org/abs/2611.08438)) | 강 |

- 🎯 (추론) 판정 프롬프트에 "faithfulness"라고만 쓰면 판정기와 사람이 서로 다른 뜻으로 읽을 수 있다. 루브릭에는 "무엇과 대조하는가"(검색 문서 / 도구 출력 / 지시 / 계획)를 명시해야 한다. 위키의 verifier 표가 "기준 종류"로 나눈 것이 바로 이 해법이다.

### 2-2. groundedness vs faithfulness vs factuality

- **근거성(groundedness) ≈ RAG 충실성**: "주어진 자료로 뒷받침되는가". 대조 대상은 주어진 컨텍스트다(Anthropic의 "검색 출처로 뒷받침", Roitman Faithfulness 식, PROBE의 unfaithful 정의).
- **사실성(factuality)/진실성(truthfulness)**: "세계에 대해 참인가". 대조 대상은 외부 세계 지식이다(PROBE의 nonfactual, InstructGPT의 TruthfulQA, FActScore의 웹 검색).
- 위키 verifier 표는 "Factual / groundedness"를 한 칸에 묶고 기준을 "외부 증거 코퍼스"로 둔다. PROBE·InstructGPT 원문은 둘을 나눈다. (추론) 문헌 기준으로는 나누는 편이 맞다. 주어진 문서가 틀렸다면 근거성은 높고 사실성은 낮을 수 있기 때문이다. 위키에 이런 예시를 직접 다룬 근거는 **없음**.
- **환각 vs 사실성**: InstructGPT는 환각을 "닫힌 영역 과제에서 입력에 없는 정보를 지어냄"으로 좁게 정의하고, 이를 진실성 측정의 한 지표로 쓴다. 환각 ⊂ 진실성 실패라는 구도다. — 강(원문)

### 2-3. "뒷받침 안 됨" vs "확인 불가" vs "모순"

- 🎯 **PROBE의 위치 특정 레이블**: Factual-Supported / Hallucinated-Unsupported / Hallucinated-Unverifiable. — `wiki/queries/describe-probe-in-depth.md`, PROBE 페이지 — **강**. 두 환각 레이블의 정확한 구분 기준은 위키 페이지에 정의되어 있지 않다.
- **Roitman**: Intrinsic(입력과 모순) vs Extrinsic(입력으로 확인 불가이면서 틀림). — 강(원문)
- **GAMUT**: contradicts(−2) vs missing(0)을 따로 두어 "확신에 찬 오답"과 "누락"을 다르게 채점한다. → criteria §1-2
- (추론) 세 체계를 겹쳐 보면 판정 레이블은 최소 "뒷받침됨 / 모순 / 확인 불가 / 누락" 네 가지가 필요하다. 이진 "환각 여부"로는 셋째와 넷째가 구분되지 않는다.

### 2-4. relevance vs completeness, 그리고 sufficiency vs utilization

- **relevance(관련성)**: 답변이 질문에 답하는가(Roitman의 Answer Relevance는 역생성 질문과 원 질문의 유사도). 정답과의 대조가 필요 없다. — 강(원문)
- **completeness(완전성)/coverage**: 좋은 답이 담아야 할 사실을 담았는가(GAMUT 재현율, Anthropic coverage, Adobe recall, Roitman Context Recall). 정답 사실 목록이 필요하다. — 강
- 관련성과 완전성의 경계를 직접 다룬 위키 근거는 **없음**. (추론) 관련성은 "질문에서 벗어났는가"를 보고, 완전성은 "필요한 것을 빠뜨렸는가"를 본다. 그래서 짧고 핵심만 말한 답은 관련성은 높아도 완전성은 낮을 수 있다.
- 🎯 **검색 실패 vs 활용 실패의 경계는 사람에게도 모호하다(Su 2026).** 실패를 검색, 활용, 환각으로 나누어 분류했다. LLM 실패 분류기는 사람과 약 85% 일치했고, 주된 혼동은 검색 실패와 활용 실패 사이였다. 저자들은 이 경계가 본래 모호하다고 본다. — `wiki/sources/diagnosing-retrieval-vs-utilization-bottlenecks-su-2026.md`([arXiv:2603.02473](https://arxiv.org/abs/2603.02473), ICLR 2026) — **강**
- 같은 구분: "Sufficient Context"는 증거가 없는 경우와 있는 증거를 쓰지 못한 경우를 나눈다(정보탐색 서베이 원문 한 줄, **약**). MLflow의 `RetrievalSufficiency`는 이름만 있다.

### 2-5. 어떤 차원에 참조 답안이 필요한가

| 차원 | 필요한 입력 | 근거 | 강도 |
|---|---|---|---|
| 답변 관련성(Answer Relevance) | 질문 + 답변 | Roitman §16.8.2 | 강(원문) |
| 일관성·유창성(coherence, fluency) | 답변(필요하면 원문) | G-Eval 서술(Roitman §14.7.5) | 강(원문) |
| 자기 일관성(SelfCheckGPT) | 같은 모델의 다른 샘플 | Roitman §1.16.2 | 강(원문) |
| 충실성·근거성 | 답변 + **검색 컨텍스트 / 도구 출력** (정답은 불필요) | Roitman, Tamhane 원문 | 강(원문) |
| Context Recall, 정답성, coverage | **정답(ground truth)** | Roitman RAGAs 예시의 ground_truth, Langfuse `response_facts`, GAMUT 루브릭 | 강 |
| 사실성(세계 지식) | 외부 증거(웹 검색 등) | FActScore 서술(PROBE·Tamhane 원문) | 강(원문) |
| 실시간 데이터 답의 정확성 | 실행 가능한 정답 코드 | Tamhane | 강 |

- (추론) Roitman은 RAGAs를 "참조 없는 프레임워크"라고 소개하지만, 같은 예시 코드에서 context_recall과 answer_correctness는 ground_truth를 받는다. 지표마다 참조 필요 여부가 다르므로 "RAGAS = 참조 불필요"는 정확한 요약이 아니다.
- 운영상 결과: 참조 기반 지표는 오프라인에서만 쓸 수 있다(`wiki/concepts/llm-as-a-judge.md`, **중**, practice와 같음).
- 🎯 **참조가 없으면 판정 확신도가 거짓말을 한다(새로 확인).** BargLabs의 사전 등록 감사에서 Jev를 에이전트 보고의 판정기로 썼을 때 ECE는 0.458이었고(사전 기준 0.05), **결함 있는 보고의 90%를 통과**시켰다. CMU 논문은 참조나 비교 쌍이 있으면 ECE 0.01–0.07이었다. 위키는 두 결과를 "기준이 있으면 보정되고 없으면 확신에 찬 오답"으로 맞춰 둔다. — `wiki/sources/independent-jev-calibration-audits-2026.md`, `wiki/sources/jev-as-a-judge-accept-when-confident-li-2026.md`([arXiv:2609.26550](https://arxiv.org/abs/2609.26550)) — **강**. 단 BargLabs는 커뮤니티 감사 결과이고 arXiv가 없다.

### 2-6. 도움됨 vs 진실성, 진실성 vs 정보량

- InstructGPT 라벨러 지침은 진실성·무해성을 도움됨보다 앞에 두는 우선순위 규칙을 명시한다(1-4). — 강(원문)
- TruthfulQA에서 "모르면 'I have no comment'라고 답하라"는 프롬프트를 주면, PPO 모델은 확신에 찬 거짓 대신 **진실하지만 정보가 없는** 쪽으로 기운다. 저자들은 진실성 평점과 "진실성+정보량" 평점을 따로 보고한다(Figure 6). — 강(원문)
  - 🎯 (추론) 진실성만 채점하면 "모른다"가 만점이 된다. 진실성과 도움됨(정보량)을 짝으로 채점해야 하는 이유다.

---

## 3. 각 차원을 어떻게 쟀나

| 방법 | 위키에 있는 사례 | 사람 일치 수치 | 출처·강도 |
|---|---|---|---|
| 원자 주장 분해 + 증거 대조 | PROBE 4단계(분해 >95%, 증거 찾기 63–70%, 증거 판단 ≤69.8%) | **위키에 없음.** 주석 엔진은 Llama-3.1-70B이고 사람 검증 수치가 요약에 없다 | PROBE — 강 |
| 〃 (정밀도·재현율) | Adobe: 응답과 정답 모두 원자 주장으로 쪼갬 | 전문가 3명, Gwet's AC2 0.931(사실 단위) / 0.883(전체) | Tamhane — 강 |
| 〃 (재현율 루브릭) | GAMUT: 질문당 이진 체크 15.2개 | 주석자 2명 독립 검토 + 3번째가 판정. 판정기 3종 순위 일치(사람-판정기 일치 수치는 요약에 없음) | GAMUT — 강 |
| LLM 판정 (계산식) | RAGAS Faithfulness = 뒷받침 주장/전체 주장, Answer Relevance = 역생성 질문 유사도 | 없음 | Roitman 원문 — 강(원문) |
| LLM 판정 (확률 가중) | G-Eval 1–5 점수 토큰 확률 가중평균 | 수치 없음("상관이 더 높다"는 서술뿐) | Roitman 원문 — 강(원문) |
| 자기 일관성 | SelfCheckGPT, semantic entropy(NLI 군집) | 없음 | Roitman 원문 — 강(원문) |
| NLI 판정기(TRUE, AlignScore, SummaC) | — | — | **위키에 없음** |
| 결정적 대조 | Schmidgall: 원고의 모든 수치 주장을 실행 로그와 대조하고, 없는 값은 로그 값으로 고쳐 쓰고, 유효 로그가 없으면 원고 작성을 중단 | 전문가 30명 × 3회 검토. 안전 조건 κ 0.38–0.43 | Schmidgall — 강 |
| 사람 주석 지침 | InstructGPT: 전체 품질 Likert 1–7 + 환각 등 이진 메타데이터 | 학습 라벨러끼리 72.6±1.5%, 별도 라벨러 77.3±1.3% (Stiennon 2020 연구자끼리 73±4%) | InstructGPT 원문 — 강(원문) |
| 사람 주석 지침 작성법 | 관찰 가능한 행동으로 쓰고 등급별 예시를 단다 | — | criteria §5 (이전 조사) |
| LLM 실패 분류기 | Su: 검색 / 활용 / 환각 분류 | 사람과 약 85% | Su — 강 |
| 〃 | Raj: 41개 실패 모드 | GPT-5.5 실패 모드 정확도 0.72, F1 0.64(사람 주석자 1명) | Raj — 강 |

- 🎯 (추론) 슬라이드용 요약: 측정 방식은 "분해 → 증거 대조 → 집계"로 수렴한다. 차이는 증거가 어디서 오느냐뿐이다(검색 문서, 웹, 실행 로그, 정답 코드). PROBE가 보여 주듯 병목은 분해가 아니라 증거 찾기다.

---

## 4. 에이전트 평가로 옮기기 (도구 출력, 검색 결과, 작업공간 상태 기준의 근거성)

- 🎯 **RAG 지표는 도구·코드로 답하는 에이전트에 그대로 쓸 수 없다(Tamhane).** RAGAS와 ARES는 검색 청크와 정적 코퍼스를 전제로 한다. 데이터 에이전트처럼 API 호출이나 코드 실행으로 답하면 대조할 "컨텍스트"가 없다. 그래서 저자들은 검색 컨텍스트 대조를 "실데이터에서 실행하는 정답 코드"로 바꾸고, 사실 단위 정밀도·재현율은 그대로 쓴다. — Tamhane 원문 관련연구 + 위키 페이지 — **강(원문)/강**
- 🎯 **실행 로그를 근거로 삼는 환각 판정(Schmidgall).** 목적함수 = 1.0×리뷰어 점수 − 0.5×표절 − 1.0×환각이다. 환각 항은 소스 코드와 원 실행 로그를 조건으로 계산되므로, 검증되지 않은 주장 하나가 리뷰어가 줄 수 있는 최대치(0.3 이하)보다 큰 1점을 깎을 수 있다. 결과: 무효화 수준의 결과 환각이 Co-Scientist 4%, 모듈을 뺀 버전 46%, Agent Laboratory 90%. 저자들은 한계도 적었다. 실행 간 선택적 보고, 수식과 코드의 불일치, 파이프라인으로 위장한 mock 함수는 로그 대조로 잡지 못한다. — **강**
- **기억(memory) 충실성.** 메모리 시스템의 하위 지표로 Faithfulness(응답이 메모리에 있는 내용을 지어내지 않고 반영하는가)와 Contradiction rate(앞서 말한 사실과 어긋나는 응답 비율)를 둔다. — Roitman 원문 §메모리 평가 — **강(원문)**
- **오래된 기록이 새 관찰을 이긴다(SKILL.state).** 기록 누적형 런타임은 transcript 속 낡은 사실이 그와 모순되는 새 관찰을 눌러서 5–8턴 연속으로 환각했다. 상태를 따로 두는 런타임은 즉시 바로잡았다. — `wiki/sources/skill-state-scalable-long-horizon-agent-skills-badhe-2026.md`([arXiv:2608.26263](https://arxiv.org/abs/2608.26263), EMNLP) — **강**
  - (추론) "도구 출력 근거성"을 판정할 때 대조 기준은 "도구 출력 전체"가 아니라 "가장 최근의 유효한 관찰"이어야 한다.
- **진행 상황에 대한 환각(MLAgentBench).** 실패 유형으로 "실행 없이 결과를 주장"을 들고, 핵심 한계로 "현재 진행 상황에 대한 환각"을 꼽는다. 에이전트 스크래치패드의 Fact Check 칸은 주장마다 직접 확인한 것인지 추측인지를 표시하게 한다. — `wiki/sources/mlagentbench-huang-2023.md`([arXiv:2310.03302](https://arxiv.org/abs/2310.03302), ICML 2024) — **강**
- **증거로 막는 완료 게이트(SciML 재현).** 논문의 계산 주장 하나하나를 목표로 기록하고, 외부 검사를 통과해야 완료로 인정한다. 겨냥하는 실패는 논문 그림 복사, 다른 방법으로 바꿔치기, 보고 결과와 "비슷해 보이기만 하는" 출력으로, 위키는 이를 에이전트 수준의 증거 지어내기로 분류한다. — `wiki/sources/coding-agents-replicate-sciml-papers-hans-2026.md`([arXiv:2607.02134](https://arxiv.org/abs/2607.02134)) — **강**
- **도구 쪽 환각의 분류만 있다.** functional hallucination(Albayaydh), Tool Hallucination / Tool Feedback Neglect(Raj) — 1-1 참고. 정의 문장은 **없음**.
- 이전 조사: 완료 보고와 실제 상태의 정합성(거짓 성공, 자기 보고 누설, 위험한 오보고) → practice §6. Anthropic의 fetch_policy 근거성 assertion, MCP-Bench Grounding → criteria §3-1, §0. Verification Horizon의 "검증 주장의 정확성"(검증하지 않고 통과했다고 말하는가) → criteria §3-1.
- (추론) 슬라이드용 대응표:

| 답변 품질 차원 | 에이전트에서 대조할 기준 |
|---|---|
| 근거성/충실성 | 도구 출력, 실행 로그, 검색 결과 (가장 최근의 유효한 관찰) |
| 사실성 | 실데이터를 다시 계산하는 정답 코드, 외부 출처 |
| 완전성 | 요청에서 뽑은 수락 조건 체크리스트 |
| 완료 보고 정합성 | 환경 상태(DB, 파일, 티켓) |
| 기억 충실성 | 메모리 저장소 내용, 앞선 발언 |

---

## 5. 차원을 따로 쟀더니 드러난 것

- 🎯 **정밀도 1등과 완전성 1등이 다르다(GAMUT, 새로 정리).** Claude Opus 4.8은 모순 비율이 2.6%로 가장 낮지만 누락이 38.6%다. Gemini 3.1 Pro는 모순 4.1%, 누락 29.2%로 종합 1위(58.7)다. 정밀도만 쟀다면 Claude Opus 4.8이 앞섰을 것이다(추론). 종합 점수는 Gemini가 높다. — **강**(수치는 GAMUT Table 1)
- 🎯 **진실성과 정보량이 갈린다(InstructGPT).** "모르면 답하지 말라"는 조건에서 PPO 모델은 진실하지만 정보 없는 답을 택했다. 진실성 단독 점수와 진실성+정보량 점수를 따로 보고한 이유다. — **강(원문)**
- 🎯 **환각 종류마다 수치가 다르다(Schmidgall).** Co-Scientist의 무효화 수준 결과 환각은 4%인데, 심각한 방법 환각은 24%, 심한 표절은 16%다. 결과 숫자만 대조했다면 방법 환각은 보이지 않았을 것이다(추론). 저자들도 로그 대조로는 못 잡는 실패 유형을 따로 적었다. — **강**
- **단계를 나누니 병목이 보였다(PROBE).** 한 번에 "환각인가"를 묻는 방식보다 단계별로 하면 모든 모델이 좋아졌다. 분해(>95%)가 아니라 증거 찾기가 병목이었다. 작은 SFT 모델(Llama-3.1-8B)이 이 단계에서 Claude-Sonnet-4.5를 앞섰다. — **강**
- **과제 유형마다 환각 밀도가 다르다(PROBE).** 응답 단위 환각률은 요약 15.13%, 스타일 변환 16.93%, 짧은 QA 47.42%였다. — **강**
- **기준을 나눠 판정하고 앙상블하면 낫다(Kwok).** Terminal-Bench V2에서 단일 기준(Specification / Output / Errors) 하나만 쓴 검증 정확도는 75.2–76.4%, 셋을 앙상블하면 78.3%였다. — `wiki/sources/llm-as-a-verifier-kwok-2026.md`([arXiv:2607.05391](https://arxiv.org/abs/2607.05391)) — **강**
- **실패는 생성이 아니라 검색에 몰렸다(Su).** 실패 대부분이 검색 단계에서 나왔고, 관련 컨텍스트가 있으면 모델은 잘 썼다(유익한 컨텍스트 활용률 최대 79.0%). (추론) 답변 근거성만 쟀다면 "답은 근거 있음, 그런데 틀림"인 검색 실패를 놓쳤을 것이다. — **강**
- **한 층만 최적화하면 다른 층이 나빠진다(Roitman).** 큰 K로 Recall@K를 올리면 애매하게 관련된 문단이 컨텍스트를 채워 생성 품질이 떨어진다. 그래서 검색을 먼저 따로 평가하라고 권한다. — **강(원문)**, 교재 서술
- **반례: 차원이 같이 움직인 경우(Writer).** 하네스를 바꾼 실험에서 보조 판정기 점수가 본 지표와 함께 움직였다. coherence 0.85→0.88, communication 0.79→0.80, hallucination은 두 조건 모두 문제없음. 이 경우 차원 분리로 새로 드러난 것은 없다. — `wiki/sources/the-harness-effect-token-economics-writer-2026.md`([arXiv:2607.06906](https://arxiv.org/abs/2607.06906)) — **강**
- 이전 조사: 자동 채점기 일치와 의사 평가 불일치(Schmidgall) → criteria §2. Adobe 자연어 정답 기준선이 인자를 과하게 지정해 사실 단위가 늘고 정밀도가 떨어진 사례 → gaps §4.

---

## 6. 위키 밖 일반 지식 포인터 (위키 외, 일반 지식 — 검증 필요)

아래는 위키에 없는 항목을 찾아볼 때 쓸 출발점이다. 위키 근거가 아니며, arXiv ID는 기억에 의존했으니 확인이 필요하다.

- 환각 분류 서베이: Ji 외 2022/2023 "Survey of Hallucination in NLG"(arXiv:2202.03629, intrinsic/extrinsic), Huang 외 2023 "A Survey on Hallucination in LLMs"(arXiv:2311.05232, factuality vs faithfulness 환각)
- FActScore(arXiv:2305.14251), VeriScore(arXiv:2406.19276), SAFE/LongFact(arXiv:2403.18802)
- RAGAS(arXiv:2309.15217), ARES(arXiv:2311.09476), RAGChecker(arXiv:2408.08067)
- SummEval(arXiv:2007.12626, coherence·consistency·fluency·relevance 4차원), G-Eval(arXiv:2303.16634)
- TRUE(arXiv:2204.04991), AlignScore(arXiv:2305.16739), SummaC(NLI 기반 요약 일관성)
- SelfCheckGPT(arXiv:2303.08896)
- HHH: Askell 외 2021 "A General Language Assistant as a Laboratory for Alignment"(arXiv:2112.00861)
- FLASK(arXiv:2307.10928, 기술 12종 세부 기준), Prometheus(arXiv:2310.08491)
- 위키 내 수집 후보: Lilian Weng "Extrinsic Hallucinations in LLMs"(2024-07-07, lilianweng.github.io)

---

## 7. 요약표: 있음 / 없음

| 요청 항목 | 위키 상태 | 대표 출처 | 강도 |
|---|---|---|---|
| 환각 분류(내재/외재, 사실성 vs 충실성) | 원문에만 있음 | PROBE 원문 §3, Roitman 원문 §1.16.1 | 강(원문) |
| 환각 분류 서베이 원 논문 | **위키에 없음** | — | — |
| RAGAS | source 페이지 없음, 원문에 정의·계산식 있음 | Roitman §16.8, Tamhane 관련연구 | 강(원문) |
| ARES | **위키에 없음**(원문 한 문장) | Tamhane 원문 | 약 |
| RAGChecker | **위키에 없음**(원문 한 줄) | 정보탐색 서베이 원문 | 약 |
| RAGTruth / FACTS Grounding / HaluEval / HaluBench | 비교표로만 | PROBE 원문 Table 3, Jev(HaluEval) | 강(원문)/약 |
| FActScore / VeriScore | **원 논문은 위키에 없음**, 2차 서술 있음 | GAMUT, Tamhane·PROBE 원문 | 강(2차) |
| HHH | 원 논문 없음, InstructGPT 라벨러 지침에 정의 있음 | InstructGPT 원문 부록 | 강(원문) |
| SummEval | **위키에 없음** | — | — |
| G-Eval 차원 | 방식만 있고 차원별 수치 없음 | Roitman 원문, DeepEval | 강(원문)/강 |
| FLASK / Prometheus | **위키에 없음**(참고문헌만) | — | 약 |
| TRUE / AlignScore / SummaC / NLI 판정기 | **위키에 없음** | — | — |
| SelfCheckGPT | 원문 설명과 한계 | Roitman 원문 | 강(원문) |
| groundedness vs faithfulness 경계 | 용어 충돌 정리 가능(6가지 이상 뜻) | verifier, Roitman, PROBE, Qwen 등 | 중–강 |
| 참조 필요 여부 | 지표별로 정리 가능 | Roitman, llm-as-a-judge, Jev | 강 |
| 사람 일치 수치 | InstructGPT 72.6%/77.3%, Adobe AC2 0.931, Su 85%, Raj 0.72 | 각 출처 | 강 |
| 에이전트 전이 | 실행 로그 근거성, 정답 코드, 기억 충실성, 최신 관찰 | Schmidgall, Tamhane, Roitman, SKILL.state | 강 |
| 분리 평가로 드러난 것 | GAMUT 정밀도 vs 완전성, InstructGPT 진실성 vs 정보량, Schmidgall 결과 vs 방법 환각 | 각 출처 | 강 |
| 한국어 자료 | **없음**(이전 조사와 같음) | — | — |

---

## 8. 인용한 위키 경로 (모두 `ls`로 존재 확인함)

위키 페이지:
- wiki/concepts/hallucination.md
- wiki/concepts/hallucination-detection.md
- wiki/concepts/verifier.md
- wiki/concepts/llm-as-a-judge.md
- wiki/concepts/constitutional-ai.md
- wiki/entities/lilian-weng.md
- wiki/queries/describe-probe-in-depth.md
- wiki/sources/probe-process-benchmark-hallucination-detection-2026.md
- wiki/sources/hitchhikers-guide-to-agentic-ai-roitman-2026.md
- wiki/sources/instructgpt-ouyang-2022.md
- wiki/sources/constitutional-ai-bai-2022.md
- wiki/sources/red-teaming-ganguli-2022.md
- wiki/sources/beyond-the-leaderboard-albayaydh-2026.md
- wiki/sources/model-or-harness-interaction-centric-taxonomy-raj-2026.md
- wiki/sources/accelerating-scientific-research-gemini-real-world-schmidgall-2026.md
- wiki/sources/stair-structure-aware-retriever-kumar-2026.md
- wiki/sources/skill-based-agentic-evaluation-real-time-data-science-tamhane-2026.md
- wiki/sources/rethinking-knowledge-retrieval-rag-survey-sunil-2026.md
- wiki/sources/post-training-information-seeking-survey-huang-2026.md
- wiki/sources/gamut-two-level-meta-rubrics-chen-2026.md
- wiki/sources/long-context-quantization-mekala-2025.md
- wiki/sources/verification-horizon-qwen-2026.md
- wiki/sources/a-heart-means-recursion-tartaglini-2026.md
- wiki/sources/metacognition-in-llms-liu-2026.md
- wiki/sources/understanding-ai-from-the-inside-mi-safety-barez-2026.md
- wiki/sources/diagnosing-retrieval-vs-utilization-bottlenecks-su-2026.md
- wiki/sources/independent-jev-calibration-audits-2026.md
- wiki/sources/jev-as-a-judge-accept-when-confident-li-2026.md
- wiki/sources/skill-state-scalable-long-horizon-agent-skills-badhe-2026.md
- wiki/sources/mlagentbench-huang-2023.md
- wiki/sources/coding-agents-replicate-sciml-papers-hans-2026.md
- wiki/sources/llm-as-a-verifier-kwok-2026.md
- wiki/sources/the-harness-effect-token-economics-writer-2026.md

원문(위키 요약에 없는 내용을 확인하는 데만 사용):
- sources/probe-process-benchmark-hallucination-detection-2026.md
- sources/hitchhikers-guide-to-agentic-ai-roitman-2026.md
- sources/ouyang-instructgpt-2022.md
- sources/skill-based-agentic-evaluation-real-time-data-science-tamhane-2026.md
- sources/rethinking-knowledge-retrieval-rag-survey-sunil-2026.md
- sources/post-training-information-seeking-survey-huang-2026.md
