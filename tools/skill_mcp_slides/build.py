"""발표 "엑셀부터 Blender까지" 덱을 한 HTML로 만든다.

    python3 tools/skill_mcp_slides/build.py

- common.css · controls.html: "LLM에서 AI Agent로" 덱(llm-to-ai-agent-slides.html)에서 옮긴 틀과 조작 코드
  (넘기기, 목록, 펜 · 지우기, 리허설, 인쇄). 리허설 시간만 60초로 바꿈.
- theme.css: 시안 D 디자인과 이 덱의 칸 · 표 · 흐름 부품.
- 이 파일: 쪽 내용. 장은 구현 방식 일곱 갈래로 나눔(2026-12-10). 구성안은 docs/skill-mcp-deck.md.
"""
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
OUT = ROOT / "skill-mcp-slides.html"

slides = []


def page(sid, title, meta, body, cap="", src="", center=False):
    cls = "bd c" if center else "bd"
    s = f'<section id="{sid}" class="step">\n<div class="sh"><h2>{title}</h2><p class="meta">{meta}</p></div>\n'
    s += f'<div class="{cls}">\n{body}\n</div>\n'
    if cap:
        s += f'<div class="nl"></div><p class="cap">{cap}</p>\n'
    if src:
        s += f'<p class="src">{src}</p>\n'
    s += "</section>"
    slides.append(s)


def divider(sid, no, field, name, sub, facts, repo):
    f = "".join(f'<div><p class="v">{v}</p><p class="k">{k}</p></div>' for v, k in facts)
    slides.append(
        f'<section id="{sid}" class="div">\n<p class="no">{no}</p>\n<div class="tl">\n<div class="bar"></div>\n'
        f'<p class="field">{field}</p>\n<h1>{name}</h1>\n<p class="sub">{sub}</p>\n</div>\n'
        f'<div class="facts">{f}</div>\n<p class="repo">{repo}</p>\n</section>'
    )


def n(text, cls="w", small=""):
    sm = f"<small>{small}</small>" if small else ""
    return f'<div class="n {cls}"><p>{text}{sm}</p></div>'


AR = '<div class="ar"></div>'
ARL = '<div class="ar lg"></div>'
ARB = '<div class="ar both"></div>'


def flow(*items):
    return '<div class="flow">' + "".join(items) + "</div>"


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


def table(head, rows, hi=()):
    h = "".join(f"<th>{c}</th>" for c in head)
    b = ""
    for i, r in enumerate(rows):
        cls = ' class="hi"' if i in hi else ""
        b += f"<tr{cls}>" + "".join(f"<td>{c}</td>" for c in r) + "</tr>"
    return f'<table class="tbl"><thead><tr>{h}</tr></thead><tbody>{b}</tbody></table>'


def chips(items, cls=""):
    return '<div class="chips">' + "".join(f'<span class="chip {cls}">{i}</span>' for i in items) + "</div>"


# ── 표지 ──────────────────────────────────────────────
slides.append("""<section id="cover" class="cover">
<p class="kicker">발표 보조 자료</p>
<div class="tl">
<div class="bar"></div>
<h1>엑셀부터 Blender까지</h1>
<p class="sub">구현 방식별 Agent Skills · MCP 활용</p>
<div class="keys">
<div class="key"><div class="sw b"></div><p>모델 · 에이전트</p></div>
<div class="key"><div class="sw pu"></div><p>Skill · 하네스 장치</p></div>
<div class="key"><div class="sw pe"></div><p>바깥 시스템 · 앱</p></div>
<div class="key"><div class="sw w"></div><p>입출력 · 파일</p></div>
</div>
</div>
<p class="by">Jisu Hong · Dec. 2026</p>
</section>""")

_no = [1]


def P(title, meta, body, cap="", src="", center=False):
    _no[0] += 1
    page(f"s{_no[0]:02d}", title, f"{meta} · {_no[0]:02d}", body, cap, src, center)


def D(no, field, name, sub, facts, repo):
    _no[0] += 1
    divider(f"s{_no[0]:02d}", no, field, name, sub, facts, repo)


# ── 도입 ──────────────────────────────────────────────
M = "도입"
P("같은 모델로 무엇까지 할 수 있을까?", M,
  '<div class="row">' + "".join([
      card("지식 위키", lab="연구 · 학습", text="자료를 넣으면 서로 연결된 위키 페이지를 쓰고 고친다", cls="k"),
      card("아키텍처 다이어그램", lab="개발 · 문서화", text="아이디어나 코드베이스를 검사까지 마친 HTML 도식으로", cls="k"),
      card("HTML로 쓰는 영상", lab="영상", text="장면을 HTML로 쓰고 사람이 검토한 뒤 MP4로", cls="k"),
      card("메일 · 문서 · 일정", lab="회사 공통 업무", text="Gmail, Drive, Calendar 등 Workspace 전체를 명령으로", cls="k"),
  ]) + "</div>"
  + '<div class="row" style="margin-top:24px">' + "".join([
      card("클라우드 계정 관리", lab="인프라", text="API 2,594개를 코드로 찾아 부른다", cls="k"),
      card("PCB 설계 · 3D 장면", lab="공학 · 창작", text="KiCad와 Blender를 채팅에서 직접 조작", cls="k"),
      card("사이트 SEO 감사", lab="마케팅", text="관점별 에이전트와 데이터 연동으로 점검", cls="k"),
  ]) + "</div>",
  "모두 같은 범용 에이전트가 한다. 달라진 것은 붙인 Skill과 MCP다.", center=True)

P("모델과 확장", M,
  '<div class="flow" style="justify-content:center;gap:0;margin-top:40px">'
  + '<div class="col" style="flex:0 0 430px">'
  + n("Skill", "pu", "언제 · 어떻게를 적은 폴더") + n("MCP", "pe", "바깥 시스템과의 연결") + n("CLI · 스크립트", "pu", "Skill이 부르는 실행 도구")
  + "</div>" + ARL + n("같은 모델 · 에이전트", "b") + ARL
  + '<div class="col" style="flex:0 0 430px">'
  + n("위키 · 다이어그램 · 영상", "w") + n("Workspace · 클라우드 업무", "w") + n("PCB · 3D", "w") + n("SEO 감사", "w")
  + "</div></div>",
  "바뀐 건 모델이 아니라 붙인 확장이다. 오늘은 확장을 붙이는 방식 일곱 가지를 본다.",
  center=True)

# ── Skill · MCP ───────────────────────────────────────
M = "Skill · MCP"
P("Agent Skills", M,
  '<div class="row" style="align-items:stretch">'
  + '<div class="card k" style="flex:0 0 700px"><p class="lab">폴더 구성</p><div class="tree">'
  + 'my-skill/\n  <b>SKILL.md</b>     <i>이름 · 설명 + 본문</i>\n  scripts/     <i>실행할 코드</i>\n  references/  <i>필요할 때 읽는 문서</i>\n  assets/      <i>템플릿 · 데이터</i>'
  + "</div></div>"
  + '<div class="col">'
  + card("1. 설명", lab="항상", text="이름과 description만 컨텍스트에 있다. 이걸 보고 부를지 정한다.")
  + card("2. 본문", lab="부를 때", text="SKILL.md 본문(절차 · 판단 기준)을 읽는다.")
  + card("3. 자원", lab="필요할 때만", text="scripts를 실행하고 references를 골라 읽는다.")
  + "</div></div>",
  "Skill은 언제 · 어떻게를 적은 폴더다. 설명만 늘 보이고 나머지는 필요할 때 읽는다.")

P("MCP", M,
  flow(n("에이전트", "b"), ARB, n("MCP 서버", "pu", "도구 목록 · 호출 처리"), ARB,
       n("앱 · SaaS · DB", "pe", "Cloudflare, KiCad, Blender, Figma …"))
  + '<div class="row" style="margin-top:30px">'
  + card("도구 목록", text="서버가 쓸 수 있는 도구와 인자를 알려 준다. 이 목록이 컨텍스트에 들어간다.")
  + card("호출", text="에이전트가 도구를 고르고 인자를 채워 부르면, 서버가 실제 시스템에서 실행한다.")
  + card("상태가 있는 대상", text="실행 중인 앱, 로그인한 계정처럼 살아 있는 대상에 붙을 때 강하다.")
  + "</div>",
  "MCP는 에이전트와 바깥 시스템을 잇는 표준 연결이다.", center=True)

P("Skill과 MCP의 역할", M,
  '<div class="row">'
  + card("Skill = 머리", lab="절차 · 판단 · 지식", text="무엇을 어떤 순서로, 무엇을 보고 판단할지 적는다. 스크립트를 실어 손을 겸하기도 한다.", cls="f")
  + card("MCP = 손", lab="연결 · 실행", text="바깥 앱과 계정에 실제로 손을 대는 통로. 도구 목록이 컨텍스트를 차지한다.", cls="f")
  + "</div>",
  "Skill은 머리, MCP는 손. 실제 사례는 둘을 섞는 비율이 다 다르다.", center=True)

P("일곱 갈래", M,
  table(["", "갈래", "대표 사례", "보조 사례", "분야", "일이 일어나는 곳"], [
      ["01", "문서 중심 Skill", "LLM Wiki", "humanizer · K-Dense", "연구 · 학습", "글: 절차와 참조 문서"],
      ["02", "스크립트 탑재 Skill", "Archify", "UI/UX Pro Max · anthropics xlsx · docx", "개발 · 문서화", "Skill 안 스크립트, 한 번 돌고 끝"],
      ["03", "앱 탑재 Skill", "HyperFrames", "skill-creator 평가 뷰어 · MoNooNoM", "영상", "Skill이 띄운 로컬 화면"],
      ["04", "CLI 연동 Skill", "Google Workspace CLI", "Playwright CLI · Chrome DevTools · Marketing Skills", "회사 공통 업무", "셸의 CLI → 원격 API"],
      ["05", "API 연동 MCP", "Cloudflare MCP", "Docker MCP Gateway · Composio", "인프라", "MCP 서버 → 원격 API"],
      ["06", "앱 조종 MCP", "KiCad · Blender · Figma", "Unity · Ableton · Ghidra", "공학 · 창작", "MCP → 실행 중인 앱"],
      ["07", "Skill · MCP 결합", "claude-seo", "n8n-mcp + n8n-skills · Knowledge Work Plugins", "마케팅", "Skill이 MCP와 스크립트를 함께 부림"],
  ]).replace('class="tbl"', 'class="tbl sm"', 1),
  "위로 갈수록 Skill 안에서 끝나고, 아래로 갈수록 바깥 시스템에 손을 댄다.")

# ── 01. 문서 중심 Skill ───────────────────────────────
M = "문서 중심 Skill"
D("01", M, "LLM Wiki", "Skill에는 절차만 적고, 지식은 에이전트가 위키로 쌓는다",
  [("5개", "Skill 파일 · 스크립트 0"), ("1,590쪽", "발표자 위키 페이지"), ("158개", "커밋 · 2026-05 ~ 12")],
  "Andrej Karpathy \"LLM Wiki\" gist(2026-04-04) · 구현: github.com/JISUlicious/wiki-on-ai-and-agents")

P("LLM Wiki 구조", M,
  flow(n("<code>sources/</code>", "w", "원본 자료 · 사람이 넣음 · 고치지 않음"), ARL,
       n("에이전트", "b", "<code>/wiki ingest</code>"), ARL,
       n("<code>wiki/</code>", "pe", "요약 · 개념 · 인물 페이지 · LLM이 씀"))
  + '<div class="row" style="margin-top:30px">'
  + card("ingest", lab="넣기", text="자료 하나가 여러 페이지를 고친다(원문의 예: 10~15쪽). 색인과 로그도 갱신한다.", cls="k")
  + card("query", lab="묻기", text="색인을 먼저 읽고 페이지를 찾아 답한다. 좋은 답은 다시 위키 페이지가 된다.", cls="k")
  + card("lint", lab="점검", text="모순, 낡은 주장, 고아 페이지, 빠진 연결을 찾는다.", cls="k")
  + "</div>"
  + aside("규칙 문서", "<code>CLAUDE.md</code>(스키마)가 페이지 종류와 절차를 정한다. <code>index.md</code>는 목록, <code>log.md</code>는 시간순 기록."),
  "질문 때마다 원문에서 다시 찾지 않는다. 한 번 정리한 지식을 계속 고쳐 쓴다.")

P("지식을 싣는 Skill, 쌓는 Skill", M,
  '<div class="row">'
  + card("humanizer", lab="★79k · 지식을 싣는다", cls="k",
         items=["AI 글투 패턴 목록을 SKILL.md 한 파일에", "설치하면 지식이 함께 온다", "실행 스크립트 없이 글만"])
  + card("LLM Wiki", lab="발표자 구현 · 지식을 쌓는다", cls="o",
         items=["Skill에는 init · ingest · query · lint 절차만", "지식은 사용자 폴더 <code>wiki/</code>에 쌓인다", "1,220줄의 지시문, 스크립트 0"])
  + "</div>"
  + aside("곁들임", "K-Dense Scientific Agent Skills: DB 조회 Skill 하나에 참조 문서 82개. 질문에 맞는 문서만 골라 연다."),
  "글만으로도 일한다. 지식을 Skill에 실을지, 에이전트가 쌓게 할지가 갈린다.", center=True)

# ── 02. 스크립트 탑재 Skill ───────────────────────────
M = "스크립트 탑재 Skill"
D("02", M, "Archify", "모델은 JSON 초안만 쓰고, 그리기와 검사는 스크립트가 한다",
  [("★107k", "GitHub 스타"), ("10종", "다이어그램"), ("11개", "조건부 참고 문서")],
  "github.com/tt-a1i/archify · v3.3.5 기준")

P("Archify 파이프라인", M,
  flow(n("요청", "w", "아이디어 · 코드베이스"), AR, n("모델", "b", "<code>candidate.json</code> 초안"), AR,
       n("<code>finalize</code>", "pu", "스키마 → 생성 → 정적 검사 → 브라우저 검사"), AR,
       n("HTML 한 장", "pe", "+ receipt JSON"))
  + '<div class="row" style="margin-top:34px">'
  + card("라우터 SKILL.md", text="160줄. 참고 문서 11개(2,517줄)는 \"이럴 때만 읽어라\"는 조건이 붙어 있다.")
  + card("수리 절차", text="검사에 실패하면 정해진 수리 순서와 반복 상한을 따른다.")
  + card("보고 규칙", text="자동 검사와 사람 눈 검토를 구분한다. 과정은 답에 늘어놓지 않고 receipt에 둔다.")
  + "</div>",
  "결정적인 검사는 스크립트로 뺀다. 모델의 감에 맡기지 않는다.", center=True)

P("입력 쪽 스크립트, 출력 쪽 스크립트", M,
  '<div class="row">'
  + card("UI/UX Pro Max", lab="★161k · 지식을 찾는다", cls="k",
         items=["스타일 80 · 팔레트 194 · 폰트 짝 74 · UX 규칙 141을 CSV로", "<code>search.py</code>(BM25)로 맞는 줄만 꺼냄", "\"가장 작은 검색 모드부터\"라는 쿼리 계약"])
  + card("Archify", lab="★107k · 결과를 검사한다", cls="o",
         items=["모델 초안을 스키마로 검사", "생성한 HTML을 실제 브라우저로 확인", "결과와 함께 receipt를 남김"])
  + "</div>"
  + aside("곁들임", "anthropics/skills의 xlsx · docx: openpyxl · OOXML로 파일을 고치고 <code>recalc.py</code>로 수식을 다시 계산한다. XSD 117개를 싣는다."),
  "스크립트는 모델 앞에서 지식을 찾거나, 모델 뒤에서 결과를 검사한다.", center=True)

# ── 03. 앱 탑재 Skill ─────────────────────────────────
M = "앱 탑재 Skill"
D("03", M, "HyperFrames", "HTML로 쓴 영상을 로컬 Studio에서 사람이 검토한 뒤 굽는다",
  [("★97k", "GitHub 스타"), ("HTML", "장면 형식"), ("Studio", "로컬 검토 화면")],
  "github.com/heygen-com/hyperframes")

P("HTML 영상 제작", M,
  flow(n("HTML · CSS · JS 장면", "w", "에이전트가 씀"), AR, n("lint · check · snapshot", "pu", "PNG로 확인"), AR,
       n("Studio 검토", "pe", "사람이 보고 고침"), AR, n("render → MP4", "b"))
  + '<div class="row" style="margin-top:34px">'
  + card("Studio 주소를 주고 기다린다", text="확인을 통과해도 바로 렌더하지 않는다. 사람에게 <code>localhost</code> 주소를 주고 검토를 기다린다.")
  + card("클릭한 요소를 읽는다", text="\"이거 고쳐 줘\"는 스크린샷 추측 대신 <code>preview --context</code>로 사람이 고른 요소를 받는다.")
  + "</div>",
  "영상을 편집기로 자르지 않고 HTML로 쓴다. 렌더 전에 사람이 Studio에서 검토한다.", center=True)

P("검토 화면", M,
  table(["화면", "서버", "사람이 하는 일", "에이전트에 돌아가는 길"], [
      ["HyperFrames Studio", "<code>hyperframes preview</code>", "타임라인 · 코드 편집, 요소 클릭", "원본 HTML에 저장, 클릭한 요소를 CLI로 읽음"],
      ["skill-creator 평가 뷰어", "<code>generate_review.py</code>", "결과마다 피드백 작성", "<code>feedback.json</code> → 다음 반복이 읽음"],
      ["MoNooNoM", "<code>xl.py serve</code>", "같은 통합 문서를 직접 편집", "같은 문서를 함께 씀"],
  ], hi=(2,))
  + aside("02와 다른 점", "모두 <code>127.0.0.1</code>에 서버를 띄우고, 사람이 화면을 보며 함께 고치는 동안 에이전트가 기다린다. Archify의 브라우저 검사는 에이전트 혼자 하는 확인이다."),
  "사람이 보는 화면도 Skill 안에 들어간다. MoNooNoM은 제작 사례에서 자세히 본다.")

# ── 04. CLI 연동 Skill ────────────────────────────────
M = "CLI 연동 Skill"
D("04", M, "Google Workspace CLI", "Workspace 전체를 명령으로, 그 명령의 Skill까지 스스로 만든다",
  [("★33k", "GitHub 스타"), ("953점", "Hacker News"), ("95개", "생성되는 Skill")],
  "github.com/googleworkspace/cli · README가 \"Community CLI\"라고 밝힘(공식 gwscli는 따로)")

P("명령 생성", M,
  flow(n("Google Discovery 문서", "pe", "API 설명서"), ARL, n("<code>gws</code> 실행", "pu", "실행 시점에 읽음 · 24시간 캐시"), ARL,
       n("Workspace 명령", "w", "Gmail · Drive · Calendar · Sheets …"))
  + '<div class="row" style="margin-top:34px">'
  + card("고정 목록이 없다", text="API가 늘면 명령도 따라 는다. 손으로 쓴 도우미 명령은 <code>+</code> 접두어로 구분한다.")
  + card("응답 검사 옵션", text="API 응답을 Model Armor로 검사해 프롬프트 주입을 걸러 낸 뒤 에이전트에게 넘길 수 있다.")
  + "</div>",
  "명령 목록이 고정돼 있지 않다. Workspace API 전체가 실행 시점에 명령이 된다.", center=True)

P("Skill 자동 생성", M,
  flow('<div class="col" style="flex:0 0 360px">' + n("CLI 명령 메타데이터", "w") + n("<code>personas.toml</code> · <code>recipes.toml</code>", "w") + "</div>",
       AR, n("<code>gws generate-skills</code>", "pu", "GitHub Actions 매시간"), AR,
       '<div class="col" style="flex:0 0 420px">' + n("서비스 Skill 44개", "w") + n("페르소나 10개", "w") + n("레시피 41개", "w") + "</div>")
  + aside("제외", "위험한 메서드는 Skill을 만들지 않는다: <code>drive files delete</code>, <code>emptyTrash</code>, <code>people batchDeleteContacts</code> 등", warn=True)
  + aside("CLI + Skill", "Playwright는 <code>playwright-cli</code>(★16k)와 그 Skill을, Chrome DevTools MCP(★63k)는 같은 저장소에 CLI와 Skill을 함께 싣는다. Marketing Skills(★65k)는 CLI가 없는 마케팅 도구용 단일 파일 CLI 69개를 싣는다."),
  "CLI가 자기 Skill을 매시간 다시 쓴다. Skill과 CLI 버전이 어긋나지 않는다.", src="workflow cron \"0 * * * *\"")

# ── 05. API 연동 MCP ──────────────────────────────────
M = "API 연동 MCP"
D("05", M, "Cloudflare MCP", "API 2,594개를 도구 3개로: 코드를 써서 찾고 부른다",
  [("2,594개", "API 엔드포인트"), ("3개", "MCP 도구"), ("약 1,100", "도구 목록 토큰")],
  "github.com/cloudflare/mcp · 벤더 공식(★1.2k)")

P("Code Mode", M,
  flow(n("에이전트", "b"), AR, n("<code>search</code>", "pu", "JS로 API 명세 검색"), AR,
       n("<code>execute</code>", "pu", "JS로 <code>cloudflare.request()</code>"), AR, n("결과만 돌려받음", "pe", "한 번에 약 6,000토큰 상한"))
  + '<div class="row" style="margin-top:30px">'
  + '<div class="stat"><p class="v">약 200만</p><p class="k">OpenAPI 명세 원문(토큰)</p></div>'
  + '<div class="stat"><p class="v">1,170,523</p><p class="k">엔드포인트마다 도구 하나(전체 스키마)</p></div>'
  + '<div class="stat"><p class="v o">약 1,100</p><p class="k">Code Mode 도구 3개(<code>docs</code> 포함)</p></div>'
  + "</div>"
  + aside("곁들임", "Docker MCP Gateway(★1.7k): 실행 중에 <code>mcp-find</code> · <code>mcp-add</code>로 서버를 찾아 붙인다. Composio(★31k): 앱 1,000개 이상(README)을 메타 도구로 찾고 인증 · 실행한다."),
  "도구를 다 펼쳐 놓지 않는다. 명세는 서버에 두고 코드로 찾아 부른다.", src="cloudflare/mcp README 표")

# ── 06. 앱 조종 MCP ───────────────────────────────────
M = "앱 조종 MCP"
D("06", M, "KiCad · Blender · Figma", "이미 쓰는 앱에 붙어 채팅에서 조종한다",
  [("★3.8k", "KiCad MCP"), ("★38k", "MCP for Blender"), ("★7.1k", "Figma talk-to")],
  "github.com/mixelpixx/KiCAD-MCP-Server · github.com/ahujasid/mcp-for-blender · github.com/grab/cursor-talk-to-figma-mcp")

P("KiCad MCP 기능", M,
  flow(n("회로도 작성", "w"), AR, n("배치 · 배선", "w", "Freerouting 자동 배선"), AR, n("ERC · DRC 검사", "w"), AR,
       n("부품 · 제조 출력", "w", "JLCPCB 부품 · 제조 파일"))
  + '<div class="row" style="margin-top:34px">'
  + card("어떻게 조작하나", ["KiCad 공식 IPC API와 <code>kicad-cli</code>", "KiCad 안에서 도는 플러그인(<code>gui_driver_plugin</code>)"])
  + card("도구 263개를 다루는 법", ["21개 분류로 나눔", "<code>search_tools</code> · <code>get_category_tools</code>로 필요한 것만 찾아 호출"])
  + "</div>",
  "말로 PCB를 설계한다. 도구가 많으면 한꺼번에 보여 주지 않고 찾아 쓰게 한다.", center=True)

P("Blender 조종", M,
  '<div class="row">'
  + card("코드 실행", text="<code>execute_blender_code</code>로 Blender Python(bpy) 전체에 접근", cls="k")
  + card("눈", text="<code>look</code>으로 렌더 결과를 보고 다시 고친다", cls="k")
  + card("재료", text="Poly Haven · Sketchfab 에셋 검색, Meshy · Tripo · Hunyuan3D 3D 생성", cls="k")
  + "</div>"
  + '<div class="card o"><p class="lab">채팅 안 뷰포트(MCP Apps)</p><p>대화 화면에 3D 뷰포트가 뜨고, 객체를 클릭하면 그 객체가 다음 메시지에 붙는다. "이거 더 크게"가 통한다.</p></div>',
  "채팅 안에서 3D 장면을 만들고 본다. 코드 실행과 렌더 확인이 짝이다.", center=True)

P("플러그인 + MCP 중계 구조", M,
  '<p class="al" style="text-align:left;font-size:22px">Blender</p>'
  + flow(n("에이전트", "b"), AR, n("MCP 서버", "pu", "얇은 중계"), AR, n("로컬 소켓 9876", "w"), AR,
         n("Blender 안 <code>addon.py</code>", "pe", "bpy 실행"))
  + '<p class="al" style="text-align:left;font-size:22px;margin-top:10px">Figma</p>'
  + flow(n("에이전트", "b"), AR, n("MCP 서버", "pu", "얇은 중계"), AR, n("WebSocket 중계", "w", "<code>socket.ts</code>"), AR,
         n("Figma 플러그인", "pe", "캔버스를 직접 고침"))
  + aside("주의", "Blender 소켓 서버에는 인증이 없다(README). 같은 PC의 다른 프로그램도 붙을 수 있다.", warn=True),
  "앱 안 플러그인이 서버를 열고 MCP는 얇게 중계한다. Unity · Ableton · Ghidra도 같은 구조다.")

# ── 07. Skill · MCP 결합 ──────────────────────────────
M = "Skill · MCP 결합"
D("07", M, "claude-seo", "Skill이 판단하고, 데이터원마다 MCP나 스크립트를 골라 붙인다",
  [("★35k", "GitHub 스타"), ("11종", "데이터 확장"), ("20개", "서브에이전트")],
  "github.com/AgriciDaniel/claude-seo")

P("확장 11종", M,
  '<div class="row" style="align-items:center">'
  + '<div style="flex:0 0 360px">' + n("claude-seo Skill", "pu", "판단 · 절차") + "</div>"
  + '<div class="col">'
  + '<p class="al" style="text-align:left;font-size:22px">MCP 서버를 등록하는 확장 5종</p>'
  + chips(["Ahrefs", "DataForSEO", "Firecrawl", "PostHog", "이미지 생성"], "pe")
  + '<p class="al" style="text-align:left;font-size:22px;margin-top:14px">스크립트로 API를 부르는 확장 6종</p>'
  + chips(["Bing Webmaster", "Matomo", "Profound", "SE Ranking", "Shopify", "Unlighthouse"], "pu")
  + "</div></div>"
  + aside("공통", "확장마다 자기 Skill이 하나씩 따라온다. 설치 스크립트가 MCP 설정(<code>~/.claude.json</code>)이나 API 키 파일을 대신 써 준다."),
  "같은 Skill 아래서 데이터원마다 MCP와 스크립트를 골라 쓴다.", src="extensions/*/install.sh, 2026-12-10 확인")

P("감사 분담", M,
  flow(n("SEO 감사 요청", "w"), AR, n("에이전트", "b"), ARL,
       '<div class="chips" style="flex:0 0 780px">' + "".join(
           f'<span class="chip pu">seo-{x}</span>' for x in ["technical", "schema", "geo", "local", "backlinks", "sxo", "drift"])
       + '<span class="chip">외 13개</span></div>')
  + '<div class="row" style="margin-top:34px">'
  + card("서브에이전트 정의", text="<code>agents/seo-*.md</code> 20개. 각자 한 관점만 맡아 병렬로 점검한다.")
  + card("규모", text="스크립트 313개, 테스트 206개가 함께 들어 있다.")
  + "</div>"
  + aside("곁들임", "n8n-mcp(★23k) + n8n-skills(★6.8k): 노드 DB를 넣은 MCP와 그 사용법 Skill을 짝으로 낸다. Knowledge Work Plugins: <code>~~CRM</code> 같은 자리표시자를 회사 MCP로 채운다."),
  "판단은 Skill과 서브에이전트가 나눠 맡고, 데이터는 확장이 가져온다.")

# ── 공통 패턴 ─────────────────────────────────────────
M = "공통 패턴"
P("판단 · 실행 · 지식의 자리", M,
  table(["갈래", "사례", "판단(글)", "실행(도구)", "지식"], [
      ["01", "LLM Wiki", "init · ingest · query · lint 지시문", "에이전트의 파일 편집", "쌓이는 <code>wiki/</code>"],
      ["02", "Archify", "라우터 SKILL.md", "<code>finalize</code> 검사 단계", "조건부 참고 문서 11개"],
      ["03", "HyperFrames", "영상 문법 Skill", "CLI · 렌더러 · Studio", "블록 레지스트리"],
      ["04", "Workspace CLI", "생성된 Skill 95개", "<code>gws</code> CLI", "Discovery 문서"],
      ["05", "Cloudflare", "에이전트가 쓰는 코드", "<code>search</code> · <code>execute</code>", "서버에 둔 API 명세"],
      ["06", "KiCad · Blender", "번들 Skill · 대화", "MCP + 앱 안 플러그인", "도구 분류 · 렌더 확인"],
      ["07", "claude-seo", "SKILL.md + 서브에이전트 20개", "MCP 5종 · 스크립트 6종", "관점별 에이전트 정의"],
  ]),
  "판단은 글에, 실행은 도구에 둔다. 갈래마다 다른 것은 도구가 어디 있느냐다.")

P("규모 대응 방식", M,
  '<div class="row">'
  + card("찾게 한다", ["KiCad: 도구 263개 → <code>search_tools</code>", "Cloudflare: API 2,594개 → <code>search</code>"], cls="k", lab="도구가 많을 때")
  + card("검색하게 한다", ["UI/UX Pro Max: CSV + BM25", "LLM Wiki: 색인 먼저, 커지면 검색 도구"], cls="k", lab="지식이 클 때")
  + card("조건을 붙인다", ["Archify: 참고 문서마다 읽을 조건", "K-Dense: 참조 문서 82개 중 고른 것만"], cls="k", lab="문서가 길 때")
  + card("생성한다", ["Workspace CLI: Skill 95개를 매시간", "명령도 Discovery로 실행 시점에"], cls="k", lab="자주 바뀔 때")
  + "</div>",
  "도구와 지식이 커질수록 한 번에 다 넣지 않는다.", center=True)

P("갈래를 옮겨 가는 Skill", M,
  flow(n("<code>index.md</code>만", "pu", "01 · 문서 중심"), AR,
       n("검색 스크립트", "pu", "02 · 스크립트 탑재"), AR,
       n("qmd CLI · MCP", "pe", "04 · 05 · 로컬 검색 엔진"), AR,
       n("위키 MCP 서비스", "pe", "05 · 07 · 여러 사람이 함께"))
  + '<div class="row" style="margin-top:34px">'
  + card("원문의 권고", text="Karpathy의 LLM Wiki gist: 작을 때는 색인 파일로 충분하다. 커지면 검색을 붙이는데, qmd(CLI · MCP)나 직접 짠 간단한 검색 스크립트 중 고른다. 모두 선택 사항이다.")
  + card("발표자 구현", text="그래프 뷰어 스크립트, 압축 전 대화를 남기는 hook, 서버 쪽 위키 에이전트를 MCP로 여는 설계 초안(2026-06).")
  + "</div>",
  "처음부터 큰 도구를 붙이지 않는다. 글로 시작해 막히는 곳에 도구를 더한다.", center=True)

# ── 제작 사례 ─────────────────────────────────────────
D("+", "제작 사례", "직접 만든 Skill", "03 갈래로 만든 엑셀 Skill MoNooNoM과 Skill을 만드는 Skill skill-creator",
  [("42개", "MoNooNoM 커밋"), ("64개", "Skill 폴더 파일"), ("18개", "skill-creator 파일")],
  "github.com/JISUlicious/monoonom · github.com/anthropics/skills")
M = "제작 사례"
P("xlsx와 MoNooNoM", M,
  '<div class="row">'
  + card("xlsx", lab="anthropics/skills · 02 스크립트 탑재", items=["openpyxl로 파일을 직접 고침", "LibreOffice로 수식 재계산(<code>recalc.py</code>)", "결과는 파일로 확인"], cls="k")
  + card("MoNooNoM", lab="발표자 프로젝트 · 03 앱 탑재", items=["로컬 서버(<code>127.0.0.1</code>)가 통합 문서를 엶", "사람은 미리보기 화면에서, 에이전트는 <code>xl.py</code>로 같은 문서를 고침", "서로의 변경이 바로 보임"], cls="o")
  + "</div>"
  + aside("실제로", "화면 언급 없는 단순 편집 요청에서 Sonnet · Opus는 xlsx를 골랐다. 두 Skill은 발동을 두고 경쟁한다."),
  "같은 엑셀 일, 두 갈래. 파일을 고칠지, 같은 화면에서 함께 고칠지.")

P("MoNooNoM 구성", M,
  '<div class="row" style="flex:0 0 auto">'
  + '<div class="stat"><p class="v">한 달</p><p class="k">2026-11-04 ~ 12-02, 커밋 42개</p></div>'
  + '<div class="stat"><p class="v">64개</p><p class="k">Skill 폴더 안 파일</p></div>'
  + '<div class="stat"><p class="v">1.75만</p><p class="k">코드 줄 수(Python 서버 · 웹 화면 JS · 수식 엔진)</p></div>'
  + "</div>"
  + flow(n("원본 <code>.agents/skills/monoonom</code>", "pu", "Codex · Cursor · Gemini CLI 등이 읽음"), ARL,
         '<div class="col" style="flex:0 0 640px">'
         + n("<code>.claude/skills</code> 링크 → Claude Code", "w")
         + n("<code>.claude-plugin</code> → plugin 마켓플레이스", "w")
         + n("<code>npx skills add</code> → 여러 하니스", "w") + "</div>")
  + aside("두 판", "SKILL.md는 이식판과 Claude Code판(<code>allowed-tools</code> 포함) 두 개. Claude Code판은 스크립트가 생성한다."),
  "Skill 폴더 하나에 웹앱 전체가 들어 있다. 원본 하나를 링크와 생성으로 여러 하니스에 배포한다.")

P("MoNooNoM 평가", M,
  '<div class="row" style="align-items:flex-start">'
  + '<div style="flex:0 0 760px">' + table(["모델", "발동(10개)", "오발동 없음(10개)", "기대 항목(23개)"], [
      ["Haiku", "5", "10", "12"], ["Sonnet", "8", "10", "21"], ["Opus", "8", "10", "21"]]) + "</div>"
  + '<div class="col">'
  + card("Skill을 안 부르면", text="Haiku는 xlsx 안의 XML을 직접 고치고, 묻지 않고 원본 파일을 덮어썼다.", cls="o")
  + card("권한 설정 하나로", text="<code>allowed-tools</code> 때문에 Skill 호출이 권한 요청이 됐고, <code>-p</code> 실행에서 조용히 거부됐다.", cls="o")
  + "</div></div>",
  "Skill을 안 부르면 원본을 덮어쓰고, 권한 설정 하나로 Skill이 조용히 꺼진다.",
  src="자체 평가 실행기, 2026-11-05, 모델별 1회")

P("skill-creator 구성", M,
  '<div class="row" style="align-items:center">'
  + '<div class="card k" style="flex:0 0 900px"><div class="tree">'
  + 'skill-creator/\n  <b>SKILL.md</b>          <i>485줄: 만들기 · 평가 · 개선 절차</i>\n  agents/           <i>서브에이전트 지시서 3개</i>\n    grader · comparator · analyzer\n  scripts/          <i>8개</i>\n    run_eval · run_loop · improve_description\n    aggregate_benchmark · generate_report · …\n  eval-viewer/      <i>결과를 보는 화면</i>'
  + "</div></div>"
  + '<div class="col">'
  + '<div class="stat"><p class="v o">18개</p><p class="k">파일</p></div>'
  + '<div class="stat"><p class="v">약 5,650줄</p><p class="k">공개판(anthropics/skills) 기준</p></div>'
  + "</div></div>",
  "Skill을 만드는 Skill. 하위 에이전트 지시서, 평가 스크립트, 검토 화면까지 폴더 하나에 있다.")

P("평가 루프", M,
  '<p class="al" style="text-align:left;font-size:22px">품질 루프: 결과가 좋아졌나</p>'
  + flow(n("테스트 질문", "w"), AR, n("Skill 있음 / 없음", "pu", "서브에이전트로 동시 실행"), AR, n("채점", "pu", "grader"), AR,
         n("벤치마크", "w", "통과율 · 시간 · 토큰"), AR, n("사람 피드백", "pe", "평가 뷰어"))
  + '<p class="al" style="text-align:left;font-size:22px;margin-top:14px">발동 루프: 제때 불리나</p>'
  + flow(n("질문 20개", "w", "써야 할 것 · 헷갈리는 것"), AR, n("질문마다 3회", "pu"), AR, n("학습 60% · 검증 40%", "pu"), AR,
         n("설명 개선 최대 5회", "pu"), AR, n("검증 점수로 선택", "b")),
  "결과가 좋아졌는지와 제때 불리는지를 따로 잰다.", center=True)

P("측정 오류", M,
  '<div class="row" style="align-items:stretch">'
  + card("병렬 10개", cls="k", lab="처음", num="6%",
         text="발동 루프가 실행마다 임시 명령 파일을 같은 폴더에 만들었다. 사본 10개가 동시에 보여, 다른 사본을 부르면 미발동으로 셌다.")
  + '<div class="flow" style="flex:0 0 auto">' + ARL + "</div>"
  + card("실행마다 별도 폴더", cls="o", lab="고친 뒤", num="35 / 36",
         text="학습 질문 12개 모두 통과, 검증 8개 중 7개, 오발동 0. 설명은 고칠 필요가 없었다.")
  + "</div>",
  "평가 도구도 검증한다. 병렬 실행만으로 결과가 뒤집혔다.",
  src="MoNooNoM 발동 루프, Sonnet, 2026-12-08, 질문마다 3회. 6%는 처음 실행의 recall")

P("작성 요령", M,
  '<div class="row">'
  + card("설명은 들이밀듯이", text="Claude는 Skill을 덜 부르는 쪽으로 기운다. 언제 써야 하는지를 넉넉히 적는다.", cls="k")
  + card("MUST 대신 이유", text="대문자 명령보다 왜 그래야 하는지를 설명한다.", cls="k")
  + card("반복되는 코드는 번들", text="테스트 실행마다 비슷한 스크립트를 새로 짜면, 그 스크립트를 Skill에 넣는다.", cls="k")
  + card("듣는 사람의 말로", text="이제 배관공도 터미널을 연다. 용어를 사용자에 맞춘다.", cls="k")
  + "</div>",
  "skill-creator의 SKILL.md가 권하는 쓰는 법. 셋째가 01에서 02로 옮겨 가는 순간이다.", center=True)

# ── 맺음 ──────────────────────────────────────────────
M = "맺음"
P("내 업무 Skill 양식", M,
  table(["칸", "적을 것", "예: 주간 매출 보고"], [
      ["이름 · 설명", "무엇을 하고, 언제 불러야 하나", "주간 매출 엑셀을 요약해 보고서 초안을 만든다. \"이번 주 매출\" 요청에 쓴다"],
      ["출력 형식", "결과물의 모양", "표 1개 + 세 줄 요약 + 차트 1개"],
      ["절차", "순서대로 할 일", "파일 확인 → 지난주와 비교 → 이상치 표시 → 초안"],
      ["판단 기준", "무엇을 보고 정하나", "전주 대비 ±20%는 이상치로 표시"],
      ["필요한 도구", "글만? 스크립트? CLI? MCP?", "처음엔 글만. 반복되면 집계 스크립트, 사내 드라이브는 MCP"],
      ["테스트 질문", "불려야 할 말과 아닌 말", "\"매출 요약해 줘\" / \"매출 파일 이름 바꿔 줘\""],
  ]),
  "skill-creator의 첫 질문(무엇 · 언제 · 출력 형식 · 테스트)에서 출발해 칸을 채운다. 도구 칸은 01부터.")

_no[0] += 1
slides.append(f"""<section id="s{_no[0]:02d}" class="step">
<div class="sh"><h2>같은 모델, 다른 일</h2><p class="meta">맺음 · {_no[0]:02d}</p></div>
<div class="bd c">
<p class="big">에이전트를 바꾸는 건<br><em>모델보다 확장</em>이다</p>
<p style="font-size:34px;line-height:1.5;color:#3A3A36;margin-top:24px">글로 시작하고, 반복되면 스크립트로, 바깥에 닿아야 하면 CLI나 MCP로. 사람이 볼 자리는 화면으로.</p>
</div>
<div class="nl"></div><p class="cap">질의응답</p>
</section>""")

# ── 부록 ──────────────────────────────────────────────
MA = "부록"
page("a1", "배포 · 이식", f"{MA} · A1",
     table(["사례", "방식"], [
         ["npx skills (Vercel)", "하니스 약 80종 설치기. npm 주 530만"],
         ["spec-kit (GitHub)", "명령 원본을 하니스 41종 형식으로 생성, hook 이벤트 이름까지 변환"],
         ["Impeccable", "하니스 폴더 20여 개를 생성하고 hook까지 이식"],
         ["Financial Services (Anthropic)", "한 원본을 Cowork plugin과 Managed Agent로 배포"],
         ["MoNooNoM", "원본 하나 → Claude Code 링크 · plugin · npx skills"],
     ]),
     "원본 하나를 두고 하니스마다 맞는 모양으로 만들어 낸다.")

page("a2", "hook 활용", f"{MA} · A2",
     '<div class="row">'
     + card("context-mode", lab="★35k", text="hook이 큰 도구 출력을 막고 MCP 샌드박스로 돌려 컨텍스트를 아낀다.", cls="k")
     + card("claude-mem", lab="★122k", text="관찰자 LLM이 작업 기록으로 기억을 만들고, MCP로 단계적으로 꺼낸다.", cls="k")
     + card("planning-with-files", lab="★28k", text="계획 파일을 마치기 전에는 종료를 막는 stop hook.", cls="k")
     + "</div>",
     "Skill과 MCP 바깥에서 에이전트의 길을 돌리는 장치가 hook이다.", center=True)

page("a3", "보안 주의", f"{MA} · A3",
     '<div class="row">'
     + card("로컬 서버", ["Blender MCP 소켓: 인증 없음(README)", "MoNooNoM: URL 토큰", "HyperFrames Studio: <code>127.0.0.1</code> + Host 허용 목록"], cls="k")
     + card("코드 실행", ["Cloudflare workerd 취약점 5건(Check Point, 2026-08, 고쳐짐)", "앱 조종 MCP는 앱 안에서 임의 코드를 실행"], cls="k")
     + card("Skill의 바깥 연결", ["Archify: 생성마다 업데이트 확인, 업데이트 때 외부 <code>llms.txt</code> 절차를 따름", "모드 변경 요청 시 전역 <code>CLAUDE.md</code>에 직접 씀"], cls="k")
     + "</div>"
     + aside("뺀 것", "약관 위험: slack-mcp-server stealth mode, LinkedIn MCP, notebooklm-skill, 탐지 회피 브라우저 Skill", warn=True),
     "로컬 서버, 코드 실행, 바깥 연결은 편한 만큼 열리는 문도 넓다.")

page("a4", "출처", f"{MA} · A4",
     '<div class="row" style="align-items:flex-start">'
     + '<div class="card f"><p class="lab">갈래별 대표(★는 2026-12-08 ~ 10 기준)</p><div class="tree" style="font-size:18px;line-height:1.55">'
     + "github.com/JISUlicious/wiki-on-ai-and-agents\ngithub.com/tt-a1i/archify\ngithub.com/heygen-com/hyperframes\ngithub.com/googleworkspace/cli\ngithub.com/cloudflare/mcp\ngithub.com/mixelpixx/KiCAD-MCP-Server\ngithub.com/ahujasid/mcp-for-blender\ngithub.com/grab/cursor-talk-to-figma-mcp\ngithub.com/AgriciDaniel/claude-seo"
     + "</div></div>"
     + '<div class="card f"><p class="lab">곁들임 · 제작 사례 · 부록</p><div class="tree" style="font-size:18px;line-height:1.55">'
     + "github.com/blader/humanizer\ngithub.com/K-Dense-AI/scientific-agent-skills\ngithub.com/nextlevelbuilder/ui-ux-pro-max-skill\ngithub.com/coreyhaines31/marketingskills\ngithub.com/docker/mcp-gateway · ComposioHQ/composio\ngithub.com/czlonkowski/n8n-mcp\ngithub.com/anthropics/knowledge-work-plugins\ngithub.com/JISUlicious/monoonom\ngithub.com/anthropics/skills (xlsx, skill-creator)"
     + "</div></div></div>",
     "평가 수치: MoNooNoM docs/dev/skill-evals.md(2026-11-05), 발동 루프 재실행(2026-12-08). Archify는 v3.3.5 소스 기준.")

# ── 묶기 ──────────────────────────────────────────────
common = (HERE / "common.css").read_text(encoding="utf-8")
theme = (HERE / "theme.css").read_text(encoding="utf-8")
controls = (HERE / "controls.html").read_text(encoding="utf-8")
html = f"""<!doctype html>
<html lang="ko">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>엑셀부터 Blender까지</title>
<meta name="claude:search" content="Agent Skills와 MCP 활용 사례를 구현 방식 일곱 갈래로 나눠 소개하는 45쪽 발표 슬라이드입니다. 키보드나 버튼으로 넘기고, 목록 · 펜 · 리허설 타이머를 쓸 수 있습니다. 밝은 회색 바탕에 주황 포인트, 알약 모양 노드 도식과 표로 구성된 HTML 덱입니다.">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Space+Grotesk:wght@400..700&family=Noto+Sans+KR:wght@400;500;700&display=swap" rel="stylesheet">
{common}
{theme}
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
