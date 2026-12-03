# 하니스 기능 구현 근거

[harness-user-features.md](harness-user-features.md)의 기능 범주 15개를 하니스 8곳의 소스 코드로 확인할 수 있는지 조사한 기록입니다. 2026-12-02 사용자 요청으로 ai-wiki 요청 34에 물었고, 결과는 화이트보드 "하니스 기능 구현 근거"(https://claude.ai/artifact/8qipePwRe2TaHV4LBe6z6B)에 그렸습니다.

## 근거를 읽을 때

- Claude Code(CC)와 Antigravity(AG)는 소스가 비공개라 공식 문서로만 확인했습니다(중). Claude Code는 유출 코드를 쓰지 않았습니다(사용자 지시가 아니라 이 요청에서 정한 조건).
- Grok Build는 위키 밖 웹 조사입니다. 코드는 통합 전 1.0.45이고, 통합 뒤 2.x는 문서만 있습니다.
- 나머지 다섯 곳(Codex, opencode, Pi, Hermes, OpenClaw)은 위키가 코드를 읽었지만 실행하지는 않았습니다.
- 판정: 코드(소스에서 구현 위치 확인), 문서(소스 비공개, 문서로만), 일부, 불가(코어에 없음, 예제 · 서드파티뿐), –(위키에 없음).

## 소스 공개 여부

| 하니스 | 저장소 | 라이선스 | 읽은 시점 | 공개 범위 |
|---|---|---|---|---|
| Claude Code | anthropics/claude-code | 위키에 없음 | 52dd3a1 (2.1.327) | 비공개. README, CHANGELOG, 내장 mods 6개 TS, 예제만 |
| Codex | openai/codex | Apache-2.0 | 4389a526d5 | 전체(codex-rs, crate 약 150개) |
| Antigravity | google-antigravity/antigravity-cli, antigravity-sdk-python | CLI 표기 없음, SDK Apache-2.0 | CLI 1.5.11, SDK 0.1.23 | 비공개. SDK는 컴파일된 바이너리 래퍼 |
| Grok Build | xai-org/grok-build | Apache-2.0 | 1.0.45 (2026-09-29) | 1.0.45 전체(crate 103개). 2.x 소스 없음 |
| opencode | anomalyco/opencode | 위키에 없음 | 79bd2c6f11 (2.3.0) | 전체 |
| Pi | earendil-works/pi | MIT | f6d0c2f9b6 (1.5.2) | 전체 |
| Hermes | NousResearch/hermes-agent | 위키에 없음 | 0e8e421640 | 전체 |
| OpenClaw | openclaw/openclaw | MIT | 9d6f4a94ad (2026.11.5) | 전체(채널 어댑터는 읽지 않음) |

## 범주 × 하니스 판정

| 범주 | CC | Codex | AG | Grok | opencode | Pi | Hermes | OpenClaw |
|---|---|---|---|---|---|---|---|---|
| 세션 재개 · 포크 | 문서 | 코드 | 문서 | 코드 | 코드 | 코드 | 일부 | 일부 |
| 되돌리기 · 체크포인트 | 문서 | – | 일부 | 일부 | 코드 | 일부 | – | – |
| context 압축 · 보기 | 문서 | 코드 | 문서 | 코드 | 코드 | 코드 | 코드 | 코드 |
| 모델 · 비용 | 문서 | 코드 | 문서 | 코드 | 일부 | 코드 | 코드 | 코드 |
| 권한 모드 · 승인 | 문서 | 코드 | 문서 | 코드 | 코드 | 일부 | 코드 | 코드 |
| Plan 모드 | 문서 | 일부 | 문서 | 코드 | 코드 | 불가 | 일부 | – |
| /goal 자율 지속 | 문서 | 코드 | 문서 | 코드 | 코드 | 불가 | 코드 | 코드 |
| 스케줄 · 자동화 | 문서 | – | 문서 | 코드 | 일부 | – | 코드 | 코드 |
| 멀티에이전트 | 문서 | 코드 | 문서 | 코드 | 코드 | 불가 | 코드 | 코드 |
| MCP | 문서 | 코드 | 문서 | 코드 | 코드 | 코드 | 코드 | 코드 |
| Skills · plugin | 문서 | 코드 | 문서 | 코드 | 코드 | 코드 | 코드 | 코드 |
| Hooks | 문서 | 코드 | 문서 | 코드 | 코드 | 코드 | 코드 | 코드 |
| 사이드 질문 · steering | 문서 | 일부 | 문서 | 코드 | 일부 | 일부 | 일부 | 일부 |
| 리뷰 · 검증 명령 | 문서 | 코드 | 문서 | 일부 | 코드 | – | 일부 | 일부 |
| 다른 하니스에서 옮겨 오기 | 문서 | 일부 | 문서 | 코드 | 일부 | 일부 | 일부 | 코드 |

## 범주별 구현 위치 (코드로 확인한 것)

- 세션: Codex cli/src/main.rs · rollout/ · thread-store/(JSONL + SQLite). Grok session/fork.rs · persistence.rs(~/.grok/sessions/.../updates.jsonl). opencode session/projector.ts(SQLite 이벤트 로그, 재시작 시 최대 10회 자동 재개). Pi core/session-manager.ts(JSONL 트리, 엔트리 12종).
- 되돌리기: opencode snapshot.ts(별도 side git). Grok workspace/session/checkpoint.rs · checkpoint_store.rs(프롬프트별 파일 스냅샷, git HEAD · index 복원, rewind_to RPC). Pi는 트리 분기, 파일은 예제 git-checkpoint.ts.
- 압축: Codex core/src/compact*.rs · async_compaction.rs(min(설정, 90%), 투기적 비동기). Grok session/compaction.rs · two_pass.rs(85%, 2-pass). opencode session/compaction.ts(창의 15% 버퍼). Pi compaction/compaction.ts(창 − 16384, 최근 20k 유지). Hermes context_compressor*.py(50%, 512K 미만은 75%). OpenClaw compaction-threshold.ts · preemptive-compaction.ts.
- 모델 · 비용: Codex models-manager/models.json · rollout_budget.rs. Grok usage_file.rs. Pi virtual-models.ts · cache-stats.ts. Hermes auxiliary_client.py. OpenClaw failover-policy.ts.
- 권한: Codex guardian/ · execpolicy/(Starlark prefix_rule). Grok permission-rules/ · permission/grants.rs · auto_mode/. opencode core/permission.ts(마지막 매치 우선, 무인 실행에서 ask → deny). Hermes approval.py · approval_smart.py(HARDLINE은 YOLO에서도 불가). OpenClaw exec-auto-reviewer.ts · turn-taint.ts.
- Plan: Grok plan_mode.rs(PlanModeTracker, plan.md만 편집). opencode plugin/plan.ts.
- /goal: Codex ext/goal · continuation.md. Grok goal_evaluator · goal_classifier · goal_tracker · goal_strategist.rs(검증자 3명 과반, 최대 10회). opencode plugin/goal.ts · judge.txt(최대 50라운드). Hermes goals.py(셸 게이트 + judge, 기본 20턴). OpenClaw goal-continuation.ts.
- 스케줄: Grok tools/scheduler/(최소 60초, 7일 만료). Hermes cron/ · loops.py · heartbeat.py.
- 멀티에이전트: Codex core/agent/ · multi_agents*(세션당 6, 깊이 1). Grok agent/subagent/ · session/workflow/. opencode tool/plugin/subagent.ts. Hermes delegate_tool*.py(깊이 1, 동시 10). OpenClaw agent-limits.ts · subagents/swarm/(깊이 5, 동시 8).
- MCP: Codex rmcp-client/. Grok xai-grok-mcp · mcp_dispatcher.rs(search_tool · use_tool). opencode core/mcp/. Pi packages/mcp. Hermes mcp_tool*.py.
- Skills · plugin: Codex plugin/manifest.rs(.codex-plugin과 .claude-plugin). Grok plugin-marketplace.
- Hooks: Codex ClaudeHooksEngine(이벤트 14개). Grok hooks/event.rs(15개, fail-open). opencode plugin/hooks.ts(21개). Pi extensions/types.ts(41개). Hermes VALID_HOOKS(48개). OpenClaw 플러그인 훅 43개 + 내부 훅 15개.
- 사이드 질문 · steering: Grok extensions/btw.rs · xai-prompt-queue. opencode session/inbox.ts. Pi agent-loop.ts(steeringMode). OpenClaw agent-loop-steering.ts.
- 리뷰: Codex tasks/review.rs(REVIEW_PROMPT, 구조화된 findings). Hermes verification_stop.py(최대 3회 넛지).
- 옮겨 오기: Grok claude_import.rs · external-agent-migration/ · foreign-sessions/. OpenClaw extensions/migrate-claude · migrate-hermes. Codex core-plugins/manifest.rs. opencode instruction-discovery.ts. Pi resource-loader.ts. Hermes prompt_builder.py · shell_hooks.py.

## 구현 방식이 갈리는 지점 (ai-wiki 정리)

- 세션 저장: JSONL(CC, Pi, Grok) / SQLite(opencode, Hermes, OpenClaw), Codex는 둘 다. 포크: 대화만(AG, Pi) / worktree까지(CC, Grok).
- 되돌리기: 파일까지(CC 편집 전 스냅샷, opencode side git, Grok 코드의 프롬프트별 스냅샷) / 대화만(AG, Grok 문서, Pi). Grok은 코드와 문서가 어긋납니다.
- 압축 시점: 비율(Codex 90%, Grok 85%, OpenClaw 75%, Hermes 50%) / 고정 예약분(Pi, opencode). 요약을 미리 계산(Codex, opencode, Grok).
- 비용 단위: 달러(CC SDK), 스레드 트리(Codex), goal 토큰(Grok, OpenClaw). 모델 카탈로그가 하니스 동작까지 정하는 것은 Codex뿐.
- 권한 최종 판정: 분류기 · 리뷰어 모델(CC, Grok auto, AG Auto, Codex Guardian, Hermes smart, OpenClaw) / 사람(opencode, Hermes manual) / 코어에 없음(Pi). 규칙은 deny 우선(CC, AG, Grok) / 마지막 매치 우선(opencode). 분류기 실패 시 거부(CC), ask(OpenClaw), 상위 보고(Hermes).
- Plan: 계획 파일만 편집(Grok, opencode) / 읽기 전용(CC, Codex). 계획 아티팩트 코멘트는 AG뿐.
- /goal 완료 판정: 작업 모델(Codex, OpenClaw, AG) / 별도 모델(CC) / 도구 없는 리뷰어(opencode) / 셸 게이트 + judge(Hermes) / 검증자 3명 과반(Grok). 위치: Stop 훅(CC, AG), idle 훅 · 확장(Codex, opencode, Pi 서드파티), 코어(Hermes, OpenClaw, Grok).
- 스케줄: 세션 안 타이머(CC /loop, Grok, Hermes, AG) / 프로세스 밖 · 클라우드(CC RemoteTrigger, Hermes cron, AG App, Grok 2.x cloud send).
- 멀티에이전트 깊이: 1(Codex, opencode, Hermes), 3(CC), 5(OpenClaw). 스크립트 조율(CC Workflow, AG Python, Grok rhai → 2.x JS).
- MCP 지연 로딩: 검색 메타 도구(CC, Codex, Grok, Hermes) / 디스크 캐시(AG) / Code Mode(opencode, Pi). MCP 서버까지 코어에 둔 것은 OpenClaw.
- Skills: 모두 SKILL.md. Claude 플러그인 경로 호환(Codex, AG, Grok, opencode). 에이전트가 skill을 씀(Hermes, OpenClaw).
- Hooks: 셸 JSON(CC, Codex, AG, Grok, Hermes 셸 훅) / 프로세스 안 TS · Python(opencode, Pi, OpenClaw, Hermes 플러그인). 실패 시 진행(Grok, Hermes), 일부 차단(OpenClaw).
- 사이드 질문: 도구 없는 /btw(CC, AG, Grok) / steering 큐만. 반영 시점이 다음 단계(opencode, Codex), 시작 전 호출 건너뜀(OpenClaw), 도구 결과 뒤(Hermes).
- 리뷰: 전용 명령(CC, Codex, opencode, AG UI) / 넛지 · 훅(Hermes, OpenClaw) / 워크플로(Grok).
- 옮겨 오기: 전용 명령(CC, AG, Grok, OpenClaw) / 파일 호환 읽기(Codex, opencode, Pi, Hermes). 세션 메타데이터까지 읽는 것은 Grok.

## 변경 이력

- 2026-12-02: 문서 작성. ai-wiki 요청 34 답으로 소스 공개 여부, 범주 × 하니스 판정, 범주별 구현 위치, 갈리는 지점을 정리하고 화이트보드에 그림
