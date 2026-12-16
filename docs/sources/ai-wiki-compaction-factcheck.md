# ai-wiki 답변 사본: Compaction 쪽 사실 확인 (2026-12-16)

"AI Agent 구성요소" 덱 53쪽 "Compaction 개념"에 넣은 주장 6개를 ai-wiki 세션에 확인 요청한 답의 요약 사본입니다.

## 근거

- Anthropic, "Effective context engineering for AI agents" (2025-09-29), "Compaction" 절 첫 세 문단. 위키 원문 사본(2026-10-06 보관) 기준.
- Claude Code 문서 "How Claude Code works"(code.claude.com/docs/en/how-claude-code-works). 위키 정리(2026-11-18 조사) 기준.

## 결과

1. 정의(한도에 가까워진 대화를 요약하고 그 요약으로 새 context window를 시작): 원문과 일치. 같은 문단은 compaction을 context engineering의 "first lever"라고도 함.
2. 남기는 것(결정 사항 · 미해결 문제 · 구현 세부)과 버리는 것: 일치. 다만 원문은 "redundant tool outputs or messages"라 "지난 메시지"는 원문보다 넓음 → "중복된 Tool 결과나 메시지"로 고침. 이 내용은 일반 원칙이 아니라 Claude Code 구현 예시.
3. "요약 + 최근 접근 파일 5개": 원문에 있음. 대상은 최근 대화가 아니라 최근 접근한 파일 → 막대의 칸 이름을 "최근 접근 파일"로 고침. 현재 Claude Code 문서도 compaction 뒤 최근 파일 5개를 다시 읽는다고 적음.
4. Claude Code 자동 · 수동: 대체로 맞음. 기본 설정은 한도에 "도달하면" 자동 실행, 임계값은 `/autocompact <tokens>`로 바꿀 수 있음. 수동은 `/compact [focus]`. → "한도에 도달하면 (임계값 설정 가능)"으로 고침. 버전마다 바뀔 수 있어 발표 직전 재확인 권장.
5. 위험(지나친 compaction은 나중에야 중요성이 드러나는 미묘한 context를 잃을 수 있음): 원문과 일치 → "나중에야 중요해지는 세부 context 누락"으로 고침.
   - Raj et al. 2026(arXiv:2607.28802) 예시 E4의 이메일 삭제 사례는 "공개된 사고 보고서가 원인을 compaction의 'do not act' 지시 누락으로 본다"고 인용할 뿐이고, 실행 기록이 없어 모델 쪽 원인과 구분되지 않는다고 명시함. 단정하지 말 것.
   - 관련 측정 연구: 위키 페이지 lost-in-compaction-side-constraint-loss-wang-2026, compaction-cliff-long-running-agent-memory-zerhoudi-2026(Claude Code `/compact`에서 안전 규칙이 1회 압축 뒤 53%, 5회 뒤 10%만 남음).
6. 출처 표기: 권장 "Anthropic, Effective context engineering for AI agents (2025-09-29) · Claude Code 문서: How Claude Code works (compaction, /compact)". 쪽 공간 때문에 덱에는 줄여 씀.

## 변경 이력

- 2026-12-16: 문서 작성
