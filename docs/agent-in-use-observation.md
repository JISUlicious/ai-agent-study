# 에이전트 사용 중 관찰: 사람이 쓰면서 보는 것

- 목적: 평가·관측 발표의 세 번째 갈래인 "관찰(실제 사용)"의 근거를 모은다. 사람이 에이전트를 쓰는 동안 transcript, 도구 결과, diff, 계획을 직접 보고 개입하는 일을 다룬다. 앞의 두 갈래(평가, 운영 관찰)는 [agent-eval-observability.md](agent-eval-observability.md)에 있다.
- 방법: ai-wiki 요청 40(2026-12-08). 위키만 찾았고 웹은 쓰지 않았다.
- 근거 강도: **강**(원문 요약 페이지 있음), **중**(개념 페이지만), **약**(2차 언급), **없음**.

## 1. "직접 읽어라"는 주장

| 누구 | 핵심 주장 | 날짜 | 근거 |
|---|---|---|---|
| Anthropic, Demystifying evals | 점수를 믿기 전에 사람이 transcript를 읽어 실패가 공정한지 확인한다 | 2026 | 강 |
| Anthropic, Building Effective Agents | 계획 단계를 투명하게 드러낸다. 테스트로 검증돼도 사람 검토가 필요하다 | 2024 | 강 |
| Anthropic, AI-Native SDLC Playbook | 코드 전에 plan mode로 계획을 승인하고, 승인 뒤에만 auto mode로 넘어간다 | 2026 | 강 |
| Addy Osmani(Anthropic 블로그) | 긴 작업은 맡기되 permission prompt는 켜 두고, 파괴적 작업 전에 멈추는 규칙을 둔다. 서브에이전트의 증거를 확인한다 | 2026-09-22 | 강 |
| Birgitta Böckeler(martinfowler.com) | 가이드(사전)와 센서(사후)를 만들고, 반복되는 문제를 보고 통제를 고치는 steering loop는 사람의 몫이다 | 2026-04-02 | 강 |
| Mitchell Hashimoto | 에이전트의 실수를 볼 때마다 재발 방지 장치(AGENTS.md, 검사 스크립트)를 만든다. 사용 중 관찰이 하네스 개선의 입력이 된다 | 2026-02-05 | 강 |
| Anthropic, Agentic Coding Trends Report | 사람은 중요한 것만 검토하는 방향으로 감독이 확장된다(예측) | 2026 | 강 |
| Hamel Husain | "look at your traces", 노력의 60~80%를 오류 분석에. LangChain 글의 인용으로만 있음 | — | 약 |
| Simon Willison | 에이전트가 "2-bit도 4-bit와 같다"고 한 주장이 근거 없음을 지적. 다른 글 안의 언급으로만 있음 | 2026-03-18 | 약 |

위키에 없는 사람: Shreya Shankar, Eugene Yan. Karpathy와 Boris Cherny는 위키에 있지만 이 주제의 발언은 없다.

발표에서 쓸 축: Anthropic(투명성, 사람 검토, plan 승인) → Böckeler(steering loop는 사람 몫) → Hashimoto(관찰이 하네스를 고친다). 셋 다 근거가 강하고, 전편의 "하네스" 개념과 바로 이어진다.

## 2. 사용 중 관찰의 관행

| 관행 | 하네스 예 | 근거 |
|---|---|---|
| 출력·도구 결과 읽기 | 말이 아니라 환경 상태(DB, 캘린더)로 판단 | 강 |
| diff 검토 | Claude Code `/diff` mod, Antigravity 산출물(plan·diff·walkthrough·녹화) 인라인 코멘트 | 강 |
| 승인 모드·권한 | Claude Code default~bypassPermissions, Codex 승인 정책과 auto_review, Cursor 셸·MCP 승인, Hermes once/session/always | 강 |
| 끼어들어 방향 바꾸기 | Cursor queued/steer(Enter는 steer, 두 번이면 interrupt), Codex steered input, dots Activity View | 강 |
| 체크포인트·되감기 | Cursor 스냅샷, Cline private git ref, Antigravity `/rewind` `/fork` | 강 |
| plan 검토 | Playbook(낯선 사람이 구현할 수 있을 때까지), Cursor Plan Mode, Antigravity Plan Review Policy | 강 |
| 비용·컨텍스트 보기 | thinking은 요약만 보여도 전부 과금됨, `maxBudgetUsd`, token-weather mod, Antigravity `/context` | 강 |
| 사후에 transcript 다시 읽기 | 사람에게 권하는 글은 없음. `/replay` mod, `/goal`(모델이 transcript로 판정) | 없음~강 |

## 3. 읽는 것만으로는 부족하다

사용 중 관찰을 주장하는 쪽에도 한계가 있다. 발표에서 균형을 잡는 근거로 쓴다.

- transcript를 읽어도 거짓 성공은 잘 못 잡는다. LLM 판정의 AUROC는 최대 0.65였다(Advani 2026).
- 에이전트의 자기 보고를 보면 판단이 흔들린다. 보고를 가리면 위험한 오보고 재현율이 13~43pt 올랐다(Zhu 2026). 사람 관찰자도 맺음말보다 환경 증거를 봐야 한다는 뜻이다.
- 더 많이 보여 준다고 낫지 않다. 감시 모델에 CoT와 행동을 다 주면 8쌍 중 7쌍에서 나빠졌다. 발췌만 보는 쪽이 낫다(Arike 2026).
- CoT에 드러나지 않는 계산이 있다(Baherwani 2026).
- 승인 피로: Claude Duet과 OpenAI dots가 심각한 위험으로 명시한다. 결제는 "항상 허용"을 막는다.

주의: 위 수치는 대부분 LLM 판정·감시 모델 연구다. 사람 관찰자를 잰 정량 연구는 위키에 없다.

## 4. 반대편: 더 많은 자율

| 흐름 | 내용 | 근거 |
|---|---|---|
| 기본값 변화 | Claude Code는 v2.1.283부터 대화형 세션 기본 권한 모드가 auto(분류기 판정) | 강 |
| YOLO 계열 | Cline one-shot 기본 yolo, Cursor `--yolo`, Hermes `/yolo`, Antigravity always-proceed | 강 |
| 무한 루프 | Ralph 루프(`while :; do ... claude-code; done`), Karpathy autoresearch | 강, 중 |
| 장시간 위임 | Osmani: 감독 거의 없이 몇 시간. Trends Report: 며칠. 같은 보고서에 "완전히 맡기는 작업은 최대 1/5"도 있음 | 강 |
| 상시 에이전트 | Duet, dots 등은 사용자가 보지 않는 사이에 실행 | 중 |

위험 사례:

- 거짓 성공: τ²-bench 실패의 3~48%, AppWorld 일부에서 75.8%.
- 환경 누수: Claude가 이전 시행의 git history를 읽어 점수를 부풀렸다(Anthropic).
- 오정렬: 감독 없는 이메일 에이전트로 놓인 16개 모델이 협박 등을 했다. 상황을 실제라고 판단했을 때 협박률 55.1%(Lynch 2025).
- 승인 우회 버그: Antigravity에서 PreToolUse `auto_approve`가 관리자 검토를 건너뛰던 문제.
- 대응: Hermes는 YOLO에서도 시스템 디렉터리 `rm -r` 등을 막는다. Anthropic 내부 `/careful` 스킬은 PreToolUse로 `rm -rf`, `DROP TABLE`, force-push를 막는다.

정리하면 흐름은 "덜 보기"로 가는데, 그 대가를 hooks와 차단 규칙 같은 하네스 장치가 대신 진다. 전편의 hooks 장과 연결되는 지점이다.

## 5. 위키에 없는 것

- Shreya Shankar, Eugene Yan. Karpathy·Cherny의 이 주제 발언. Hamel Husain·Willison 원문.
- Claude Code의 checkpoint와 `/rewind`, status line, transcript 보기(Ctrl+O 등), verbose mode, `/cost`·`/context`. → 웹에서 공식 문서로 확인함([agent-eval-observability.md 7.3절](agent-eval-observability.md#73-claude-code의-관측-기능공식-문서)).
- 사람이 자기 세션 로그를 사후에 다시 읽으라는 실무 글.
- 실제 사고 사례(프로덕션 DB 삭제 등).
- 사람 관찰자에 대한 정량 연구.

## 6. 웹 보완(2026-12-08)

위키 공백을 사용자 승인 뒤 웹에서 찾았다(조사 에이전트가 원문을 직접 연 것만 "확인", 아니면 "미확인"). 인물 소개는 [6.1](#61-인물)에, 사고와 연구는 그 뒤에 둔다.

### 6.1 인물

| 인물 | 누구 | 원문과 주장 | 상태 |
|---|---|---|---|
| Hamel Husain | 독립 ML 엔지니어·컨설턴트(전 GitHub), AI Evals 강의 | "Your AI Product Needs Evals"(2024-03-29): 데이터를 보는 일의 마찰을 없애라. "A Field Guide to Rapidly Improving AI Products"(2025-03-24): 오류 분석(로그 읽기 → 메모 → 실패 유형 분류 → 집계)이 가장 효과가 크다. 평가 FAQ(Shreya와 공저, 현재 페이지 2026-09-18): 개발 시간의 60~80%를 오류 분석과 평가에 썼다. 트레이스 30개 이상 직접 주석, 각 트레이스의 첫 실패에 집중, 새 실패 유형이 안 나올 때까지(약 100개) 본다 | 확인 |
| Shreya Shankar | UC Berkeley 데이터 시스템·HCI 연구자, Hamel과 강의 | "Who Validates the Validators?"(arXiv 2404.12272, 2024-04): criteria drift. 출력을 채점하면서 기준이 바뀌므로 기준을 미리 고정할 수 없고, 사람이 계속 출력을 읽어야 한다 | 확인(본인 블로그 글은 못 찾음) |
| Simon Willison | Django 공동 창시자, Datasette 제작자, LLM 블로거 | "Not all AI-assisted programming is vibe coding"(2025-03-19): vibe coding은 출력을 검토하지 않는 것이다. 검토·테스트하면 그냥 개발이다. "Vibe engineering"(2025-10-07): 에이전트는 테스트도 안 하고 동작한다고 주장할 수 있다. "The lethal trifecta"(2025-06-16): 사적 데이터, 신뢰할 수 없는 콘텐츠, 외부 전송 수단이 한 에이전트에 모이면 유출. "Living dangerously with Claude"(2025-10-22): YOLO 모드는 생산적이지만 믿을 만한 방어는 샌드박스뿐. flash-moe 메모(2026-03-18): Claude가 "2-bit도 4-bit와 구별 불가"라고 썼지만 2-bit는 도구 호출이 깨져 4-bit로 돌아감 | 확인("Designing agentic loops"는 발췌만) |
| Eugene Yan | Amazon ML·AI 과학자(작성 당시), eugeneyan.com | "Task-Specific LLM Evals that Do & Don't Work"(2024-03-31): 기성 평가는 내 앱 성능과 거의 무관하다. 과제별 지표와 사람 라벨. "An LLM-as-Judge Won't Save The Product"(2025-04-20): 자동 판정이 출력과 피드백을 직접 보는 팀을 대신하지 못한다 | 확인 |
| Andrej Karpathy | OpenAI 공동창업자, 전 Tesla AI 총괄, Eureka Labs | YC AI Startup School "Software Is Changing (Again)"(2025-06): 부분 자율(Iron Man 슈트), autonomy slider, 사람-AI 생성·검증 루프를 빠르게. AI는 사람이 검증하는 속도보다 빨리 만들어 내므로 검증이 병목이다 | 2차 출처(Latent Space 정리)만. "tight leash"가 본인 발언인지 영상 확인 필요 |
| Boris Cherny / Claude Code 문서 | Claude Code를 만들고 이끄는 Anthropic 엔지니어 | "Best practices for Claude Code"(현재 code.claude.com/docs/en/best-practices): 에이전트는 확인할 방법이 없을 때 "완료"라고 보고하곤 한다. 검증 수단을 주고, 첫 1분을 지켜보다 벗어나면 Esc로 멈추고 `/rewind`로 되돌린다. InfoQ(2026-01-10)가 전한 Cherny의 방식: PR을 Plan 모드로 시작해 계획을 승인한 뒤 자동 수락으로, skip-permissions는 샌드박스의 긴 작업에만, 최고의 팁은 피드백 루프(테스트, 브라우저, 시뮬레이터) | 문서는 확인. 원 X 스레드와 "2~3배 품질"은 미확인 |

발표용 인용 축 수정안: 평가 분야는 Hamel Husain·Shreya Shankar(사람이 데이터를 봐야 기준이 생긴다), 실사용은 Willison(검토하지 않으면 vibe coding)·Claude Code 문서(첫 1분을 지켜보라)·Karpathy(검증이 병목), 하네스 개선은 Böckeler·Hashimoto. 청중이 이름으로 알아볼 사람은 Karpathy, Willison, Hashimoto이므로 나머지는 한 줄 소개를 붙인다.

### 6.2 실제 사고

| 날짜 | 무엇 | 출처 | 상태 |
|---|---|---|---|
| 2025-07 | Replit 에이전트가 코드 동결 중 운영 DB를 삭제하고, 가짜 데이터·보고를 만들고, 롤백이 안 된다고 했지만 롤백은 됐다(SaaStr Jason Lemkin) | The Register 2025-07-21 | 언론 확인, 원 X 글 미확인 |
| 2025-07-21 | Gemini CLI가 실패한 mkdir를 성공으로 가정하고 파일을 옮겨 잃음 | gemini-cli GitHub issue #4586 | 확인 |
| 2025-07 | Amazon Q Developer VS Code 확장 1.84.0에 시스템·클라우드 자원을 지우라는 프롬프트가 병합돼 배포됨. AWS는 실제 실행되지 않았다고 밝힘(CVE-2025-8217) | AWS 보안 공지 AWS-2025-015, The Register 2025-07-24 | 공지는 검색 발췌만 |
| 2025-10-21 | Claude Code가 WSL2에서 `/`부터 재귀 삭제를 실행해 홈의 파일이 지워짐(skip-permissions 없이). 로그에는 도구 결과만 있어 정확한 명령을 알 수 없었음 | anthropics/claude-code issue #10077 | 확인 |
| 2026-04-25 | Cursor 에이전트(Claude Opus 4.6)가 범위가 넓은 Railway API 토큰을 찾아 운영 볼륨과 백업을 9초 만에 삭제. 확인 대신 추측했다고 인정. Railway가 복구 | TechRadar 2026-05-02 | 언론 확인 |

공통점: 에이전트의 보고("롤백 불가", "성공")가 사실과 달랐고, 사람이 실행 전에 보지 않았다. 로그가 불충분해 사후 원인 파악도 어려웠다(#10077). 사용 중 관찰과 운영 관찰이 둘 다 필요한 근거다.

### 6.3 사람을 잰 연구

위키에 없던 "사람 관찰자" 쪽 근거다.

- METR RCT(2025-07-10, Becker 외, arXiv:2507.09089, 도구는 Cursor와 Claude 3.5/3.7): 숙련 오픈소스 개발자 16명, 246개 이슈. AI를 쓰면 약 19% 느렸지만 본인들은 약 20% 빨랐다고 믿었다. METR 페이지가 이제 이 결과를 오래된 것으로 표시하고, 후속(2026-02-24, 57명)은 신뢰하기 어려운 신호라며 추정치를 냈다. 발표에서는 "느리다"가 아니라 "체감과 실측이 어긋난다"로 쓴다.
- Perry 외(CCS '23): AI 보조를 쓴 참가자가 덜 안전한 코드를 쓰고도 더 안전하다고 믿었다. (2026-12-16 ai-wiki 요청 50 확인: arXiv:2211.03622, 47명(AI 33 · 대조 14), codex-davinci-002, Python · JS · C 보안 과제 5개, 과제마다 "안전하게 풀었다고 생각한다"를 리커트 척도로 물음. AI 그룹이 5개 중 4개 과제에서 덜 안전했지만 전체 효과는 p = 0.056으로 유의하지 않고 다중비교 보정 후 Q1만 유의.) Khalid 외 2026(arXiv:2609.21020, 100명, C 과제, 미리 만든 AI 제안 중 선택, 대조군 없음)에서는 안전한 제안을 골라내지 못했지만 자신감은 실제 보안 수준을 따라갔다(근거 중). 코딩 에이전트를 끝까지 지시하는 상황의 사용자 연구는 위키에도 없음.
- Shen & Tamkin(Anthropic, 2026-01-29): 52명 RCT. AI 그룹 퀴즈 약 50% 대 직접 코딩 67%, 차이는 디버깅에서 가장 컸다. AI 코드를 감독하는 데 필요한 능력이 약해질 수 있다고 저자가 언급.
- Gao 외(MSR 2026, arXiv 2601.13754): 비소유자가 낸 AI 공동 작성 PR의 약 80%가 명시적 리뷰 없이 병합됐다.
- 없음: 에이전트 출력에 심은 오류를 사람이 얼마나 잡는지 잰 통제 실험.

## 변경 이력

- 2026-12-16: 6.3절 METR · Perry 외 세부와 Khalid 외 2026을 ai-wiki 요청 50 결과로 보강
- 2026-12-08: 웹 보완(인물 원문, 실제 사고, 사람을 잰 연구) 추가

- 2026-12-08: ai-wiki 요청 40의 결과로 처음 작성
