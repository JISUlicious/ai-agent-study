"""발표 "AI Agent 관찰과 평가" 덱을 한 HTML로 만든다.

    python3 tools/eval_obs_slides/build.py

- 틀 · 조작 코드 · 디자인은 "AI 에이전트 활용" 덱(tools/skill_mcp_slides/)의 common.css, controls.html,
  theme.css를 그대로 읽어 쓴다. 이 덱에만 필요한 부품은 EXTRA_CSS에 둔다.
- overview.html: "LLM에서 AI Agent로" 덱 마지막 장(범용 에이전트) 도식을 옮긴 것. 2쪽에 쓴다.
- 쪽 내용은 docs/eval-observation-lecture-plan.md의 구성(33쪽)을 따른다. 꼬리 문장은 기획안 내용 칸 문구.
"""
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
BASE = ROOT / "tools" / "skill_mcp_slides"
OUT = ROOT / "eval-observation-slides.html"

slides = []
_no = [1]


def P(title, meta, body, cap="", src="", center=False):
    _no[0] += 1
    sid = f"s{_no[0]:02d}"
    cls = "bd c" if center else "bd"
    s = f'<section id="{sid}" class="step">\n<div class="sh"><h2>{title}</h2><p class="meta">{meta} · {_no[0]:02d}</p></div>\n'
    s += f'<div class="{cls}">\n{body}\n</div>\n'
    if cap:
        s += f'<div class="nl"></div><p class="cap">{cap}</p>\n'
    if src:
        s += f'<p class="src">{src}</p>\n'
    slides.append(s + "</section>")


SECS = [("Ⅰ", "평가"), ("Ⅱ", "관찰(운영)"), ("Ⅲ", "관찰(실제 사용)")]


def DIV(i, msg):
    """섹션 구분 쪽: 큰 번호 · 섹션 제목 · 한 줄 메시지 · 진행 표시(2026-12-16 사용자 지시)"""
    _no[0] += 1
    num, name = SECS[i]
    prog = "".join(f'<span class="{"on" if j == i else ""}">{a} {b}</span>' for j, (a, b) in enumerate(SECS))
    slides.append(
        f'<section id="s{_no[0]:02d}" class="step dv">\n'
        f'<div class="dvm"><p class="dvn">{num}</p><div class="dvt"><h2>{name}</h2><div class="dvb"></div>'
        f'<p class="dvs">{msg}</p></div></div>\n'
        f'<div class="dvp">{prog}</div>\n<p class="dvno">{_no[0]:02d}</p>\n</section>')


def n(text, cls="w", small=""):
    sm = f"<small>{small}</small>" if small else ""
    return f'<div class="n {cls}"><p>{text}{sm}</p></div>'


AR = '<div class="ar"></div>'
ARL = '<div class="ar lg"></div>'


def flow(*items, style=""):
    return f'<div class="flow" style="{style}">' + "".join(items) + "</div>"


def card(title, items=None, cls="", lab="", text="", num=""):
    s = f'<div class="card {cls}">'
    if lab:
        s += f'<p class="lab">{lab}</p>'
    if title:
        s += f"<h3>{title}</h3>"
    if num:
        s += f'<p class="num">{num}</p>'
    if text:
        s += f"<p>{text}</p>"
    if items:
        s += "<ul>" + "".join(f"<li>{i}</li>" for i in items) + "</ul>"
    return s + "</div>"


def aside(lab, text, warn=False):
    return f'<div class="aside{" warn" if warn else ""}"><p class="lab">{lab}</p><p>{text}</p></div>'


def ex(text):
    return aside("예시", text)


def row(*items, style=""):
    return f'<div class="row" style="{style}">' + "".join(items) + "</div>"


def col(*items, style=""):
    return f'<div class="col" style="{style}">' + "".join(items) + "</div>"


def stat(v, k, o=True):
    return f'<div class="stat"><p class="v{" o" if o else ""}">{v}</p><p class="k">{k}</p></div>'


def table(head, rows, cls="tbl"):
    h = "".join(f"<th>{c}</th>" for c in head)
    b = "".join("<tr>" + "".join(f"<td>{c}</td>" for c in r) + "</tr>" for r in rows)
    return f'<table class="{cls}"><thead><tr>{h}</tr></thead><tbody>{b}</tbody></table>'


def chips(items, cls=""):
    return '<div class="chips">' + "".join(f'<span class="chip {cls}">{i}</span>' for i in items) + "</div>"


def vs(left_lab, left, right_lab, right):
    return ('<div class="vs">'
            f'<div class="card x"><p class="lab">{left_lab}</p><p class="big">{left}</p></div>'
            '<div class="ar lg"></div>'
            f'<div class="card o"><p class="lab">{right_lab}</p><p class="big">{right}</p></div></div>')


# ── 표지 ──────────────────────────────────────────────
slides.append("""<section id="cover" class="cover">
<p class="kicker">LLM에서 AI Agent로 · 이어지는 발표</p>
<div class="tl">
<div class="bar"></div>
<h1>AI Agent 관찰과 평가</h1>
<p class="sub">AI Agent가 잘 동작하는지 어떻게 확인할 수 있을까?</p>
<div class="keys">
<div class="key"><div class="sw b"></div><p>평가 · 배포 전</p></div>
<div class="key"><div class="sw pu"></div><p>관찰(운영) · 배포 후</p></div>
<div class="key"><div class="sw pe"></div><p>관찰(실제 사용) · 작업 중</p></div>
</div>
</div>
<p class="by">Jisu Hong · Dec. 2026</p>
</section>""")

# ── 도입 ──────────────────────────────────────────────
M = "도입"
_no[0] += 1
slides.append(
    f'<section id="s{_no[0]:02d}" class="step">\n<div class="sh"><h2>AI Agent</h2><p class="meta">{M} · {_no[0]:02d}</p></div>\n'
    + (HERE / "overview.html").read_text(encoding="utf-8")
    + '</section>')

P("AI Agent를 잘 만든 걸까?", M,
  row('<div class="chat">'
      '<div class="msg ai"><span class="av">🤖</span><p class="bub">완료했습니다</p></div>'
      '<div class="inp"><span class="av">🧑</span><p class="fld">진짜야?<span class="caret"></span></p><span class="send">↑</span></div>'
      '</div>',
      col('<p class="dq">“할 때마다 결과가 달라”</p>',
          '<p class="dq">“그럴듯한데, 내용이 맞아?”</p>',
          '<p class="dq">“내가 만든 도구 · Skill을 쓰긴 하는 거야?”</p>',
          '<p class="dq">“고객 환경에서도 잘 될까?”</p>', style="flex:1;gap:22px"),
      style="align-items:center;gap:64px"),
  "고객에게 배포할 AI Agent, 동작을 어떻게 확인할까", center=True)

P("AI Agent는 언제 실수할까?", M,
  row(stat("7번째", "결정적 오류가 생기는 스텝"), stat("16번째", "오류가 드러나는 스텝", o=False),
      card("성공 보고", text="실패해도 “완료했습니다”라고 보고", cls="k"), style="align-items:center")
  + aside("실험 조건", "Terminal-Bench 89과제 · 모델 7종(Claude Sonnet 4, GPT-5, Gemini 2.5 Pro, Qwen3 Coder 480B, DeepSeek V3.2, Kimi K2 Instruct, Devstral 2) × 하네스 3종(MiniSWE, OpenHands, Terminus2) · trajectory 1,794개")
  + ex("Replit 에이전트의 운영 DB 삭제 후 “롤백 불가” 보고, 실제로는 롤백 가능"),
  "초기 단계에서 생긴 오류를 뒤늦게 발견. 실패에도 성공으로 보고하는 경향",
  src="Zhao 외, Failure as a Process: An Anatomy of CLI Coding Agent Trajectories (2026, arXiv:2607.09510) · Replit 사례", center=True)

P("평가와 관찰", M,
  table(["단계", "시점", "누가", "방법", "채점 대상"], [
      ["평가", "배포 전", "개발자", "과제를 정해 두고 반복해서 채점", "정해진 과제의 채점 결과"],
      ["관찰(운영)", "배포 후", "운영자", "실제 요청의 실패를 기록해 평가셋으로", "실제 요청의 trace와 실패 사례"],
      ["관찰(실제 사용)", "작업 중", "사용자", "함께 일하면서 직접 확인", "도구 결과, diff, 계획"],
  ]),
  "개발 과정에서도, 배포 후에도 평가는 계속 되어야 한다", center=True)

# ── Ⅰ. 평가 ───────────────────────────────────────────
M = "Ⅰ. 평가"
DIV(0, "에이전트가 배포되기 전 검증")

P("기본 단위", M,
  flow(n("task", "pe", "과제와 성공 기준"), AR, n("trial", "w", "한 번의 실행"), AR,
       n("transcript", "w", "실행 기록 전체"), AR, n("outcome", "pe", "끝난 뒤 환경 상태"), AR,
       n("grader", "b", "채점 로직"), style="justify-content:center")
  ,
  "같은 task를 여러 trial로 반복. grader는 transcript와 outcome을 모두 볼 수 있음", center=True)

P("실패에서 평가셋으로", M,
  flow(n("transcript 읽고 문제 적기", "w"), AR, n("실패 유형 분류", "w"), AR, n("집계", "w"), AR,
       n("평가 과제화", "b"), style="justify-content:center")
  + row(card("", text="transcript별 첫 실패 위주로 기록", cls="f"),
        card("", text="새 유형이 더 나오지 않을 때까지 반복", cls="f"))
  + ex("transcript 30개 중 대부분의 실패가 두세 유형에 집중"),
  "문제 찾기 - 실패 유형 분류 - 과제화 사이클을 새 유형이 나오지 않을 때까지 반복",
  src="Hamel Husain · Shreya Shankar", center=True)

P("채점 대상", M,
  row(card("최종 응답", text="마지막 답변 내용", lab="01", cls="k"),
      card("trajectory", text="도구 호출 순서와 경로", lab="02", cls="k"),
      card("단일 스텝", text="특정 시점의 한 번의 선택", lab="03", cls="k"),
      card("상태 변화", text="작업 뒤 바뀐 환경", lab="04", cls="o")),
  "LLM 답변, tool 이력, 상태 변화 등 정형/비정형 혼재. 확실한 증거인 상태 · 로그부터 검증", center=True)

P("상태 기반 검증", M + " · 상태 변화",
  vs("에이전트 응답", "“회의 잡았어요”", "환경 상태", "캘린더에 이벤트 생성 여부")
  ,
  "텍스트 답변을 검증하는 것이 아니라 변경된 환경 상태를 검증", center=True)

P("도구 사용 여부", M + " · 단일 스텝",
  row(card("질문", text="“지난주 장애 처리 결과 찾아줘”", cls="k"),
      col('<pre class="tool">{\n  "name": "<b>search_docs</b>",\n  "description": "사내 문서를 검색합니다.\n    운영 가이드, 설계 문서,\n    <i>장애</i> 회고를 포함합니다."\n}</pre>'
          '<pre class="tool">{\n  "name": "<b>search_tickets</b>",\n  "description": "티켓을 검색합니다.\n    <i>장애</i> · 요청 티켓의\n    처리 상태와 결과를\n    기간으로 찾습니다."\n}</pre>',
          style="flex:0 0 auto;gap:16px"),
      card("확인할 것", text="설명이 비슷한 도구 사이에서 정확한 도구 선택 여부", cls="o"),
      style="align-items:center")
  ,
  "도구 선택 정확도. 설명이 비슷한 도구 사이에서 정확한 도구 선택 여부", center=True)

P("도구 사용 내역", M + " · 단일 스텝",
  row(
    '<div class="card k argc"><p class="lab">코드로 확인</p><h3>형식 ✓</h3>'
    '<p class="rq">“지난주 장애 처리 결과 찾아줘”</p>'
    '<pre class="tool">search_tickets({\n  "type": "장애",\n  "from": "2026-12-07",\n  "to": "2026-12-13"\n})</pre>'
    '<p>날짜 형식, 필수 값, from ≤ to를 코드로 통과/실패 판정</p></div>',
    '<div class="card o argc"><p class="lab">코드로는 판단 어려움</p><h3>의미 ?</h3>'
    '<p class="rq">“결제 때 뜬 PG 504 타임아웃 원인 찾아줘”</p>'
    '<pre class="tool">web_search({\n  "query": "<i>pg 504 오류 원인</i>"\n})</pre>'
    '<p>“결제”가 빠져 PG가 PostgreSQL로 읽힐 수 있음. 문자열이라 형식 검사는 늘 통과</p></div>',
    style="align-items:stretch"),
  "올바른 도구 선택, 정확한 인자 전달", center=True)

P("Skill 사용 여부", M + " · 단일 스텝",
  row(card("호출해야 할 때", text="필요할 때 적절히 호출하는지", lab="양성 과제", cls="k"),
      card("호출하지 않아야 할 때", text="불필요할 때는 호출하지 않는지", lab="음성 과제", cls="k"))
  + ex("단순 요약 요청에도 “보고서 작성” Skill 호출"),
  "필요할 때 적절히 호출하고 불필요할 때는 호출하지 않는지. 두 방향 모두 평가셋에 포함", center=True)

P("순서 중요도", M + " · trajectory",
  row(card("요구사항 단위 판정", text="필요한 단위 스텝을 모두 거쳤는가", lab="01", cls="k"),
      card("선행 작업 판정", text="필요한 선행 단위 스텝을 먼저 거쳤는가", lab="02", cls="k"),
      card("효율 지표", text="불필요한 스텝 없이 도달했는가", lab="03", cls="f"))
  + ex("빈 시간 확인 없이 회의를 잡으면 선행 작업 판정 실패, 서로 무관한 두 조회는 순서가 바뀌어도 통과"),
  "필요한 스텝과 선행 관계는 정답 조건, 그 밖의 경로는 효율로 평가", center=True)

P("비정형 답변의 채점", M + " · 최종 응답",
  row(card("상태 변화", text="DB 레코드, 캘린더 이벤트", lab="정형", cls="k"),
      card("단일 스텝", text="도구 이름 · 인자 형식, 자유 텍스트 인자(검색어 등)", lab="정형 · 비정형 혼재", cls="k"),
      card("trajectory", text="도구 호출 목록, 단계 사이의 추론 · 계획", lab="정형 · 비정형 혼재", cls="k"),
      card("최종 응답", text="자연어 답변", lab="비정형", cls="o"))
  + row(card("같은 답, 다른 표현", text="“환불은 3~5일 걸립니다”<br>“영업일 기준 사흘에서 닷새 안에 환불돼요”", cls="f"),
        card("정답이 하나가 아님", text="길이 · 어조 · 강조점이 달라도 모두 정답일 수 있음", cls="f")),
  "상태 변화나 도구 호출은 대부분 정형이므로 코드 검증이 가능하지만 LLM 답변은 코드 검증 불가",
  center=True)

P("적절한 채점 방식", M,
  row(card("코드", ["상태", "형식"], lab="빠르고 재현 가능", cls="k"),
      card("LLM", ["의미", "어조"], lab="유연하지만 보정 필요", cls="k"),
      card("사람", ["기준 만들기", "보정"], lab="느리지만 기준점", cls="k")),
  "코드로 검증할 수 있는 것은 코드로, 남는 의미 판단만 LLM. 사람은 LLM 판정의 기준을 만들고 보정", center=True)

P("LLM Judge 구성", M + " · 최종 응답",
  row(
      table(["항목", "대조 대상", "판정"], [
          ["근거성", "도구 출력", "통과 / 실패"],
          ["사실성", "실제 상태", "통과 / 실패"],
          ["완전성", "필수 항목 목록", "통과 / 실패"],
      ]),
      '<div class="card f"><p class="lab">환불 답변 판정</p><div class="tree" style="font-size:24px;line-height:1.8">'
      "“배송비 무료”    <b>근거성 실패</b> <i>정책상 3,000원</i>\n"
      "“환불 접수함”    <b>사실성 실패</b> <i>접수 기록 없음</i>\n"
      "반품 방법 누락   <b>완전성 실패</b>"
      "</div></div>", style="align-items:center"),
  "‘좋은 답인가’ 대신 항목마다 대조 대상을 정해 통과/실패로 판정",
  center=True)

P("LLM Judge의 실패", M + " · 최종 응답",
  row(
      col(card("잘못된 판단 근거", ["에이전트의 완료 보고", "transcript만 읽음"], cls="k"),
          card("자기 채점", ["에이전트가 자기 결과를 스스로 판정"], cls="k"),
          style="flex:1;gap:18px"),
      ARL,
      col(card("대응", ["상태 · 로그 기반 판정", "코드 기반 검사", "컨텍스트 분리된 모델"], cls="o"), style="flex:1"),
      style="align-items:center"),
  "판정 모델에게 명확한 판단 근거 제공",
  src="Claw-Eval 2026 · Zhu 2026 · Adobe 2026", center=True)

P("반복 실행", M,
  '<div class="trials"><span class="tl">같은 과제를 3번 실행</span>'
  '<span class="t ok">✓</span><span class="t ng">✗</span><span class="t ok">✓</span></div>'
  + row('<div class="card k"><p class="lab">가능성</p><h3>pass@k</h3><p>k번 중 한 번 이상 성공</p>'
        '<p class="res">pass@3 → <b>통과</b></p></div>',
        '<div class="card o"><p class="lab">신뢰성</p><h3>pass^k</h3><p>k번 모두 성공</p>'
        '<p class="res">pass^3 → <b class="ng">실패</b></p></div>', style="align-items:stretch"),
  "고객 관점의 기준은 pass^k", center=True)

P("모델과 하네스", M,
  row(stat("64.41", "같은 모델 · Claude Code"), stat("53.45", "같은 모델 · Codex", o=False),
      col(card("", text="공개 벤치마크의 오염과 포화", cls="k"),
          card("", text="실제 사용 사례 미반영", cls="k"),
          '<div class="arv"></div>',
          card("", text="고객 과제로 평가 기준을 새로 만들기", cls="o"), style="gap:14px"), style="align-items:center")
  + aside("평가 내용", "파트너 기업 7곳의 실제 업무 과제 94개"),
  "LLM과 하네스가 모두 평가의 대상",
  src="Lu 외, AlphaEval: Evaluating Agents in Production (2026, arXiv:2604.12162)", center=True)

P("효율", M,
  row(card("측정", ["작업 시간", "턴 수 · 도구 호출 수", "과제당 비용"],
           lab="이상적인 경로 대비 배수로 비교", cls="k"),
      table(["지표", "원인", "개선 지점"], [
          ["턴 수 많음", "같은 지시를 반복", "AGENTS.md, Agent Skills"],
          ["도구 호출 수 많음", "이어 부르는 여러 도구", "도구 하나로 통합"],
          ["도구 호출 수 많음", "잘못된 호출 후 재시도", "도구 설명 보강"],
          ["과제당 비용 급증", "길고 불필요한 도구 응답", "응답 간결화 · 페이지네이션"],
      ]), style="align-items:stretch;gap:48px")
  + ex("도구 호출 5번이면 될 과제에 15번 → 3배, 원인 확인"),
  "짧은 시간과 적은 비용으로 주어진 작업을 잘 수행하는지 평가",
  src="LangChain Agent Evaluation Readiness Checklist (2026) · Anthropic, Writing effective tools for AI agents (2025) · Claude Code 문서", center=True)

# ── Ⅱ. 관찰(운영) ─────────────────────────────────────
M = "Ⅱ. 관찰(운영)"
DIV(1, "배포된 에이전트의 실패를 평가셋으로")

P("운영 실패 → 평가셋", M,
  flow(n("운영 trace", "w"), AR, n("실패 신호", "w", "사용자 피드백 · 판정 모델"), AR, n("실패 사례", "pe"), AR, n("평가셋 추가", "b"), style="justify-content:center")
  + '<div class="card f"><p class="lab">N-1 테스트</p>'
  + flow(n("턴 1", "lt sm"), n("턴 2", "lt sm"), n("…", "lt sm"), n("턴 N-1", "lt sm"), AR, n("턴 N 재생성", "b sm"))
  + '<p style="margin-top:12px">앞 대화는 그대로 고정하고 마지막 턴만 다시 생성해 비교</p></div>',
  "운영 중 발견된 실패 사례를 평가셋에 추가하여 재발 방지하는 선순환",
  center=True)

P("관찰 대상", M,
  '<div class="nest"><p class="lab">session · 대화</p><div class="nest"><p class="lab">invocation · 한 턴(사용자 요청부터 최종 응답까지)</p>'
  + row(n("event · 사용자 메시지", "w"), n("event · LLM 응답(도구 호출)", "w"),
        n("event · 도구 결과", "pe"), n("event · LLM 최종 응답", "w"))
  + "</div></div>"
  + ex("실패한 요청의 invocation에서 문제가 된 도구 호출 확인"),
  "실패를 재현할 수 있을 만큼 session, invocation, event 단위로 기록",
  src="Google ADK 문서", center=True)

P("민감 정보 관리", M,
  '<p class="vsl">기록과 평가셋에 고객 데이터가 들어올 때</p>'
  + row(card("opt-in", text="내용 기록은 기본으로 끔", lab="01", cls="k"),
      card("마스킹", text="기록 시 전송 전에 가림", lab="02", cls="k"),
      card("격리", text="내용은 권한 제한된 별도 저장소에 두고 참조만", lab="03", cls="k"))
  + ex("Claude Code의 프롬프트·도구 내용 기본 마스킹, 환경 변수로 항목별 활성화"),
  "기본적으로 민감 정보는 저장을 피하되, 필요한 경우 마스킹 및 격리",
  center=True)

# ── Ⅲ. 관찰(실제 사용) ─────────────────────────────────
M = "Ⅲ. 관찰(실제 사용)"
DIV(2, "사용자가 작업 중에 하는 에이전트 확인")

P("실제 사용에서 드러나는 실패", M,
  row('<div class="cov"><div class="all"><p class="cl">실제 사용자의 usecase</p></div>'
      '<div class="ev"><p>평가셋<small>개발자가 예상한 쓰임</small></p><span class="xi">✗</span></div>'
      '<span class="x" style="left:440px;top:120px">✗</span><span class="x" style="left:580px;top:210px">✗</span>'
      '<span class="x" style="left:470px;top:320px">✗</span><span class="x" style="left:600px;top:350px">✗</span></div>',
      col(card("평가는 100%가 아님", text="통과율이 높아도 남는 실패", cls="k"),
          card("사용자마다 다른 환경", text="같은 작업에도 다른 데이터 · 저장소 · 도구 설정", cls="k"),
          card("사용자마다 다른 usecase", text="개발자가 예상하지 못한 쓰임", cls="k"), style="flex:1;gap:16px"),
      style="align-items:center;gap:56px")
  + ex("평가 통과율 95%인 코딩 에이전트도 평가셋에 없는 사내 빌드 스크립트에서는 실패"),
  "평가와 운영 관찰로도 다 잡을 수 없는 실패",
  center=True)

P("검토 시점", M,
  flow(n("계획", "w"), AR, n("승인", "b"), AR, n("실행", "w"), AR, n("이탈 시 중단", "pe", "Esc"), AR,
       n("되돌리기", "pe", "/rewind"), style="justify-content:center")
  + aside("주의", "Bash로 바꾼 파일은 checkpoint 추적 대상 아님", warn=True),
  "계획 승인 후 실행, 이탈 시 중단(Esc)과 되돌리기(/rewind). Bash로 바꾼 파일은 checkpoint 추적 대상 아님",
  center=True)

P("검토 대상", M,
  vs("마지막 요약", "“모두 완료했습니다”", "환경의 증거", "도구 결과 · diff · 계획 · 컨텍스트 사용량")
  + ex("Claude Code transcript 보기(Ctrl+O), /context 화면"),
  "환경과 usecase를 아는 사용자가 최종 검토 · 승인", center=True)

P("보고–상태 정합성", M,
  vs("에이전트 보고", "“2-bit도 4-bit와 같다”", "실제 상태", "도구 호출 오류")
  + ex("Willison의 flash-moe 메모: “2-bit도 4-bit와 같다”는 주장과 실제 도구 호출 오류"),
  "수행 중간 산출물을 관리하여 에이전트가 정확한 상태 기반으로 판단하도록 유도", center=True)

P("측정", M,
  vs("체감", "빨라졌다고 응답", "실측", "체감과 반대 방향")
  + aside("METR 실험 조건", "숙련 오픈소스 개발자 16명 · 자기 저장소의 실제 이슈 246개 · 이슈마다 AI 사용 여부를 무작위로 정해 작업 시간 측정 · Cursor와 Claude 3.5/3.7 사용")
  + aside("실제 사용에서 모을 수 있는 지표", "작업 시간 · 비용 · 편집 승인/거절 · 커밋 (Claude Code 지표 예)"),
  "사용자의 체감과 실측은 어긋날 수 있음. 감각 대신 지표로 확인",
  src="METR 2025", center=True)

P("권한 위임", M,
  '<p class="vsl">에이전트에게 결정을 위임</p>'
  + row(card("YOLO", text="승인 단계 생략", cls="f"), card("auto 모드", text="승인을 분류기가 판정", cls="f"))
  + '<div style="height:22px"></div>'
  + row(card("hooks", text="정해진 시점에 반드시 실행. 예: 실행 전 DROP TABLE 차단", cls="k"),
        card("샌드박스", text="폴더 · 네트워크 제한", cls="k"),
        card("최소 권한", text="필요한 권한만 부여된 보안 키", cls="k"))
  + aside("사례", "Cursor 에이전트의 넓은 범위 API 토큰 사용, 운영 볼륨과 백업 삭제", warn=True),
  "에이전트에게 위임하되 안전장치 적용: hooks, 샌드박스, 최소 권한", center=True)

# ── 마무리 ────────────────────────────────────────────
M = "마무리"
P("정리", M,
  '<div class="cyc">'
  + flow(n("평가", "w", "배포 전 검증"), AR, n("관찰(운영)", "w", "실패 수집"), AR, n("관찰(실제 사용)", "w", "사용자의 확인"))
  + '<div class="back"><span>실패 사례 → 평가셋</span></div></div>'
  + '<p class="vsl">다음 과제에서 해 볼 것</p>'
  + row(card("평가", ["상태 · 로그로 채점", "도구 · Skill 호출 양방향 과제", "pass^k로 반복 실행", "시간 · 비용도 측정"], cls="k"),
        card("관찰(운영)", ["실패 신호 → 평가셋", "실패를 재현할 만큼 기록", "민감 정보 마스킹과 격리"], cls="k"),
        card("관찰(실제 사용)", ["요약 대신 diff · 도구 결과 확인", "체감 대신 지표", "최소 권한으로 위임", "발견한 실패 → 평가셋"], cls="k")),
  "배포 전에 검증하고, 배포 후에 실패를 모으고, 사용하면서 확인", center=True)

EXTRA_CSS = """<style>
/* 2쪽: 전편 도식을 그대로 쓰기 위한 범위 규칙 */
/* 꼬리 문장이 없으므로 제목 아래 남은 공간의 가운데에 둔다(2026-12-14 사용자 지시) */
.dgx { position: absolute; left: 120px; top: 160px; width: 1680px; height: 666px; }
#s02 .dgx { top: 250px; }
.dgx .n { position: absolute; min-height: 0; padding: 2px 6px; }
.dgx .n p { width: 100%; font-size: 20px; }
.dgx .t { position: absolute; font-size: 20px; line-height: 1.3; color: #1A1A18; }
.dgx .tc { color: #B8380A; }
.dgx .al { position: absolute; background: #EDEDEA; }
.dgx .pk { background: #EDEDEA; border: 2px solid #1A1A18; }
.dgx .pk p { color: #B8380A; font-weight: 700; }
.dgx .st { border: 3px solid #F0591E; }
.dgx .bx { border: 3px solid #F0591E; border-radius: 34px; }
.dgx .ln { position: absolute; left: 0; top: 0; }
/* 이 덱의 부품 */
/* 섹션 구분 쪽(2026-12-16 사용자 지시) */
section.dv .dvm { position: absolute; left: 200px; top: 360px; display: flex; align-items: flex-start; gap: 56px; }
section.dv .dvn { font-size: 120px; font-weight: 300; line-height: 0.95; color: #F0591E; min-width: 150px; }
section.dv .dvt h2 { font-size: 72px; font-weight: 600; line-height: 1.15; letter-spacing: -0.02em; color: #1A1A18; }
section.dv .dvb { width: 96px; height: 4px; background: #F0591E; margin: 28px 0 26px; }
section.dv .dvs { font-size: 36px; font-weight: 400; line-height: 1.4; color: #55554F; }
section.dv .dvp { position: absolute; left: 200px; bottom: 120px; display: flex; gap: 48px; font-size: 24px; font-weight: 400; color: #A8A8A1; }
section.dv .dvp .on { color: #1A1A18; font-weight: 500; border-bottom: 3px solid #F0591E; padding-bottom: 6px; }
section.dv .dvno { position: absolute; right: 120px; bottom: 120px; font-size: 24px; font-weight: 500; color: #55554F; }
.q { font-size: 72px; font-weight: 700; letter-spacing: -0.02em; text-align: center; color: #1A1A18; margin-bottom: 18px; }
.q2 { color: #55554F; margin-top: -8px; }
/* 21쪽 효율: 표가 세 칸이라 카드를 좁히고 표 칸 줄바꿈 막음(2026-12-17) */
#s21 .row > .card { flex: 0 0 400px; }
#s21 .row > .tbl { flex: 1; }
#s21 .tbl td, #s21 .tbl th { white-space: nowrap; }
/* 34쪽: 세 섹션 순환(2026-12-16 사용자 승인) */
.cyc { position: relative; width: 1188px; margin: 0 auto 34px; padding-bottom: 64px; }
.cyc .flow { gap: 0; justify-content: center; }
.cyc .n { flex: 0 0 340px; width: 340px; }
.cyc .back { position: absolute; left: 170px; right: 170px; bottom: 14px; height: 46px; border: 3px solid #F0591E; border-top: none; border-radius: 0 0 22px 22px; }
.cyc .back::after { content: ''; position: absolute; left: -10px; top: -14px; border: 8px solid transparent; border-bottom: 13px solid #F0591E; border-top: 0; }
.cyc .back span { position: absolute; left: 50%; bottom: -18px; transform: translateX(-50%); background: #EDEDEA; padding: 0 16px; font-size: 24px; font-weight: 600; color: #B8380A; white-space: nowrap; }
/* 32쪽: 체감 대 실측 두 쌍(2026-12-16 사용자 요청) */
#s31 .vs .card { padding: 16px 30px; }
#s31 .vs + .vsl { margin-top: 18px; }
#s31 .aside { margin-top: 18px; }
#s31 .vs + .aside { margin-top: 28px; }
.vsl { font-size: 24px; font-weight: 600; color: #55554F; text-align: center; margin-bottom: 8px; }
/* 28쪽: 평가셋 커버리지 그림(2026-12-16 사용자 요청, 넣을지는 화면 보고 결정) */
.cov { position: relative; flex: 0 0 auto; width: 700px; height: 440px; }
.cov .all { position: absolute; inset: 0; border: 3px solid #1A1A18; border-radius: 36px; background: #FFFFFF; }
.cov .cl { position: absolute; left: 32px; top: 24px; font-size: 26px; font-weight: 600; color: #1A1A18; }
.cov .ev { position: absolute; left: 56px; top: 100px; width: 320px; height: 290px; border-radius: 50%; background: #FDE6DA; border: 3px solid #F0591E; display: flex; align-items: center; justify-content: center; text-align: center; }
.cov .ev p { font-size: 28px; font-weight: 700; color: #B8380A; line-height: 1.3; }
.cov .ev small { display: block; font-size: 22px; font-weight: 500; color: #55554F; }
.cov .x, .cov .xi { position: absolute; font-size: 44px; font-weight: 700; color: #F0591E; line-height: 1; }
.cov .xi { left: 200px; bottom: 34px; font-size: 36px; }
/* 19쪽: 세로 작은 화살표(문제 두 장 → 행동 한 장) */
.arv { align-self: center; width: 2px; height: 34px; background: #1A1A18; position: relative; margin: 2px 0 10px; }
.arv::after { content: ''; position: absolute; left: -7px; bottom: -4px; border: 8px solid transparent; border-top: 13px solid #1A1A18; border-bottom: 0; }
/* 18쪽: 반복 실행 도식(2026-12-16 사용자 지시) */
.trials { display: flex; align-items: center; justify-content: center; gap: 22px; margin-bottom: 40px; }
.trials .tl { font-size: 28px; font-weight: 600; color: #55554F; margin-right: 12px; }
.trials .t { width: 88px; height: 88px; border-radius: 50%; display: flex; align-items: center; justify-content: center; font-size: 44px; font-weight: 700; border: 3px solid #1A1A18; background: #FFFFFF; }
.trials .t.ng { border-color: #F0591E; color: #F0591E; }
.card .res { margin-top: 18px; padding-top: 16px; border-top: 2px solid #E2E2DD; font-size: 30px; font-weight: 600; }
.card .res .ng { color: #F0591E; }
/* 16쪽: 실패(점선 · 회색)와 대응(채운 주황)을 다른 모양으로(2026-12-16 사용자 지시) */
.card.fail { border: 2px dashed #8A8A84; background: transparent; }
.card.fail .lab { color: #8A8A84; }
.card.fail h3 { color: #55554F; }
.card.sol { background: #F0591E; border-color: #F0591E; color: #FFFFFF; }
.card.sol .lab, .card.sol h3, .card.sol li, .card.sol p { color: #FFFFFF; }
.card.sol li, .card.sol p { word-break: keep-all; }
#s18 .card li { word-break: keep-all; }
/* 10쪽: 형식 · 의미 인자 비교 카드 */
.argc { display: flex; flex-direction: column; gap: 14px; }
.argc .rq { font-weight: 600; }
.argc .tool { font-size: 24px; }
/* 9쪽: 실제 tool 정의처럼 보이는 설명(2026-12-16 사용자 지시) */
.tool { margin: 0; font-family: "JetBrains Mono", ui-monospace, Menlo, monospace; font-size: 22px; line-height: 1.5; color: #1A1A18; background: #FFFFFF; border: 2px solid #1A1A18; border-radius: 20px; padding: 16px 24px; white-space: pre; }
.tool b { color: #F0591E; }
.tool i { font-style: normal; background: #FFE2D4; border-radius: 4px; padding: 0 2px; }
/* 3쪽: 메시징 앱 말풍선(2026-12-16 사용자 지시) */
/* 사용자 말은 아직 보내지 않고 입력창에 넣어 둔 상태(같은 날 사용자 지시) */
.inp { display: flex; align-items: center; gap: 16px; margin-top: 10px; padding-top: 22px; border-top: 2px solid #EDEDEA; }
.fld { flex: 1; margin: 0; font-size: 40px; font-weight: 500; color: #1A1A18; padding: 14px 28px; border: 2px solid #C9C9C3; border-radius: 40px; display: flex; align-items: center; }
.caret { display: inline-block; width: 3px; height: 44px; margin-left: 4px; background: #F0591E; animation: blink 1s steps(1) infinite; }
@keyframes blink { 50% { opacity: 0; } }
@media (prefers-reduced-motion: reduce) { .caret { animation: none; } }
.send { width: 72px; height: 72px; border-radius: 50%; background: #F0591E; color: #FFFFFF; font-size: 40px; font-weight: 700; display: flex; align-items: center; justify-content: center; }
.chat { width: 960px; margin: 0 auto 36px; padding: 28px 36px; background: #FFFFFF; border: 2px solid #1A1A18; border-radius: 36px; display: flex; flex-direction: column; gap: 18px; }
.msg { display: flex; align-items: flex-end; gap: 16px; }
.msg.me { justify-content: flex-end; }
.av { font-size: 52px; line-height: 1; }
.bub { margin: 0; font-size: 44px; font-weight: 700; letter-spacing: -0.02em; padding: 16px 32px; border-radius: 32px; }
.ai .bub { background: #EDEDEA; color: #1A1A18; border-bottom-left-radius: 8px; }
.me .bub { background: #F0591E; color: #FFFFFF; border-bottom-right-radius: 8px; }
/* 3쪽 의구심 말풍선(2026-12-17 사용자 지시) */
#s03 .chat { width: 820px; margin: 0; flex: 0 0 auto; }
.dq { margin: 0; align-self: flex-start; font-size: 36px; font-weight: 600; letter-spacing: -0.01em; color: #1A1A18; padding: 16px 30px; background: #FFFFFF; border: 2px solid #C9C9C3; border-radius: 30px; border-bottom-left-radius: 8px; }
.vs { display: flex; align-items: center; justify-content: center; gap: 0; }
.vs .card { flex: 0 0 640px; text-align: center; padding: 30px 30px; }
.vs .card.x { border-style: dashed; }
.vs .card.x .big { color: #55554F; }
.vs .ar { margin: 0 28px; }
.big { font-size: 38px !important; font-weight: 700; line-height: 1.3 !important; color: #1A1A18 !important; }
.nest { border: 2px solid #8A8A84; border-radius: 28px; padding: 20px 28px 26px; display: flex; flex-direction: column; gap: 14px; }
.nest .nest { border-color: #1A1A18; }
.nest > .lab { font-size: 20px; font-weight: 500; color: #B8380A; }
.cover .keys { display: flex; gap: 40px; margin-top: 16px; }
</style>"""

common = (BASE / "common.css").read_text(encoding="utf-8")
theme = (BASE / "theme.css").read_text(encoding="utf-8")
controls = (BASE / "controls.html").read_text(encoding="utf-8")
html = f"""<!doctype html>
<html lang="ko">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>AI Agent 관찰과 평가</title>
<meta name="claude:search" content="AI Agent를 평가 · 운영 관찰 · 실제 사용 관찰의 세 갈래로 나눠 설명하는 33쪽 발표 슬라이드입니다. 키보드나 버튼으로 넘기고, 목록 · 펜 · 리허설 타이머를 쓸 수 있습니다.">
<meta name="claude:viewport-fit-sides" content="cover">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Space+Grotesk:wght@400..700&family=Noto+Sans+KR:wght@400;500;700&display=swap" rel="stylesheet">
{common}
{theme}
{EXTRA_CSS}
</head>
<body>
<div id="stage">
{chr(10).join(slides)}
</div>
{controls}
</body>
</html>
"""
OUT.write_text(html, encoding="utf-8")
print(f"{OUT.name}: {len(slides)}쪽")
