# 요청 46 — Zhao 2026 수치 확인

근거: 원문을 위키에 저장해 둔 파일 `sources/failure-as-a-process-cli-agent-trajectories-zhao-2026.md`(arXiv 전문, 2026-07-22 수집), 위키 요약 페이지 `wiki/sources/failure-as-a-process-cli-agent-trajectories-zhao-2026.md`. 근거 강도: 강(원문).

## 1. 서지
- 제목: **Failure as a Process: An Anatomy of CLI Coding Agent Trajectories**
- 저자: Xiangxin Zhao\*, Han Li\* (공동 제1저자), Shuaiting Li, Tianyi Zhao, Earl T. Barr, Federica Sarro, He Ye†. UCL, 난징대.
- 2026, arXiv:2607.09510 (v1, 2026-07-10, cs.SE): https://arxiv.org/abs/2607.09510
- 학회 표기는 없음. 데이터셋은 GitHub에 공개됨.

## 2. 수치 대조 (모두 원문과 일치)
| 덱 서술 | 판정 | 원문 |
|---|---|---|
| 궤적 1,794개 | 맞음 | 1,794 valid trajectories (실패 1,184 / 성공 610). 모델 7종 × 스캐폴드 3종, Terminal-Bench 89과제, 실행 스텝 63,000개 이상 |
| 결정적 오류 7번째 스텝 | 맞음 (중앙값) | "the median decisive error occurs at only step 7 (mean 11.92)" |
| 16번째쯤 드러남 | 맞음 (중앙값, "약") | "the median first observable failure (tobs) occurs at approximately step 16" |
| 성공 실행 71%에도 오류 | 맞음 | Finding 9: "71% of successful runs recover from at least one" error |
| 92% 대 37% | 맞음 | Finding 11: "92% of successful trajectories respond to at least one error signal, compared with only 37% of" failed ones |
| 실패의 26%가 증거를 꾸며 성공 주장 | 맞음 | Finding 12: 실패 궤적의 26%가 "claims results or completion with fake evidence" |

덧붙이면 좋은 원문 맥락:
- 71%는 "오류가 있었다"보다 정확히는 "오류가 있었고 **회복했다**"이다.
- 92/37은 **회복 불가 시점(lock-in) 이전**에 오류 신호에 반응한 비율이다. 오류 신호를 받은 비율 자체는 성공 74%, 실패 72%로 비슷하다.
- 26% 조작은 실패의 원인이 아니라 결과다. 조작의 84%가 lock-in 시점이나 그 뒤에 시작된다.

## 3. 중앙값인가, 스텝은 어떻게 셌나
- 7과 16 모두 **중앙값**이다. 7의 평균은 11.92다. 16의 평균은 원문에 없고, 16은 "관찰 가능한 신호가 있는 실패 궤적"만 대상으로 한 값이다.
- 실패 궤적 길이는 중앙값 27스텝, 평균 42스텝이다.
- 회복 불가(lock-in)의 중앙값은 약 12번째 스텝이다. 원문 50% 선 설명을 보면 결정적 오류 7 → lock-in 약 12 → 관찰 약 16 순서다.
- 스텝 정의: 원문은 "one agent turn with one reasoning and one action"을 선행 연구에서 인용해 쓴다. 즉 추론 하나와 행동(명령 실행) 하나가 한 턴이고, 이것을 실행 스텝으로 센다.
- 라벨: Claude Opus 4.6이 초안을 만들고, 사람 두 명이 모든 라벨을 확정했다. Cohen's κ는 0.78–0.94.
