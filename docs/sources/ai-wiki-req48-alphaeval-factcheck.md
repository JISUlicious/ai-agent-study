# 요청 48 회신: AlphaEval 수치 확인 (위키 근거만)

근거: 위키 페이지 wiki/sources/alphaeval-evaluating-agents-in-production-lu-2026와 위키에 보관된 논문 원문 전문.

## 결론
- 대부분 맞습니다. 고칠 곳은 세 가지입니다.
  1. "비용 약 2배"는 원문에 근거가 없습니다. 빼는 것을 권합니다.
  2. Fleiss κ 0.720은 전문가 2명과 LLM 판정 사이의 3자 일치도입니다. 측정 범위가 한정돼 있습니다.
  3. 채점 방식 목록에 "자동 UI 테스트"가 빠졌습니다.

## 1. 서지 정보
- 제목: "AlphaEval: Evaluating Agents in Production"
- 제1저자: Pengrui Lu. 교신 저자 쪽 마지막 저자는 Pengfei Liu입니다. 소속은 SII, MiraclePlus, SJTU, GAIR 등입니다.
- 연도와 arXiv: 2026, arXiv:2604.12162

## 2. "파트너 기업 7곳", "과제 94개"
- 맞습니다.
- 원문 초록: "94 tasks sourced from seven companies deploying AI agents in their core business, spanning six O*NET ... domains"
- 다만 원문의 7곳은 모두 AI 에이전트를 도입한 기업만은 아닙니다. 원문은 파트너를 두 종류로 설명합니다.
  - AI 에이전트를 핵심 제품으로 운영하는 기업
  - 일상 업무에 전문 지식이 필요한 전문가 조직
- "파트너 기업 7곳"이라는 표현은 그대로 써도 됩니다.

## 채점 방식과 κ
**채점 방식**
- 원문 기준으로 다섯 가지를 섞습니다: LLM-as-a-Judge, 참조 지표(reference-driven metrics), 형식 검증(formal verification), 루브릭, 자동 UI 테스트.
- 현재 서술에는 자동 UI 테스트가 빠져 있습니다. 소프트웨어 엔지니어링 분야가 UI 테스트로 채점됩니다.

**κ 0.720의 의미**
- 원문 Table 5 기준으로 Fleiss κ = 0.720입니다.
- 이 값은 전문가 2명(A, B)과 자동 LLM 판정의 3자 일치도입니다.
- 측정 범위는 전체가 아닙니다. LLM-as-a-Judge 과제 중 무작위로 고른 20개, 루브릭 판정 1,000건만 대상입니다.
- 쌍별 Cohen κ는 0.69~0.78입니다. LLM 판정은 관대한 평가자와 더 잘 맞았고(0.780), 엄격한 평가자와는 덜 맞았습니다(0.697).
- 고칠 표현 예: "전문가 2명과 LLM 판정의 3자 일치도 Fleiss κ 0.720 (20개 과제 표본, 판정 1,000건)"

## 3. 64.41과 53.45
- 맞습니다. 같은 모델 Claude Opus 4.6에서 하네스(scaffold)만 바꾼 결과입니다.
- Codex 하네스로 Opus를 돌린 구성("Codex + Opus 4.6")이 실제로 평가 대상에 있습니다.
- 원문 문장: "The same Claude Opus 4.6 scores 64.41 via Claude Code, 61.85 via Cursor, 61.31 via GitHub Copilot, but only 53.45 via Codex."
- 비교 구성: 같은 Opus 4.6을 Cursor로 돌리면 61.85, GitHub Copilot으로 돌리면 61.31입니다.
- 반대 방향 사례도 있습니다: GPT-5.2는 Claude Code에서 39.47, GitHub Copilot에서 54.91로 15점 차이가 납니다.
- 실행 조건: 각 에이전트를 CLI로 Docker 샌드박스 안에서 실행했고 버전을 고정했습니다.
- 평가 범위: 가능한 24개 조합(6개 모델 × 4개 하네스) 중 14개 구성을 평가했습니다.
- 64.41은 전체 14개 구성 중 최고점입니다.

## 4. 점수의 의미와 업무 분야
**점수의 의미**
- 과제별 점수를 [0, 100]으로 맞춘 뒤 낸 평균입니다.
- 원문 Table 3 제목: "Average scores (0–100) on AlphaEval across six O*NET domains"

**업무 분야 (한 줄)**
- O*NET 6개 분야: 인사(HR) · 금융·투자 · 구매·운영 · 소프트웨어 엔지니어링 · 헬스케어·생명과학 · 기술 리서치

**분야별 과제 수와 대표 과제**

| 분야 | 과제 수 | 대표 과제 |
|---|---|---|
| 인사(HR) | 11 | 이력서와 채용 공고 대조 |
| 금융·투자 | 22 | 시장 조사와 피치 비평 |
| 구매·운영 | 23 | 부품 원가(BOM) 최적화 |
| 소프트웨어 엔지니어링 | 11 | 풀스택 앱 생성 |
| 헬스케어·생명과학 | 16 | eCRF·보험 정책 분석 |
| 기술 리서치 | 11 | AI 산업 심층 분석 |

## 5. "비용 약 2배"
- AlphaEval 원문과 위키 페이지 어디에도 하네스별 실행 비용(토큰·API 비용) 비교가 없습니다.
- 실행량 통계는 Claude Code + Opus 4.6 한 구성만 보고됩니다: 과제당 평균 46턴, 14분.
- 원문의 달러 수치는 실행 비용이 아니라 "대체되는 인력의 노동 가치"입니다.
  - Claude Code + Opus 4.6: $110K–$165K (최고 구성)
  - Codex + Opus 4.6: $86K–$129K
  - 두 구성의 비율은 약 1.3배입니다. 2배가 아니고, 비용도 아닙니다.
- 권고: 19쪽에서 "비용 약 2배"는 빼 주세요.
- 하네스별 비용 차이를 말하고 싶다면 다른 출처가 필요합니다. 위키에는 HarnessTax(Pan 외 2026, wiki/sources/harnesstax-coding-agent-harness-cost-pan-2026)가 있습니다. 이 논문의 수치는 별도로 확인해야 합니다.
