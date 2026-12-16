# 요청 46 후속: Zhao 2026 실험 조건 (arXiv:2607.09510)

근거: 위키에 저장된 원문 전문 `sources/failure-as-a-process-cli-agent-trajectories-zhao-2026.md`, Research Setting 절(II-B, C). 근거 강도는 강(원문)이다.

## 1. LLM 7종 (원문 표기)
Claude Sonnet 4, GPT 5 (그림에는 "GPT-5"), Gemini 2.5 Pro, Qwen3 Coder 480B, DeepSeek V3.2, Kimi K2 Instruct, Devstral 2

- 2025년 5월부터 실행을 차례로 모았다. 원문은 결과를 "a controlled snapshot"으로 해석하라고 적는다.
- 별도로, 실행 도중 실패를 감지하는 실험(prefix monitor)에는 Claude Sonnet 4.6을 썼다. 7종에는 들어가지 않는다.

## 2. 스캐폴드 3종 (원문 표기)
- **MiniSWE**: SWE-agent의 가벼운 인터페이스를 따른다.
- **OpenHands**: 플랫폼형 구조이고 도구 지원이 넓다.
- **Terminus2**: Terminal-Bench의 기준(reference) 에이전트다. tmux 기반 터미널 인터페이스를 쓴다.

Claude Code, Codex, Gemini CLI는 연구 동기를 설명하는 부분에서 사례로만 나오고, 실험 대상은 아니다.

## 3. 벤치마크와 과제 선정
- **Terminal-Bench**: 사람이 만든 과제 240개로 소개된다. 인용은 Merrill et al., "Terminal-bench: Benchmarking agents on hard, realistic tasks in command line interfaces", ICLR 2026.
- **버전**: 원문에 "1.0"이나 "2.0" 같은 버전 표기는 없다. 과제 수 240만 나온다.
- **89과제 선정 방식**: 전체에서 고른 일부다.
  - 240과제 × 21조합 = 5,040회가 이론상 최대다.
  - 정상 종료된 실행은 3,843개였다.
  - 21조합이 모두 갖춰진 과제만 남기니 89과제가 됐다(89 × 21 = 1,869).
  - 여기서 실행이 실패한 75개를 빼서 1,794개가 됐다.
  - 즉 과제 난이도나 주제로 고른 것이 아니라, 모든 조합이 갖춰진 과제만 남긴 결과다.
- **데이터 출처**: 71.4%는 선행 연구가 공개한 궤적을 다시 썼다(CodeTracer, Li et al., arXiv:2604.11641). 28.6%는 저자들이 Harbor로 같은 프로토콜에 따라 직접 생성했다.

(위키 외, 일반 지식 — 검증 필요) Terminal-Bench 2.0도 과제 수가 89개로 알려져 있다. 하지만 이 논문의 89는 위 필터링 결과이므로 2.0과 같은 과제 집합이라고 볼 근거는 원문에 없다. 출처 줄에는 "Terminal-Bench (240과제 중 21조합이 모두 갖춰진 89과제)"처럼 쓰는 편이 안전하다.

## 출처 줄 예시
Zhao et al. 2026 (arXiv:2607.09510): Terminal-Bench 89과제, 7개 모델(Claude Sonnet 4, GPT-5, Gemini 2.5 Pro, Qwen3 Coder 480B, DeepSeek V3.2, Kimi K2 Instruct, Devstral 2) × 3개 스캐폴드(MiniSWE, OpenHands, Terminus2), 궤적 1,794개
