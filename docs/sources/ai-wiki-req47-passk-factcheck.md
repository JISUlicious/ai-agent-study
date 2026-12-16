# 요청 47 회신: pass@k · pass^k 표기 확인 (위키 근거만, 웹 검색 안 함)

## 결론
- pass@k:
  - 기억하신 내용이 맞습니다. 처음 쓴 논문은 Kulal 외 2019(SPoC)입니다. 대중화한 논문은 Chen 외 2021(Codex/HumanEval)입니다.
  - 다만 SPoC는 위키에 따로 정리돼 있지 않고, Chen 논문이 인용한 내용으로만 확인됩니다.
- pass^k:
  - τ-bench(Yao 외 2024)가 도입했다는 점은 위키에 있는 다른 논문(Claw-Eval)의 인용으로 확인됩니다.
  - τ-bench 원 논문은 위키에 없습니다. 그래서 원문 정의 문장은 확인하지 못했습니다.
- "pass hat k" 읽는 법: 위키 자료 어디에도 근거가 없습니다.

## 1. pass@k
**대중화한 논문**
- Chen 외, "Evaluating Large Language Models Trained on Code", 2021, arXiv:2107.03374 (Codex, HumanEval).
  - 위키 페이지: wiki/sources/codex-chen-2021, wiki/concepts/humaneval
- Chen 논문은 2절에서 pass@k를 정의합니다.
  - 정의: 문제당 n개(n ≥ k)를 생성하고 그중 통과한 개수 c로 계산하는 불편 추정량입니다.
  - 함께 지적한 점: 1−(1−p̂)^k로 추정하면 편향이 생긴다고 합니다.

**처음 쓴 논문**
- Chen 논문 2절이 선행 연구를 이렇게 적습니다:
  - 원문 인용: "Kulal et al. (2019) evaluate functional correctness using the pass@k metric"
  - 바로 이어서 이렇게 설명합니다: k개 샘플 중 하나라도 테스트를 통과하면 그 문제를 푼 것으로 봅니다.
- Kulal 외 2019(SPoC, pseudocode-to-code)는 위키에 따로 정리돼 있지 않습니다.
  - 그래서 논문 제목 전문, 연도 표기 방식, arXiv ID는 위키로 확인할 수 없습니다.
  - 기억하시는 제목은 "SPoC: Search-based Pseudocode to Code"(NeurIPS 2019)일 텐데, 위키로 검증하지는 못했습니다.

**읽는 법**
- "pass at k"라는 읽는 법도 위키 자료에 명시된 곳이 없습니다.
- 표기 자체가 @이므로 관례적으로 그렇게 읽는다는 정도로만 말할 수 있습니다.

## 2. pass^k
**도입 논문**
- τ-bench 원 논문(Yao 외 2024)은 위키에 수집돼 있지 않습니다.
  - wiki/concepts/tau-bench 페이지는 있지만 출처가 후속 논문들뿐입니다.
- 다만 위키에 있는 Claw-Eval(Ye 외 2026, wiki/sources/claw-eval-ye-2026)이 이렇게 인용합니다.
  - 원문 인용: "τ-bench separates correctness from consistency via Pass^k"
  - 참고문헌 [50]: S. Yao, N. Shinn, P. Razavi, K. Narasimhan. "τ-bench: A benchmark for tool-agent-user interaction in real-world domains", 2024, arXiv:2406.12045.
- 저자는 위 네 명(Yao, Shinn, Razavi, Narasimhan)입니다.
  - Sierra 소속이라는 점은 위키의 tau-bench 개념 페이지에 "An agent benchmark from Sierra"로 적혀 있습니다.

**τ-bench 원문의 정의 문장**
- 위키에 원 논문이 없어서 확인하지 못했습니다.

**대신 쓸 수 있는 정의 (위키에 있는 출처)**
- Anthropic, "Demystifying evals for AI agents" (2026-01-09). 위키 페이지: wiki/sources/demystifying-evals-for-ai-agents-anthropic-2026
  - 원문 인용: "pass^k measures the probability that all k trials succeed."
  - 같은 글의 예시: 회당 성공률 75%로 3번 시행하면 (0.75)³ ≈ 42%입니다.
  - 같은 글의 설명: k=1에서는 pass@k와 pass^k가 같고, k=10이면 pass@k는 100%에, pass^k는 0%에 가까워집니다.
  - 이 글은 pass^k를 τ-bench 출처로 표기하지 않습니다. 같은 글에 τ²-bench가 나오지만 Opus 4.5의 항공권 예약 문제 사례로만 나옵니다.
- Claw-Eval (Ye 외 2026)
  - 원문 인용: "Pass^k, the fraction passed on every trial, measuring reliability floor"
  - k=3으로 씁니다. 같은 논문은 Pass@k를 "passed at least once, measuring capability ceiling"이라고 정의합니다.

**이후에 쓴 곳 (기억하신 목록 확인)**
- τ²-bench, Claw-Eval, Anthropic 평가 글: 셋 다 위키에서 pass^k와 함께 확인됩니다. 다만 τ²-bench는 이름만 등장하고 원 논문은 위키에 없습니다.
- 위키의 다른 사례:
  - evo-bench-can-language-models-improve-agent-harness-huang-2026 (Claw-Eval Pass^3 사용)
  - sharpening-tax-in-post-training-oh-2026

## 3. "pass hat k" 읽는 법
- 위키 자료(Anthropic 평가 글 원문, Claw-Eval 원문, 위키 페이지 전체)에서 "pass hat k"를 비롯한 읽는 법 표기는 없습니다.

## 4. 위키에 없는 항목
- Kulal 외 2019 (SPoC) 원문
- τ-bench 원 논문 (Yao 외 2024, arXiv:2406.12045). arXiv ID는 Claw-Eval의 참고문헌으로만 확인됩니다.
- τ²-bench 원 논문
- pass^k 읽는 법에 대한 근거

## 18쪽 표기 제안
- pass@k — Kulal 외 2019 (SPoC)에서 처음 사용, Chen 외 2021 (arXiv:2107.03374)이 대중화
- pass^k — Yao 외 2024, τ-bench (arXiv:2406.12045)
- "pass hat k" 읽는 법은 근거를 찾을 때까지 발표 자료에 적지 말고 말로만 하는 게 안전합니다.
