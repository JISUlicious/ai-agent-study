# ai-wiki 답변 사본: "AI Agent 구성요소" 덱 63쪽 Goal loop 판정 방식

2026-12-16 ai-wiki 세션에 63쪽 '목표 조건 판정' 칸 문구("매 턴 끝에 판정 모델이나 검사 코드로 판정")의 근거를 물은 답을 요약해 옮깁니다. 위키 페이지 이름은 `wiki/` 아래 페이지입니다.

## 1. Claude Code hook의 command · prompt 방식

- prompt 방식은 확인됨: Claude Code 문서가 /goal을 "a wrapper around a session-scoped prompt-based Stop hook"으로 설명(claude-code-public-surface-study-2026, code.claude.com/docs/en/goal).
- command 방식과 exit code 2는 간접 근거만 있음: OpenHands 코드가 exit code 2를 Claude Code hook 규약으로 인용(agent-harness-code-study-2026-11).
- `decision:block`은 위키에 근거 없음.

## 2. Ralph loop

- 원래 Ralph는 Bash 반복문 `while :; do cat PROMPT.md | claude-code ; done`(Huntley, 2025-07-14). 완료 확인이 없음("no built-in exit condition").
- Anthropic `ralph-wiggum` 플러그인(2025-11-16)이 Stop hook으로 종료를 막고 completion-promise 문자열과 최대 반복 횟수를 씀. 2026-01-06에 `ralph-loop`로 이름이 바뀜.
- completion promise는 코드로 문자열 일치를 확인하지만, 문자열은 작업 모델이 출력하므로 사실상 자기 보고. 테스트 같은 결과 검사가 아님.
- 근거: ralph-wiggum-software-engineer-huntley-2025, goal-command-lineage-repos-2026.

## 3. 제품별 /goal 판정 방식

작은 판정 모델을 쓰는 제품은 Claude Code뿐입니다(agent-goal-loops-extension-docs-2026, goal-command-lineage-repos-2026, opencode-codebase-study-2026).

| 제품 | 판정 방식 |
| --- | --- |
| Claude Code (2.1.139) | 작은 빠른 모델이 매 턴 끝에 대화 기록만 보고 판정. 도구는 쓰지 않음 |
| Hermes | 셸 quality gate를 먼저 실행하고, 보조 judge 모델이 판정. 코드 검사 옵션이 있는 제품 |
| Codex CLI (0.128.0) | 별도 판정 모델 없음. 작업 모델이 증거를 감사한 뒤 `update_goal`로 complete 선언 |
| OpenClaw | 작업 모델이 `update_goal`로 선언하거나 사용자가 `/goal complete`. 판정 모델은 확인 안 됨 |
| opencode | 도구 없는 reviewer 요청이 done · continue · blocked · paused · wait 중 하나를 돌려줌, 최대 50라운드. reviewer 모델 크기는 위키에 없음 |

ai-wiki 제안: "판정 모델이나 검사 코드"는 Codex · OpenClaw의 자기 판정이 빠져 정확하지 않음. "판정 모델 · 작업 모델 자신 · 검사 코드 중 하나로 판정" 같은 문구를 제안.

## 덱 반영

칸 문구는 "매 턴 끝에 판정 모델이나 검사 코드로 판정"으로 정했다가, 같은 날 사용자 지시로 "매 턴 끝에 판정 모델이나 코드로 판정"으로 줄였습니다. 작업 모델의 자기 판정은 사용자 판단으로 같은 그림의 Planning · Tasks(남은 단계 확인) 칸에 담긴다고 보고 따로 넣지 않았습니다.

## 변경 이력

- 2026-12-16: 처음 작성
- 2026-12-16: 덱 반영 문구를 "판정 모델이나 코드"로 갱신
