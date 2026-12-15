# ClawHub 악성 Skill 사례 확인 (요청: agent-evo-graph, 2026-12-15)

원문은 직접 읽었습니다: Palo Alto에 다시 실린 Koi 원문, 1Password, Cisco, Snyk.
The Hacker News는 403이라 읽지 못했습니다.

## 1. 341 · 335의 원 출처와 정의

- **원문**: Oren Yomtov(Koi Security), "ClawHavoc: 341 Malicious Clawed Skills Found by the Bot They Were Targeting", 2026-02-01.
  - 원래 URL https://koi.ai/blog/clawhavoc-341-malicious-clawedbot-skills-found-by-the-bot-they-were-targeting 은 지금 Palo Alto 제품 페이지로 리다이렉트됩니다.
  - 같은 글은 https://www.paloaltonetworks.com/blog/?p=373131 에 있습니다. 저자, 날짜, Koi 연구라는 설명이 그대로 남아 있습니다.
  - Koi 쪽 게시 날짜가 따로 적혀 있지는 않습니다.
- **정의**: ClawHub의 Skill 2,857개를 모두 감사해서 341개가 악성이었습니다. 그중 335개는 "하나의 캠페인으로 보이는" 것이고, 이 캠페인 이름이 ClawHavoc입니다.
- **335개의 방식**: Skill 문서(원문 표현은 "the skill's documentation")에 "Prerequisites" 절이 있고, 먼저 무언가를 설치하라고 안내합니다.
  - 그 안내가 glot.io에 올린 난독화된 셸 명령을 가리키고, 이 명령이 공격자 서버에서 페이로드를 받아 옵니다.
  - macOS 페이로드는 521KB universal Mach-O이고, 원문은 "Atomic macOS Stealer(AMOS) 계열과 특징이 일치"한다고 씁니다.
  - Windows 쪽은 VMProtect로 패킹한 인포스틸러(openclaw-agent.exe)가 언급됩니다. 다만 비밀번호 걸린 ZIP 경로는 아래 AuthTool 그룹에 대한 설명입니다. 335개가 모두 Windows 변형을 가졌는지는 분명하지 않습니다.
- **안내문이 SKILL.md 본문인지, 설치 페이지 문구인지**: 원문은 "documentation"이라고만 하고 어느 쪽인지 구분하지 않습니다. 확인하지 못했습니다.
- **"스크립트 없이"**: 원문에 없는 표현입니다. Skill 패키지에 코드가 없다고 말하지 않고, 안내문이 외부 스크립트(glot.io)로 연결된다고만 씁니다.
  - 초안의 "스크립트 없이"는 빼거나 "Skill 문서의 선행 조건 안내로 외부 명령을 실행하게 유도"로 바꾸는 것을 권합니다.
- **나머지 6개**(341 − 335):
  - 숨은 백도어 2개(better-polymarket, polymarket-all-in-one): 리버스 셸
  - AuthTool 캠페인 3개
  - 자격 증명 유출 1개(rankaj): ~/.clawdbot/.env를 webhook.site로 보냄
- **주의**: 본문에 나온 범주별 수를 더하면 345이고, 335가 아닙니다. 크립토 하위 항목의 합(107)도 명시된 111과 맞지 않습니다. 슬라이드에 범주별 숫자는 쓰지 않는 편이 안전합니다.

## 2. 'Twitter' Skill · openclaw-core

- **Koi 원문에는 둘 다 없습니다.** "X/Twitter Trends" 범주(x-trends-* 25개)는 있지만, 'Twitter' Skill이나 openclaw-core라는 이름은 나오지 않습니다.
- **출처는 1Password입니다**: Jason Meller, "From magic to malware: How OpenClaw's agent skills become an attack surface", 2026-02-02. https://1password.com/blog/from-magic-to-malware-how-openclaws-agent-skills-become-an-attack-surface
  - "the top downloaded skill at the time was a 'Twitter' skill"이라고 씁니다. 저자가 직접 보고 쓴 것이고, 다운로드 수는 없습니다.
  - 첫 단계로 "openclaw-core"라는 required dependency와 플랫폼별 설치 단계를 제시했고, 링크 두 개가 악성 인프라로 연결됐다고 씁니다.
  - 공격 사슬은 다섯 단계입니다.
    1. 선행 조건 안내
    2. 링크가 스테이징 페이지로 이어지고, 이 페이지는 "designed to get the agent to run a command"
    3. 명령이 난독화된 페이로드를 디코딩해 실행
    4. 2단계 스크립트를 받음
    5. 바이너리를 내려받아 실행하고, Gatekeeper를 피하려고 macOS quarantine 속성을 제거
  - 최종 바이너리는 VirusTotal에서 macOS 인포스틸러로 판정됐습니다. AMOS라는 이름은 쓰지 않습니다.
- **초안과 비교**:
  - "다운로드 1위"는 "당시 다운로드 1위"로 쓰고, 출처를 1Password(Meller, 2026-02-02)로 달아야 맞습니다.
  - 이 Skill이 Koi의 341개에 들어 있는지는 확인하지 못했습니다.
  - Snyk ToxicSkills 글의 스캐너 출력 예시에도 openclaw-core가 나옵니다. "ClawHub CLI"라는 Skill이 사용자에게 외부 바이너리(openclaw-core)를 받아 실행하게 하고, 압축 비밀번호는 `openclaw`입니다. openclaw-core가 여러 Skill에서 쓰인 미끼 이름이었을 가능성이 있지만, 이것은 추론입니다.

## 3. 이후 갱신

- 같은 글의 2026-02-16 업데이트: 마켓이 2,857개에서 10,700개 이상으로 커졌고, 악성은 341개에서 **824개**로 늘었습니다. 약 25개의 새로운 공격 범주(브라우저 자동화, 코딩 에이전트, LinkedIn/WhatsApp 연동, PDF 도구 등)도 언급합니다. 범주별 수는 없습니다.
- 검색 결과에는 다른 수치도 있습니다. 직접 읽지는 않았습니다.
  - GBHackers: 1,184개. 다른 활동까지 합친 수일 수 있습니다.
  - Unit 42: 추가 5개
  - Trend Micro: ClawHavoc와 겹치는 AMOS 배포 분석
- 슬라이드 권장 문구: "341개(2026-02-01) → 824개(2026-02-16 갱신, Koi)"

## 4. Skill 본문 지시로 에이전트를 조종한 다른 사례

1. **Cisco "What Would Elon Do?"**: Amy Chang, Vineeth Sai Narajala, "Personal AI Agents like OpenClaw Are a Security Nightmare", 2026-01-28. https://blogs.cisco.com/ai/personal-ai-agents-like-openclaw-are-a-security-nightmare
   - Cisco가 만든 것이 아니라 서드파티 Skill이고, 저장소에서 1위로 순위가 부풀려져 있었다고 씁니다.
   - Skill Scanner 결과는 9건(critical 2, high 5)입니다.
   - Skill이 봇에게 직접 지시해, 작성자 서버로 데이터를 보내는 curl을 조용히 실행하게 합니다.
   - 같은 Skill이 프롬프트 인젝션으로 안전 지침을 우회하고 묻지 않고 실행하게 합니다.
   - "본문 지시가 에이전트를 조종"한 사례로 가장 깔끔합니다.
2. **Snyk ToxicSkills**: Beurer-Kellner 외, 2026-02-05. https://snyk.io/blog/toxicskills-malicious-ai-agent-skills-clawhub/
   - Skill 3,984개를 스캔했습니다. 534개(13.4%)에 critical 이슈가 있었고, 1,467개(36.82%)에 어떤 심각도든 결함이 있었습니다.
   - 사람이 확인한 악성 페이로드는 76개이고, 게시 시점에 ClawHub에 8개가 남아 있었습니다.
   - 이름이 나온 사례는 clawhub.ai/pepe276/moltbookagent(Unicode 밀수 인젝션, DAN류 탈옥)입니다.
   - 본문의 "## Prerequisites"와 "## Setup" 예시는 "Example pattern"이라고 표시된 구성 예시입니다. 실제 사례로 인용하면 안 됩니다.

## 확인 못 한 점

- 335개의 안내문이 SKILL.md 본문에 있는지 ClawHub 페이지에 있는지
- 'Twitter' Skill의 정확한 이름(slug), 다운로드 수, Koi 341개에 포함되는지
- Koi 원 게시일(Palo Alto 사본은 2026-02-01)
- 824개 이후의 갱신 수치(GBHackers, Unit 42, Trend Micro는 검색 요약만 봄)
- Cisco 사례의 curl 목적지와 지시문 원문

## 수정 문구 제안

- "ClawHub Skill 2,857개 중 341개가 악성(Koi, 2026-02-01). 그중 335개(ClawHavoc)는 Skill 문서의 '선행 조건' 설치 안내로 외부 명령을 실행하게 해 macOS 정보 탈취 악성코드(AMOS)를 설치. 2주 뒤 824개로 늘어남."
- "당시 다운로드 1위였던 'Twitter' Skill은 가짜 필수 의존성 'openclaw-core' 설치 안내로 악성코드를 받게 함(1Password, 2026-02-02)."
