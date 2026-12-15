"""발표 "AI 에이전트 활용" 덱을 한 HTML로 만든다.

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


def clip(name, poster, h=600):
    """img/ 아래 MP4를 base64로 넣어 자동 · 반복 재생한다. PDF에는 poster 그림이 찍힘."""
    import base64
    v = base64.b64encode((HERE / "img" / name).read_bytes()).decode()
    p = base64.b64encode((HERE / "img" / poster).read_bytes()).decode()
    return (f'<video class="shot" src="data:video/mp4;base64,{v}" poster="data:image/jpeg;base64,{p}" '
            f'muted loop playsinline preload="none" style="height:{h}px;width:auto;object-fit:contain"></video>'
            # 인쇄(?print=)에서는 재생하지 않아 PDF에 poster가 찍히게 함
            '<script>if(!/[?&]print=/.test(location.search))document.currentScript.previousElementSibling.play()</script>')


def shot(name, h=622, w=None):
    """img/ 아래 그림을 base64로 넣는다. 덱 한 파일로 아티팩트 · PDF에 그대로 쓰기 위함."""
    import base64
    b = base64.b64encode((HERE / "img" / name).read_bytes()).decode()
    size = f"height:{h}px" + (f";width:{w}px" if w else ";width:auto")
    return (f'<img class="shot" src="data:image/jpeg;base64,{b}" alt="" '
            f'style="{size};object-fit:contain">')


def chips(items, cls=""):
    return '<div class="chips">' + "".join(f'<span class="chip {cls}">{i}</span>' for i in items) + "</div>"


# ── 표지 ──────────────────────────────────────────────
slides.append("""<section id="cover" class="cover">
<p class="kicker">발표 보조 자료</p>
<div class="tl">
<div class="bar"></div>
<h1>AI 에이전트 활용</h1>
<p class="sub">Skill과 MCP를 통한 다양한 에이전트 확장 사례</p>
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
P("에이전트 활용 분야", M,
  '<div class="row">' + "".join([
      card("지식 위키", lab="연구 · 학습", text="자료를 넣으면 서로 연결된 위키 페이지를 구성하고 관리", cls="k"),
      card("아키텍처 다이어그램", lab="개발 · 문서화", text="아이디어나 코드베이스로부터 HTML 구조도 작성", cls="k"),
      card("HTML 영상 생성", lab="영상", text="웹 기술인 HTML로 움직이는 영상을 제작", cls="k"),
  ]) + "</div>"
  + '<div class="row" style="margin-top:24px">' + "".join([
      card("메일 · 문서 · 일정", lab="회사 공통 업무", text="Gmail, Drive, Calendar 등 Workspace 전체를 명령으로 처리", cls="k"),
      card("클라우드 계정 관리", lab="인프라", text="수천 개의 복잡한 서버 관리 API를 코드로 호출", cls="k"),
      card("3D 장면 · UI 디자인", lab="창작 · 디자인", text="UI 디자인이나 3D 모델링을 대화형으로 작업", cls="k"),
  ]) + "</div>",
  "코딩 에이전트에 Skill과 MCP를 구성해 다양한 분야의 기능으로 확장", center=True)

P("모델과 확장", M,
  '<div class="flow" style="justify-content:center;gap:0;margin-top:40px">'
  + n("같은 모델 · 에이전트", "b") + ARL
  + '<div class="col" style="flex:0 0 400px">'
  + n("Skill", "pu", "작업 절차 · 판단 · 자료") + n("MCP", "pe", "바깥 시스템과의 연결")
  + "</div>" + ARL
  + '<div class="col" style="flex:0 0 480px">'
  + n("위키 · 다이어그램 · 영상", "w") + n("Workspace · 클라우드 업무", "w") + n("3D · UI 디자인", "w")
  + "</div></div>",
  "같은 모델과 에이전트에 다양한 확장 기능을 부여",
  center=True)

# ── Skill · MCP ───────────────────────────────────────
M = "Skill · MCP"
P("Agent Skills", M,
  '<div class="row" style="align-items:stretch">'
  + '<div class="card k" style="flex:0 0 700px"><p class="lab">폴더 구성</p><div class="tree">'
  + 'my-skill/\n  <b>SKILL.md</b>     <i>이름 · 설명 + 본문</i>\n  scripts/     <i>실행할 코드</i>\n  references/  <i>필요할 때 읽는 문서</i>\n  assets/      <i>템플릿 · 데이터</i>'
  + "</div></div>"
  + '<div class="col">'
  + card("1. 설명", lab="항상", text="에이전트 컨텍스트에 늘 들어 있는, Skill의 역할과 기능에 대한 설명")
  + card("2. 본문", lab="부를 때", text="Skill로 수행할 작업의 절차와 판단 기준 등 지시사항")
  + card("3. 자원", lab="필요할 때만", text="필요에 따라 활용할 데이터, 에셋, 스크립트")
  + "</div></div>",
  "특화된 기능의 절차와 규칙을 담은 작업 명세서")

P("MCP", M,
  '<div class="row" style="align-items:stretch;flex:0 0 auto;gap:0">'
  + '<div class="card k" style="flex:0 0 420px;display:flex;flex-direction:column;justify-content:center;gap:16px">'
  + '<p class="lab">MCP 클라이언트</p>' + n("에이전트", "b", "Claude Code · Cursor …") + "</div>"
  + '<div style="flex:0 0 150px;display:flex;flex-direction:column;justify-content:center;align-items:center;gap:8px">'
  + '<p class="al">도구 목록</p>' + ARB + '<p class="al">호출 · 결과</p></div>'
  + '<div class="card k" style="flex:0 0 560px"><p class="lab">MCP 서버 · 날씨 서버의 예</p>'
  + '<div class="col" style="gap:12px;margin-top:8px">'
  + n("<code>get_forecast</code>", "pu sm", "지역 날씨 예보") + n("<code>get_alerts</code>", "pu sm", "기상 특보")
  + '<p class="al">함수(도구)마다 이름 · 설명 · 인자</p></div></div>'
  + '<div style="flex:0 0 130px;display:flex;align-items:center;justify-content:center">' + AR + "</div>"
  + '<div class="card f" style="flex:1 1 0;display:flex;flex-direction:column;justify-content:center;gap:16px">'
  + '<p class="lab">바깥 시스템</p>' + n("날씨 API", "pe", "기상 예보 · 특보 데이터") + "</div>"
  + "</div>"
  + '<div class="row">'
  + card("클라이언트", text="에이전트 내부에서 MCP 서버에 접속 및 호출")
  + card("서버", text="사용할 수 있는 함수를 도구로 공개하고, 들어온 호출을 처리")
  + card("함수(도구)", text="바깥 시스템에서 실제 작업을 수행하고 결과를 반환")
  + "</div>",
  "에이전트에게 도구를 제공하는 표준 연결 방식", center=True)

P("Skill과 MCP의 역할", M,
  '<div class="row">'
  + card("Skill = 작업 지시서", cls="f big2", lab="절차 · 판단 · 자료", text="작업 절차와 판단 기준, 작업에 필요한 추가 자료와 도구를 포함")
  + card("MCP = 작업 도구", cls="f big2", lab="연결 · 실행", text="외부 도구를 사용할 수 있게 함")
  + "</div>",
  "에이전트의 기능을 확장하는 표준 기술", center=True)

P("구현 사례", M,
  table(["", "구현 방향", "사례", "작업 흐름"], [
      ["01", "문서 중심 Skill", "<b>LLM Wiki</b> · humanizer · K-Dense", "글: 절차와 참조 문서"],
      ["02", "스크립트 탑재 Skill", "<b>Archify</b> · UI/UX Pro Max · anthropics xlsx · docx", "Skill 안 스크립트, 한 번 돌고 끝"],
      ["03", "앱 탑재 Skill", "<b>HyperFrames</b> · skill-creator 평가 뷰어 · MoNooNoM", "Skill이 띄운 로컬 화면"],
      ["04", "CLI 연동 Skill", "<b>Google Workspace CLI</b> · Playwright CLI · Chrome DevTools · Marketing Skills", "셸에서 CLI 명령 실행"],
      ["05", "API 연동 MCP", "<b>Cloudflare MCP</b> · Docker MCP Gateway · Composio", "MCP 서버 → 원격 API"],
      ["06", "앱 조종 MCP", "<b>Blender</b>", "MCP → 실행 중인 앱"],
      ["07", "Skill · MCP 결합", "<b>n8n-mcp + n8n-skills</b> · claude-seo · Knowledge Work Plugins", "Skill이 MCP 도구 사용 절차를 안내"],
  ]),
  "Skill과 MCP의 기능 범위에 따라 다양한 구현 방식. 필요에 따라 함께 동작하도록 구성")

# ── 01. 문서 중심 Skill ───────────────────────────────
M = "문서 중심 Skill"
D("01", M, "LLM Wiki", "개인화 위키 구축을 위한 자료 요약 및 정리 자동화",
  [],
  "Andrej Karpathy \"LLM Wiki\" gist(2026-04-04) · 구현: github.com/JISUlicious/wiki-on-ai-and-agents")

P("LLM Wiki 구조", M,
  '<div class="row" style="align-items:stretch">'
  + '<div class="card k" style="flex:0 0 900px"><p class="lab">발표자 구현의 파일 구성</p><div class="tree" style="font-size:22px;line-height:1.55">'
  + 'wiki-on-ai-and-agents/\n'
  + '  <b>CLAUDE.md</b>             <i>스키마: 페이지 종류 · 규칙</i>\n'
  + '  .claude/skills/wiki/  <i>SKILL.md + init · ingest · query · lint</i>\n'
  + '  sources/              <i>원본 자료 · 사람이 넣음 · 고치지 않음</i>\n'
  + '  wiki/                 <i>LLM이 쓰고 고치는 페이지</i>\n'
  + '    <b>index.md</b>            <i>전체 목록 · 질문 때 먼저 읽음</i>\n'
  + '    log.md · overview.md\n'
  + '    sources/            <i>자료별 요약</i>\n'
  + '    concepts/           <i>개념</i>\n'
  + '    entities/           <i>인물 · 회사 · 도구</i>\n'
  + '    queries/            <i>좋은 답을 남긴 페이지</i>\n'
  + '    comparisons/        <i>비교</i>'
  + "</div></div>"
  + '<div class="col" style="justify-content:center">'
  + card("ingest", lab="넣기", text="자료 하나를 요약하고 관련 개념 · 인물 페이지를 함께 수정. index와 log도 갱신", cls="k")
  + card("query", lab="묻기", text="위키의 페이지들을 검색해서 사용자의 질문에 답변. 좋은 문답은 queries/에 추가로 저장", cls="o")
  + card("lint", lab="점검", text="모순, 낡은 주장, 고아 페이지, 빠진 연결 점검", cls="k")
  + "</div></div>",
  "index, log, 문서 간 참조 링크로 연결된 위키를 구성")

P("LLM Wiki 화면", M,
  '<div class="row" style="align-items:center">'
  + shot("wiki.jpg", 600)
  + '<div class="col" style="justify-content:center">'
  + card("Obsidian으로 연 위키", lab="발표자 위키", cls="k",
         items=["왼쪽: <code>wiki/</code> 폴더 구성", "오른쪽: 문서 간 참조 링크 그래프", "점 하나가 페이지 하나"])
  + "</div></div>",
  "에이전트가 정리한 위키를 사람이 Obsidian에서 열람하는 화면")

P("지식을 담는 방식", M,
  '<div class="row">'
  + card("humanizer", lab="★79k · 지식 내장", cls="k",
         items=["AI 티가 많이 나는 문서를 수정하는 방법을 기술", "Skill 안에 AI 티가 나는 패턴을 정보로 포함", "실행 스크립트 없이 문서만으로 동작"])
  + card("LLM Wiki", lab="발표자 구현 · 지식 축적", cls="o",
         items=["Skill에는 init · ingest · query · lint 절차만 기술", "지식은 사용자 폴더 <code>wiki/</code>에 축적", "폴더 내 문서 정리와 관리 방법, 검색 방법을 기술"])
  + "</div>",
  "작업 수행에 필요한 지식과 절차를 문서만으로 구성", center=True)

# ── 02. 스크립트 탑재 Skill ───────────────────────────
M = "스크립트 탑재 Skill"
D("02", M, "Archify", "아이디어나 코드베이스로부터 HTML 구조도 작성과 검사 자동화",
  [],
  "github.com/tt-a1i/archify · v3.3.5 기준")

P("Archify 파이프라인", M,
  flow(n("요청", "w", "아이디어 · 코드베이스"), AR, n("모델", "b", "<code>candidate.json</code> 초안"), AR,
       n("<code>finalize</code>", "pu", "스키마 → 생성 → 정적 검사 → 브라우저 검사"), AR,
       n("HTML 한 장", "pe", "+ receipt JSON"))
  + '<div class="row" style="margin-top:34px">'
  + card("라우터 SKILL.md", text="개별 단위 작업에 필요한 파일들과 그 파일의 사용 조건을 명시")
  + card("수리 절차", text="검사 실패 시 정해진 수리 순서와 반복 상한을 따름")
  + card("보고 규칙", text="자동 검사와 사람 검토를 구분해 보고하고, 진행 과정은 receipt에 기록")
  + "</div>",
  "모델은 초안 작성, 형식 검사와 렌더링은 스크립트가 처리", center=True)

P("Archify 결과", M,
  '<div class="row" style="align-items:center;justify-content:center;gap:60px">'
  + shot("archify.jpg", 622)
  + '<div class="col" style="flex:0 0 760px;justify-content:center">'
  + card("요청", text="에이전트 서버 저장소 .jus(adk-cc)의 시스템 구조도", cls="k")
  + card("결과", cls="o", items=["노드 11개, HTML 한 장", "<code>finalize</code> 자동 검사 4개 통과", "validate · deliver · check · browser-check"])
  + "</div></div>",
  "HTML로 구성된 코드베이스의 구조도")

P("결과 검사 스크립트", M,
  '<div class="row">'
  + card("Anthropic Office Skills", lab="★207k · 문서 편집", cls="k",
         items=["docx · xlsx · pptx(OOXML) 파일을 생성 · 편집", "편집 절차와 주의점은 SKILL.md에 기술", "<code>validate.py</code>가 XSD로 파일 구조 검사, <code>recalc.py</code>로 수식 재계산"])
  + card("Archify", lab="★107k · 결과 검사", cls="o",
         items=["모델 초안을 스키마로 검사", "생성한 HTML을 실제 브라우저로 확인", "결과와 함께 receipt 기록"])
  + "</div>",
  "지식과 절차는 문서로, 엄격한 규칙은 스크립트로", center=True)

# ── 03. 앱 탑재 Skill ─────────────────────────────────
M = "앱 탑재 Skill"
D("03", M, "HyperFrames", "HTML 기반 영상 제작과 로컬 화면을 통한 사람 검토",
  [],
  "github.com/heygen-com/hyperframes")

P("HTML 영상 제작", M,
  flow(n("HTML · CSS · JS 장면", "w", "에이전트 작성"), AR, n("lint · check · snapshot", "pu", "PNG로 확인"), AR,
       n("Studio 검토", "pe", "사람이 확인 · 수정"), AR, n("render → MP4", "b"))
  + '<div class="row" style="margin-top:34px">'
  + card("검토 후 렌더링", text="검사를 통과해도 바로 렌더링하지 않고, 사람에게 <code>localhost</code> 주소를 전달한 뒤 검토 대기")
  + card("선택한 요소 전달", text="\"이거 고쳐 줘\" 요청 시 스크린샷 추측 대신 <code>preview --context</code>로 사람이 선택한 요소를 읽음")
  + "</div>",
  "편집기 대신 HTML로 영상을 작성하고, 렌더링 전 로컬 화면에서 사람이 검토", center=True)

P("HyperFrames 결과", M,
  '<div class="row" style="justify-content:space-between;align-items:center">'
  + clip("dogs.mp4", "dogs-poster.jpg", 400)
  + shot("hf-studio.jpg", 400)
  + "</div>"
  + '<div class="row" style="margin-top:22px">'
  + card("작업", text="HTML과 SVG로 애니메이션을 구성", cls="k")
  + card("결과", text="HTML 한 파일(SVG 도형 + GSAP), <code>check</code> 오류 0건, <code>render</code>로 8초 MP4", cls="o")
  + card("Studio", text="미리보기 · 타임라인 · 요소 선택으로 사람이 검토 · 수정")
  + "</div>",
  "결과물을 확인하고 추가 작업하는 UI를 함께 제공")

P("검토 화면", M,
  table(["화면", "서버", "사람이 하는 일", "에이전트가 하는 일"], [
      ["HyperFrames Studio", "<code>hyperframes preview</code>", "타임라인 · 코드 편집, 요소 클릭", "원본 HTML에 저장, 클릭한 요소를 CLI로 읽음"],
      ["skill-creator 평가 뷰어", "<code>generate_review.py</code>", "결과마다 피드백 작성", "<code>feedback.json</code> → 다음 반복이 읽음"],
      ["MoNooNoM", "<code>xl.py serve</code>", "같은 통합 문서를 직접 편집", "같은 문서를 함께 씀"],
  ]),
  "사람이 보는 화면까지 Skill에 포함", center=True)

# ── 04. CLI 연동 Skill ────────────────────────────────
M = "CLI 연동 Skill"
D("04", M, "Google Workspace CLI", "Gmail · Drive · Calendar 등 Workspace 업무의 명령 실행과 Skill 자동 생성",
  [],
  "github.com/googleworkspace/cli")

P("명령 생성", M,
  flow(n("Google Discovery 문서", "pe", "API 설명서"), ARL, n("<code>gws</code> 실행", "pu", "실행 시점에 읽음 · 24시간 캐시"), ARL,
       n("Workspace 명령", "w", "Gmail · Drive · Calendar · Sheets …"))
  + '<div class="row" style="margin-top:34px">'
  + card("고정 목록 없음", text="API가 늘면 명령도 함께 증가. 직접 작성한 도우미 명령은 <code>+</code> 접두어로 구분")
  + card("응답 검사 옵션", text="API 응답을 Model Armor로 검사해 프롬프트 주입을 거른 뒤 에이전트에 전달")
  + "</div>",
  "Workspace API 전체를 실행 시점에 명령으로 생성", center=True)

P("Skill 자동 생성", M,
  flow('<div class="col" style="flex:0 0 360px">' + n("CLI 명령 메타데이터", "w") + n("<code>personas.toml</code> · <code>recipes.toml</code>", "w") + "</div>",
       AR, n("<code>gws generate-skills</code>", "pu", "GitHub Actions 매시간"), AR,
       n("변경 시 PR", "pu", "병합 후 main 반영"), AR,
       '<div class="col" style="flex:0 0 420px">' + n("서비스 Skill 44개", "w") + n("페르소나 10개", "w") + n("레시피 41개", "w") + "</div>")
  + aside("제외", "위험한 메서드는 Skill 생성에서 제외: <code>drive files delete</code>, <code>emptyTrash</code>, <code>people batchDeleteContacts</code> 등", warn=True),
  "매시간 Skill을 다시 생성하고, 바뀐 내용은 PR로 올려 CLI와 Skill 버전을 일치", src="generate-skills.yml: cron \"0 * * * *\", 변경 없으면 건너뜀, 변경 시 chore/sync-skills PR. 2026-12-15 확인", center=True)

# ── 05. API 연동 MCP ──────────────────────────────────
M = "API 연동 MCP"
D("05", M, "Cloudflare MCP", "클라우드 관리 API 2,594개를 도구 4개와 코드로 검색 · 호출",
  [],
  "github.com/cloudflare/mcp · 벤더 공식(★1.2k)")

P("Code Mode", M,
  flow(n("에이전트", "b"), AR, n("<code>search</code>", "pu", "JS로 API 명세 검색"), AR,
       n("<code>execute</code>", "pu", "JS로 <code>cloudflare.request()</code>"), AR, n("결과만 반환", "pe", "한 번에 약 6,000토큰 상한"))
  + '<div class="row" style="margin-top:30px">'
  + '<div class="stat"><p class="v">약 200만</p><p class="k">토큰(OpenAPI 명세 원문)</p></div>'
  + '<div class="stat"><p class="v">1,170,523</p><p class="k">토큰(전체 도구 스키마)</p></div>'
  + '<div class="stat"><p class="v o">약 3,000</p><p class="k">토큰(Code Mode 도구 4개)</p></div>'
  + "</div>",
  "도구를 모두 펼치지 않고, 명세는 서버에 둔 채 코드로 검색 · 호출.<br>여러 호출건을 묶어 하나의 코드로 작성하고 실행", src="앞의 두 값: cloudflare/mcp README 표. Code Mode 값: 2026-12-15 소스의 도구 4개 정의로 잰 근사", center=True)

# ── 06. 앱 조종 MCP ───────────────────────────────────
M = "앱 조종 MCP"
D("06", M, "Blender", "3D 모델링 앱을 대화형으로 조작",
  [],
  "github.com/ahujasid/mcp-for-blender")

P("Blender 조종", M,
  '<div class="row">'
  + card("코드 실행", text="<code>execute_blender_code</code>로 Blender Python(bpy) 전체 사용", cls="k")
  + card("렌더 확인", text="<code>look</code>으로 렌더 결과를 보고 다시 수정", cls="k")
  + card("에셋 · 3D 생성", text="Poly Haven · Sketchfab 에셋 검색, Meshy · Tripo · Hunyuan3D로 3D 모델 생성", cls="k")
  + "</div>"
  + '<div class="card o"><p class="lab">채팅 안 뷰포트(MCP Apps)</p><p>대화 화면에 3D 뷰포트를 표시하고, 클릭한 객체를 다음 메시지에 첨부. "이거 더 크게" 같은 지시 가능</p></div>',
  "채팅 안에서 3D 장면 제작과 확인. 코드 실행과 렌더 확인을 함께 사용", center=True)

P("Blender MCP 화면", M,
  '<div class="row" style="align-items:center;justify-content:center;gap:60px">'
  + shot("blender-mcp.jpg", 622)
  + '<div class="col" style="flex:0 0 760px;justify-content:center">'
  + card("요청", text="나무 피라미드 만들기(원문 \"create a wooden pyramid\")", cls="k")
  + card("결과", cls="o", items=["Blender에 나무 질감 피라미드 생성", "대화창 옆 패널에 실시간 뷰포트 표시", "뷰포트에서 클릭한 객체를 다음 메시지에 첨부"])
  + "</div></div>",
  "대화창 옆에 Blender 뷰포트를 띄워 결과를 바로 확인하는 화면",
  src="그림: MCP for Blender GitHub README(github.com/ahujasid/mcp-for-blender), Codex 앱 화면")

P("플러그인 + MCP 중계 구조", M,
  flow(n("에이전트", "b"), AR, n("MCP 서버", "pu", "중계"), AR, n("로컬 소켓 9876", "w"), AR,
         n("Blender 안 <code>addon.py</code>", "pe", "bpy 실행"))
  + aside("주의", "Blender 소켓 서버는 인증 없음(README). 같은 PC의 다른 프로그램도 접속 가능", warn=True),
  "앱 안 플러그인이 서버를 열고 MCP는 중계만 담당", center=True)

# ── 07. Skill · MCP 결합 ──────────────────────────────
M = "Skill · MCP 결합"
D("07", M, "n8n-mcp + n8n-skills", "워크플로 자동화 도구 n8n의 노드 지식 MCP와 작성 절차 Skill 결합",
  [],
  "github.com/czlonkowski/n8n-mcp · github.com/czlonkowski/n8n-skills")

P("플러그인 구성", M,
  flow(n("n8n-skills 플러그인", "pu", "Skill 15개"), AR,
       n("n8n-mcp 서버", "pe", "도구 29개"), AR,
       n("n8n 인스턴스", "w", "워크플로 · 실행 기록"))
  + '<div class="row" style="margin-top:30px">'
  + '<div class="card k"><p class="lab">문서 · 검증 도구 7개</p><h3>n8n 연결 없이 사용</h3>'
  + chips(["search_nodes", "get_node", "validate_node", "validate_workflow", "search_templates"], "pu")
  + "</div>"
  + '<div class="card k"><p class="lab">관리 도구 22개</p><h3>n8n API 키 필요</h3>'
  + chips(["n8n_create_workflow", "n8n_update_partial_workflow", "n8n_test_workflow", "n8n_manage_credentials"], "pe")
  + "</div></div>"
  + aside("데이터", "노드 4,104개 · 템플릿 2,352개 DB를 미리 만들어 서버에 포함. 플러그인의 <code>mcp.json</code>은 개발자 호스팅 서버(api.n8n-mcp.com)를 등록하고, 로컬 실행(npx/Docker)도 가능"),
  "Skill은 작성 절차와 규칙, MCP는 노드 지식과 워크플로 조작", src="README · mcp.json · src/mcp/tools*.ts, 2026-12-11 확인. DB 수치 · 위치는 2026-12-15 확인")

P("라우터 Skill과 선택적 hook", M,
  flow(n("워크플로 요청", "w"), AR, n("라우터 Skill", "pu", "<code>using-n8n-mcp-skills</code>"), ARL,
       '<div class="chips" style="flex:0 0 700px">' + "".join(
           f'<span class="chip pu">n8n-{x}</span>' for x in ["workflow-patterns", "node-configuration", "expression-syntax", "code-javascript", "validation-expert", "error-handling"])
       + '<span class="chip">외 8개</span></div>')
  + '<div class="row" style="margin-top:34px">'
  + card("hook(선택)", lab="Claude Code · Codex 플러그인 설치 시에만", text="세션 시작 때 라우터 Skill 주입, MCP 도구 호출 전후에 맞는 Skill 안내(예: <code>n8n_create_workflow</code> 앞 패턴 Skill). 호출 차단 없음")
  + card("규칙", text="활성화 전 검증, 생성 · 수정 뒤 <code>n8n_get_workflow</code>로 연결 재확인, 비밀값은 자격 증명으로만")
  + card("평가", text="Skill별 평가 사례 68개 포함")
  + "</div>",
  "Skill이 MCP 도구의 사용 절차를 안내. hook은 플러그인 설치 시 더해지는 선택 기능", src="README · hooks/hooks.json, 2026-12-15 확인. Claude.ai에 Skill만 올리면 hook 없이 설명 기반으로 동작", center=True)

P("n8n 워크플로 화면", M,
  '<div class="row" style="align-items:center">'
  + shot("n8n.jpg", 600)
  + '<div class="col" style="justify-content:center">'
  + card("메일 답장 초안 워크플로", cls="k",
         items=["Gmail 수신", "발신자 필터", "LLM 답장 초안", "Gmail 초안 저장", "Slack 알림"])
  + card("n8n-mcp의 역할", text="이런 노드 구성을 생성 · 검증 · 수정", cls="o")
  + "</div></div>",
  "노드를 연결해 만드는 n8n 워크플로 편집 화면", src="그림: n8n GitHub README(github.com/n8n-io/n8n)")

# ── 공통 패턴 ─────────────────────────────────────────
M = "공통 패턴"
P("판단 · 실행 · 지식의 위치", M,
  table(["구현 방향", "사례", "판단(글)", "실행(도구)", "지식"], [
      ["01", "LLM Wiki", "init · ingest · query · lint 지시문", "에이전트의 파일 편집", "쌓이는 <code>wiki/</code>"],
      ["02", "Archify", "라우터 SKILL.md", "<code>finalize</code> 검사 단계", "조건부 참고 문서 11개"],
      ["03", "HyperFrames", "영상 문법 Skill", "CLI · 렌더러 · Studio", "사전 정의된 장면 및 효과 에셋"],
      ["04", "Workspace CLI", "생성된 Skill 95개", "<code>gws</code> CLI", "Discovery 문서"],
      ["05", "Cloudflare", "에이전트가 쓰는 코드", "<code>search</code> · <code>execute</code>", "서버에 둔 API 명세"],
      ["06", "Blender", "대화", "MCP + 앱 안 플러그인", "렌더 규칙 · 에셋 검색"],
      ["07", "n8n", "Skill 15개", "n8n-mcp 도구 29개", "노드 · 템플릿 DB"],
  ]),
  "절차와 판단 근거는 문서, 실행은 스크립트와 MCP 도구")

P("규모 대응 방식", M,
  '<div class="row">'
  + card("도구 검색", ["n8n: 노드 4,104개 → <code>search_nodes</code>", "Cloudflare: API 2,594개 → <code>search</code>"], cls="k", lab="도구가 많을 때")
  + card("지식 검색", ["LLM Wiki: 색인 먼저, 커지면 검색 도구", "HyperFrames: 장면 · 효과 에셋을 <code>catalog</code>로 검색", "Blender: 3D 에셋 검색"], cls="k", lab="지식이 클 때")
  + card("조건부 읽기", ["Archify: 참고 문서마다 읽을 조건", "n8n: 라우터 Skill이 작업별 Skill 안내"], cls="k", lab="문서가 길 때")
  + card("자동 생성", ["Workspace CLI: Skill 95개를 매시간 재생성 · PR", "명령도 Discovery로 실행 시점에"], cls="k", lab="자주 바뀔 때")
  + "</div>",
  "도구와 지식이 커질수록 필요한 것만 골라 컨텍스트에 포함", center=True)

P("단계적 확장", M,
  flow(n("Skill 문서화", "pu", "자주 하는 작업"), AR,
       n("스크립트 추가", "pu", "규칙 · 반복 기능"), AR,
       '<div class="col" style="flex:0 0 auto;gap:10px">'
       + n("CLI · API 스크립트로 확장", "pe")
       + '<p class="al" style="font-size:20px;color:#55554F;text-align:center">또는</p>'
       + n("로컬 서버 · MCP 연결", "pe") + "</div>", AR,
       n("외부 MCP 연결", "b")),
  "처음에는 문서로 시작하고, 한계가 생기는 지점에 도구를 추가", center=True)

# ── 제작 사례 ─────────────────────────────────────────
D("+", "제작 사례", "직접 만든 Skill", "엑셀 협업 Skill MoNooNoM 제작과 skill-creator를 통한 평가 · 개선",
  [],
  "github.com/JISUlicious/monoonom · github.com/anthropics/skills")
M = "제작 사례"
P("xlsx와 MoNooNoM", M,
  '<div class="row">'
  + card("xlsx", lab="anthropics/skills · 02 스크립트 탑재", items=["openpyxl로 파일을 직접 수정", "LibreOffice로 수식 재계산(<code>recalc.py</code>)", "결과는 파일로 확인"], cls="k")
  + card("MoNooNoM", lab="발표자 프로젝트 · 03 앱 탑재", items=["로컬 서버(<code>127.0.0.1</code>)로 통합 문서 열기", "사람은 미리보기 화면에서, 에이전트는 <code>xl.py</code>로 같은 문서를 수정", "서로의 변경을 바로 확인"], cls="o")
  + "</div>"
  + aside("평가 결과", "화면 언급이 없는 단순 편집 요청에서 Sonnet · Opus는 xlsx를 선택. 두 Skill이 발동을 두고 경쟁"),
  "같은 엑셀 작업의 두 가지 구현: 파일 직접 수정과 같은 화면에서 함께 편집")

P("MoNooNoM 구성", M,
  '<div class="row" style="align-items:center">'
  + shot("monoonom.jpg", 470)
  + '<style>.tight .card{padding:16px 24px}.tight .card h3{font-size:25px;margin-bottom:4px}.tight .card p{font-size:21px;line-height:1.38}</style>'
  + '<div class="col tight" style="gap:12px">'
  + card("문서", text="<code>SKILL.md</code>: 적은 호출로 끝내는 절차. <code>references/</code>: 명령 · 일괄 편집 형식 · 문제 해결", cls="k")
  + card("에이전트 CLI", text="<code>xl.py</code>: <code>describe</code>로 한 번 보고, <code>apply</code>로 편집을 한 번에 전송", cls="k")
  + card("내장 서버 스크립트", text="<code>scripts/server/</code>: 로컬 서버가 통합 문서를 보유. 사람과 에이전트의 편집을 순서대로 반영해 양쪽 화면에 전달", cls="k")
  + card("OOXML 스크립트", text="<code>xlsx_io.py</code>: openpyxl로 xlsx 읽기 · 쓰기. 원본에 덧씌워 저장해 조건부 서식 · 이미지 · 매크로 유지", cls="k")
  + "</div></div>",
  "Skill 폴더 하나에 웹앱 전체를 포함", src="github.com/JISUlicious/monoonom, .agents/skills/monoonom, 2026-12-08 커밋 기준. 그림: 에이전트가 편집 중인 미리보기 화면")

P("skill-creator 구성", M,
  '<div class="row eq" style="align-items:stretch">'
  + '<style>.eq > .card{flex:1 1 0;min-width:0}</style><div class="card k"><div class="tree">'
  + 'skill-creator/\n  <b>SKILL.md</b>          <i>만들기 · 평가 · 개선 절차</i>\n  agents/           <i>서브에이전트 지시서</i>\n    grader · comparator · analyzer\n  scripts/          <i>평가 · 설명 개선 · 패키징</i>\n    run_eval · run_loop · improve_description\n    aggregate_benchmark · package_skill · …\n  eval-viewer/      <i>결과를 보는 화면</i>\n  references/       <i>평가 파일 형식</i>'
  + "</div></div>"
  + card("주요 기능", items=["인터뷰로 의도를 정리해 <code>SKILL.md</code> 초안 작성",
                          "테스트 질문을 Skill 있음 · 없음으로 동시 실행, 채점 · 벤치마크",
                          "평가 뷰어에서 사람이 결과 검토 · 피드백",
                          "피드백 반영 반복, 두 버전 블라인드 비교",
                          "설명 문구 최적화로 발동 정확도 개선",
                          "<code>.skill</code> 파일로 패키징"], cls="o")
  + "</div>",
  "Skill을 만드는 Skill. 하위 에이전트 지시서, 평가 스크립트, 검토 화면까지 폴더 하나에 포함",
  src="anthropics/skills main, skill-creator 마지막 내용 변경 2026-03-06")

P("평가 루프", M,
  '<p class="al" style="text-align:left;font-size:22px">품질 루프: 결과 개선 여부</p>'
  + flow(n("테스트 질문", "w"), AR, n("Skill 있음 / 없음", "pu", "서브에이전트로 동시 실행"), AR, n("채점", "pu", "grader"), AR,
         n("벤치마크", "w", "통과율 · 시간 · 토큰"), AR, n("사람 피드백", "pe", "평가 뷰어"))
  + '<p class="al" style="text-align:left;font-size:22px;margin-top:14px">발동 루프: 호출 시점의 정확도</p>'
  + flow(n("질문 20개", "w", "써야 할 것 · 헷갈리는 것"), AR, n("질문마다 3회", "pu"), AR, n("학습 60% · 검증 40%", "pu"), AR,
         n("설명 개선 최대 5회", "pu"), AR, n("검증 점수로 선택", "b")),
  "결과 품질과 호출 시점을 따로 측정", center=True)

P("측정 오류", M,
  '<div class="row" style="align-items:stretch">'
  + card("병렬 10개", cls="k", lab="처음", num="6%",
         text="발동 루프가 실행마다 임시 명령 파일을 같은 폴더에 생성. 사본 10개가 동시에 보여, 다른 사본 호출을 미발동으로 집계")
  + '<div class="flow" style="flex:0 0 auto">' + ARL + "</div>"
  + card("실행마다 별도 폴더", cls="o", lab="고친 뒤", num="35 / 36",
         text="학습 질문 12개 모두 통과, 검증 8개 중 7개 통과, 오발동 0. 설명은 수정 불필요")
  + "</div>",
  "평가 도구도 검증 필요. 병렬 실행만으로 결과가 뒤집힘",
  src="MoNooNoM 발동 루프, Sonnet, 2026-12-08, 질문마다 3회. 6%는 처음 실행의 recall")

P("작성 요령", M,
  '<div class="row">'
  + card("설명은 적극적으로", text="Claude는 Skill을 덜 호출하는 경향. 써야 할 상황을 넉넉히 기술", cls="k")
  + card("MUST 대신 이유", text="대문자 명령보다 그래야 하는 이유를 설명", cls="k")
  + card("반복 코드는 번들", text="테스트마다 비슷한 스크립트를 새로 작성하면 그 스크립트를 Skill에 포함", cls="k")
  + card("사용자의 용어로", text="이제 배관공도 터미널을 사용. 용어를 사용자에 맞춤", cls="k")
  + "</div>",
  "skill-creator의 SKILL.md가 권하는 작성법. 셋째 항목이 01에서 02로 넘어가는 지점", center=True)

# ── 맺음 ──────────────────────────────────────────────
M = "맺음"
P("내 업무 Skill 양식", M,
  '<style>#cyc .flow > .n{flex:0 0 auto}#cyc .n p{white-space:nowrap}</style><div id="cyc" style="width:1359px;margin:0 auto">'
  + flow(n("반복되는 에이전트 프롬프트 발생", "w"), AR, n("Skill 작성", "pu"), AR, n("MCP 작성", "lt", "기능이 더 필요하면"), AR, n("평가", "pu"), AR, n("Skill 배포", "b"))
  + '<div style="position:relative;height:96px;margin:0 79px 0 196px;border:3px solid #8A8A84;border-top:none;border-radius:0 0 28px 28px">'
  + '<span style="position:absolute;left:-13px;top:-14px;width:0;height:0;border-left:11px solid transparent;border-right:11px solid transparent;border-bottom:18px solid #8A8A84"></span>'
  + '<p style="position:absolute;left:50%;bottom:-20px;transform:translateX(-50%);background:#EDEDEA;padding:0 18px;font-size:24px;color:#3A3A36">다시 처음으로</p>'
  + "</div></div>",
  "반복되는 프롬프트에서 출발해 Skill 작성 · 평가 · 배포를 반복", center=True)

_no[0] += 1
slides.append(f"""<section id="s{_no[0]:02d}" class="step">
<div class="sh"><h2>AI 에이전트 활용</h2><p class="meta">맺음 · {_no[0]:02d}</p></div>
<div class="bd c">
<p class="big"><em>Skill과 MCP</em>로<br>에이전트의 기능을 확장</p>
<p style="font-size:34px;line-height:1.5;color:#3A3A36;margin-top:24px">지침과 스크립트를 포함하는 Agent Skills, API, CLI, APP과 연결되는 도구 제공은 MCP.</p>
</div>
<div class="nl"></div><p class="cap">질의응답</p>
</section>""")

# ── 부록 ──────────────────────────────────────────────
MA = "부록"
page("a1", "배포 · 이식", f"{MA} · A1",
     table(["사례", "방식"], [
         ["npx skills (Vercel)", "하니스 약 80종 설치기. npm 주 530만"],
         ["Claude Code Marketplace", "저장소를 마켓으로 등록(<code>/plugin marketplace add</code>)하고 plugin 단위로 설치. plugin 하나에 Skill · 명령 · 에이전트 · hook · MCP 설정을 묶음"],
     ]),
     "Skill과 plugin의 배포 · 설치 경로", center=True)

page("a2", "보안 주의", f"{MA} · A2",
     '<div class="row">'
     + card("로컬 서버", ["Blender MCP 소켓: 인증 없음(README)", "HyperFrames Studio: <code>127.0.0.1</code> + Host 허용 목록"], cls="k")
     + card("코드 실행", ["Cloudflare workerd 취약점 5건(Check Point, 2026-08, 고쳐짐)", "앱 조종 MCP는 앱 안에서 임의 코드를 실행"], cls="k")
     + card("Skill의 바깥 연결", ["Archify: 생성마다 업데이트 확인, 업데이트 때 외부 <code>llms.txt</code> 절차를 따름", "모드 변경 요청 시 전역 <code>CLAUDE.md</code>에 직접 기록"], cls="k")
     + card("악의적 지시문", ["외부 명령 실행을 유도하는 악성 지시사항이 포함된 Skill이 ClawHub에 다수 배포됨", "Skill 설치 및 실행 전에 반드시 검증 필요"], cls="o")
     + "</div>",
     "로컬 서버, 코드 실행, 외부 연결, Skill 지시문은 편리한 만큼 보안 노출도 확대",
     src="ClawHub 사례: Koi Security ClawHavoc 조사(2026-02), 2026-12-15 ai-wiki 확인", center=True)

# ── 묶기 ──────────────────────────────────────────────
common = (HERE / "common.css").read_text(encoding="utf-8")
theme = (HERE / "theme.css").read_text(encoding="utf-8")
controls = (HERE / "controls.html").read_text(encoding="utf-8")
html = f"""<!doctype html>
<html lang="ko">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>AI 에이전트 활용</title>
<meta name="claude:search" content="Agent Skills와 MCP 활용 사례를 구현 방향 일곱 가지로 나눠 소개하는 46쪽 발표 슬라이드입니다. 키보드나 버튼으로 넘기고, 목록 · 펜 · 리허설 타이머를 쓸 수 있습니다. 밝은 회색 바탕에 주황 포인트, 알약 모양 노드 도식과 표로 구성된 HTML 덱입니다.">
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
