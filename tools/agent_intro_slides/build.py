"""발표 "AI Agent 구성요소와 동작 흐름"(비개발자용) 덱을 한 HTML로 만든다.

    python3 tools/agent_intro_slides/build.py

- 틀 · 조작 코드 · 디자인은 "AI 에이전트 활용" 덱(tools/skill_mcp_slides/)의 common.css, controls.html,
  theme.css를 그대로 읽어 쓴다. 이 덱에만 필요한 부품은 EXTRA_CSS에 둔다.
- 쪽 내용은 docs/agent-components-intro-plan.md의 구성(20쪽)을 따른다.
"""
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
BASE = ROOT / "tools" / "skill_mcp_slides"
OUT = ROOT / "agent-intro-slides.html"

STEPS = ["요청", "맥락 구성", "판단", "실행", "결과 확인"]
slides = []


def page(title, meta, body, cap="", cls="", top=""):
    no = len(slides) + 1
    s = (f'<section id="s{no:02d}" class="step {cls}">\n'
         f'<div class="sh"><h2>{title}</h2><p class="meta">{meta} · {no:02d}</p></div>\n{top}'
         f'<div class="bd">\n{body}\n</div>\n')
    if cap:
        s += f'<div class="nl"></div><p class="cap">{cap}</p>\n'
    slides.append(s + "</section>")


def strip(cur):
    """동작 흐름을 줄인 띠. 지금 단계만 채운다. 가운데 세 단계는 에이전트가 반복하는 구간."""
    p = [f'<span class="st{" on" if s == cur else ""}">{s}</span>' for s in STEPS]
    a = '<i class="sa"></i>'
    return f'<div class="strip">{p[0]}{a}<div class="lp">{p[1]}{a}{p[2]}{a}{p[3]}</div>{a}{p[4]}</div>\n'


def comp(title, step, why, what, how, vis, cap):
    """구성요소 쪽의 공통 틀: 흐름 띠, 카드 세 장, 예시 그림, 하단 문구"""
    def c(lab, items):
        items = [items] if isinstance(items, str) else items
        return f'<div class="tc"><p class="lab">{lab}</p>' + "".join(f"<p>{i}</p>" for i in items) + "</div>"
    ar = '<div class="ar"></div>'
    body = (f'<div class="tri">{c("필요했던 이유", why)}{ar}{c("하는 일", what)}{ar}{c("구현과 사용", how)}</div>'
            f'<div class="exb"><p class="exl">예시</p><div class="exv">{vis}</div></div>')
    page(title, step, body, cap, "cp", strip(step))


def table(head, rows, cls=""):
    h = "".join(f"<th>{c}</th>" for c in head)
    b = "".join("<tr>" + "".join(f"<td>{c}</td>" for c in r) + "</tr>" for r in rows)
    return f'<table class="tbl {cls}"><thead><tr>{h}</tr></thead><tbody>{b}</tbody></table>'


def diagram(detail=None):
    """동작 흐름 그림(1680×660). detail: 단계 이름 → 상자 안에 적을 줄 목록"""
    box = {"요청": (0, 90, 290, 200, "u"), "맥락 구성": (400, 90, 310, 200, "a"), "판단": (870, 90, 310, 200, "a"),
           "실행": (635, 400, 310, 170, "a"), "결과 확인": (1390, 90, 290, 200, "u")}
    nodes = ""
    for k, (x, y, w, h, c) in box.items():
        d = "".join(f"<p>{i}</p>" for i in (detail or {}).get(k, []))
        nodes += f'<div class="fn {c}{"" if d else " solo"}" style="left:{x}px;top:{y}px;width:{w}px;height:{h}px"><h3>{k}</h3>{d}</div>'
    line = lambda d: f'<path d="{d}" marker-end="url(#fa)"/>'
    return ('<div class="fd"><svg width="1680" height="660" viewBox="0 0 1680 660" fill="none" stroke="#1A1A18" stroke-width="2.5" aria-hidden="true">'
            '<defs><marker id="fa" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0L10 5L0 10z" fill="#1A1A18" stroke="none"/></marker></defs>'
            '<rect x="350" y="16" width="880" height="582" rx="36" stroke="#F0591E" stroke-dasharray="9 7"/>'
            + line("M290 190H398") + line("M710 190H868") + line("M1025 290V485H947") + line("M635 485H555V292")
            + line("M1180 190H1388") + line("M1535 290V640H145V292") + "</svg>"
            '<p class="fl lp1" style="left:384px;top:32px"><b>Agent loop</b> 할 일이 끝날 때까지 반복</p>'
            '<p class="fl" style="left:1040px;top:370px">할 일이 남음</p>'
            '<p class="fl" style="left:388px;top:370px;width:152px;text-align:right">결과 추가</p>'
            '<p class="fl" style="left:1246px;top:118px;width:130px;text-align:center">끝났다고<br>판단</p>'
            '<p class="fl bg" style="left:690px;top:624px;width:220px;text-align:center">고칠 점을 다시 요청</p>'
            + nodes + "</div>")


# ── 도입 ──────────────────────────────────────────────
slides.append("""<section id="cover" class="cover">
<p class="kicker">업무에 AI Agent를 쓰는 사람을 위한 안내</p>
<div class="tl">
<div class="bar"></div>
<h1>AI Agent 구성요소와<br>동작 흐름</h1>
<p class="sub">요청 한 건은 어떻게 결과가 될까?</p>
</div>
<p class="by">Jisu Hong · Dec. 2026</p>
</section>""")

page("AI Agent는 무엇이 다를까?", "도입", """<div class="cmp">
<div class="cr"><div class="cn"><h3>채팅</h3><p>답변을 받음</p></div>
<div class="cf"><span class="u">질문</span><i class="sa"></i><span class="a">LLM</span><i class="sa"></i><span class="u">답변</span></div>
<p class="cd">다음에 할 일은 사용자가 정하고 이어서 요청</p></div>
<div class="cr on"><div class="cn"><h3>AI Agent</h3><p>결과물을 받음</p></div>
<div class="cf"><span class="u">요청</span><i class="sa"></i><div class="cl"><span class="a">자료 찾기</span><span class="a">파일 만들기</span><span class="a">점검하기</span></div><i class="sa"></i><span class="u">결과물</span></div>
<p class="cd">필요한 작업을 스스로 정하고 이어서 진행</p></div>
</div>""", "답변을 직접 옮기는 대신, 결과물을 확인하는 방식")

page("요청 한 건", "도입", """<div class="req">
<div class="rq"><p class="lab">요청</p><p class="bub">지난달 고객 문의를 정리해서 보고서로 만들고 팀 공유 폴더에 올려 줘</p>
<p class="nt">설명을 위해 만든 예시</p></div>
<div class="ar lg"></div>
<div class="doc"><p class="dt">11월 고객 문의 보고서</p>
<p class="dh">유형별 건수</p>
<div class="bars"><p>결제</p><i style="width:300px"></i><p>배송</p><i style="width:210px"></i><p>계정</p><i style="width:130px"></i><p>기타</p><i style="width:70px"></i></div>
<p class="dh">개선 제안</p><div class="ln"><i></i><i></i><i style="width:62%"></i></div>
<p class="df">팀 공유 폴더에 저장</p></div>
</div>""", "요청은 한 문장이지만 실제 작업은 여러 단계")

page("동작 흐름", "도입", diagram({
    "요청": ["할 일을 전달"], "맥락 구성": ["필요한 정보를 모음"], "판단": ["다음 할 일을 정함"],
    "실행": ["도구로 작업"], "결과 확인": ["완료 기준과 대조"]}),
    "요청과 결과 확인은 사용자, 그 사이의 반복은 에이전트가 담당", "fp")

page("단계별 구성요소", "도입", diagram({
    "요청": ["요청문", "지시 파일"], "맥락 구성": ["Context window", "메모리", "Agent Skills"], "판단": ["LLM", "Planning"],
    "실행": ["도구와 서비스 연결", "권한과 승인"]}), "", "fp ls")

# ── 1. 요청 ───────────────────────────────────────────
comp("요청문", "요청", "말하지 않은 조건은 에이전트가 추측으로 채움", "목적 · 자료 · 완료 기준을 전달",
     "대화창에 쓰는 문장과 첨부 파일",
     """<div class="ann"><span><b>지난달 고객 문의</b><small>자료</small></span>를 정리해서 <span><b>개선 회의에 쓸 보고서</b><small>목적</small></span>로 만들어 줘. <span><b>유형별 건수와 개선 제안</b><small>완료 기준</small></span>을 넣고 <span><b>팀 공유 폴더</b><small>완료 기준</small></span>에 올려 줘</div>""",
     "이번 일에만 적용되는 조건")

comp("지시 파일", "요청", "같은 규칙을 대화마다 다시 설명", "늘 지킬 규칙을 작업 전에 전달",
     "글로 쓴 문서 하나. 제품에 따라 파일이나 설정 화면에 작성",
     """<div class="note"><p class="nh">우리 팀 업무 규칙</p><ul><li>보고서는 건수를 먼저, 설명은 뒤에</li><li>고객 이름과 연락처는 빼고 작성</li><li>파일 이름은 연월로 시작</li></ul></div>
<div class="ar"></div><div class="res"><p>규칙을 다시 말하지 않아도<br>보고서에 그대로 적용</p></div>""",
     "대화가 바뀌어도 적용되는 규칙")

# ── 2. 맥락 구성 ──────────────────────────────────────
comp("Context window", "맥락 구성", "LLM이 한 번에 읽는 양에 한도가 있고, 많이 넣을수록 필요한 정보를 놓치기 쉬움",
     "이번 판단에 쓸 정보가 모이는 자리", "대화가 길어지면 앞 내용이 빠질 수 있음. 무관한 일은 새 대화로 분리",
     """<div class="cw"><div class="cwb"><span style="flex:12">지시 파일</span><span style="flex:10">메모리</span><span style="flex:13">Skill 본문</span><span style="flex:16">대화 내용</span><span class="hi" style="flex:30">가져온 고객 문의</span><span class="em" style="flex:17">남은 자리</span></div>
<div class="cwl"><i></i><p>한 번에 읽을 수 있는 한도</p><i></i></div></div>""",
     "많이 넣기보다 필요한 정보만")

comp("메모리", "맥락 구성", "대화가 끝나면<br>알게 된 내용이 남지 않음", "다음 대화에서도 쓸 내용을 보관",
     "지원하는 제품에서 켜고 사용.<br>저장과 관리 방법은 제품마다 다름",
     """<div class="mm"><p class="lab">지난 대화</p><p>“문의 유형은 결제 · 배송 · 계정 · 기타로 나눠 줘”</p></div><div class="ar"></div>
<div class="mm k"><p class="lab">메모리</p><p>문의 유형 네 가지</p></div><div class="ar"></div>
<div class="mm"><p class="lab">이번 대화</p><p>말하지 않아도 같은 유형으로 분류</p></div>""",
     "다음 대화로 이어지는 정보")

comp("Agent Skills", "맥락 구성", "업무마다 방법이 다르고,<br>모든 방법을 늘 넣어 두면 맥락이 넘침",
     "평소에는 이름과 설명만 두고, 관련된 작업일 때 본문을 불러옴",
     "지시 · 참고 자료 · 실행 코드를<br>담은 폴더 하나.<br>받아서 추가하거나 직접 작성",
     """<div class="mm k"><p class="lab">늘 읽는 것</p><p>이름: 문의 보고서 작성</p><p>설명: 고객 문의를 보고서로 정리할 때 사용</p></div><div class="ar"></div>
<div class="fol"><p class="lab">관련된 작업일 때 읽는 것</p><p><b>작업 지시</b>분류하고 집계하는 순서</p><p><b>참고 자료</b>표 형식과 목차</p><p><b>실행 코드</b>건수 계산</p></div>""",
     "필요할 때만 불러오는 작업 지시서")

# ── 3. 판단 ───────────────────────────────────────────
comp("LLM", "판단", "모든 경우를 미리 규칙으로 정할 수 없음", "맥락을 읽고 답변이나 다음 할 일을 정함",
     "제품에서 모델을 선택.<br>틀린 내용도 그럴듯하게 쓰고,<br>요청이 같아도 결과가 다를 수 있음",
     """<div class="mm"><p class="lab">모인 맥락</p><p>요청, 팀 규칙, 문의 유형</p></div><div class="ar"></div><div class="llm">LLM</div><div class="ar"></div>
<div class="two"><p><b>할 일이 남음</b>“문의 목록을 가져오자”</p><p><b>끝났다고 판단</b>“보고서를 저장했습니다”</p></div>""",
     "다음 할 일을 정하는 모델")

comp("Planning", "판단", "단계가 많으면<br>요구한 것을 빠뜨리기 쉬움", "할 일을 나누고 진행하면서 갱신",
     "“계획만 먼저 보여 줘”라고 요청.<br>계획 승인 기능이 있는 제품도 있음",
     """<div class="pl"><p class="d"><i>✓</i>문의 수집</p><p class="d"><i>✓</i>유형 분류</p><p class="n0"><i></i>건수 집계<small>진행 중</small></p><p><i></i>보고서 작성</p><p><i></i>폴더에 저장</p></div>""",
     "실행 전에 맞춰 보는 작업 순서")

# ── 4. 실행 ───────────────────────────────────────────
comp("도구와 서비스 연결", "실행", "LLM은 글만 만들 뿐,<br>파일을 열거나 회사 자료를 볼 수 없음",
     ["Tool: 검색 · 계산 · 파일 작업", "MCP: 외부 서비스에 연결하는 표준"], "제품 설정에서 필요한 서비스만 연결하고 계정 접근을 허용",
     """<div class="llm">에이전트</div><div class="ar"></div><div class="tl2"><div><b>Tool</b><span>건수 계산</span><span>보고서 파일 작성</span></div>
<div><b>MCP</b><span class="k">문의 관리 시스템</span><span class="k">팀 공유 폴더</span></div></div>""",
     "판단을 실제 작업으로 옮기는 수단")

comp("권한과 승인", "실행", "잘못된 판단이 발송 · 삭제로 이어짐", "동작마다 허용 · 확인 · 금지를 구분",
     "승인 창에서 대상과 내용을 보고 결정.<br>묻지 않는 설정이 있는지도 확인",
     """<div class="pm"><p><b>허용</b>문의 조회, 건수 계산</p><p class="q0"><b>확인</b>공유 폴더에 저장</p><p><b>금지</b>문의 삭제</p></div><div class="ar"></div>
<div class="dlg"><p>팀 공유 폴더에 저장할까요?</p><p class="f">2026-11 고객 문의 보고서</p><div><span class="y">허용</span><span>거부</span></div></div>""",
     "중요한 동작 앞에 두는 확인 단계")

# ── 5. 결과 확인 ──────────────────────────────────────
comp("결과 확인", "결과 확인", "일이 남았는데 끝났다고 보고하거나, 업무 사정을 모르고 작성",
     "완료 기준과 결과를 대조하고 고칠 점을 다시 요청", "에이전트의 요약 대신<br>원본 파일 · 숫자 · 출처를 확인",
     """<div class="ck"><p><b>유형별 건수</b>유형별 건수의 합과 전체 건수를 대조</p><p><b>개선 제안</b>근거가 된 원본 문의를 확인</p><p><b>공유 폴더 저장</b>폴더에서 파일을 직접 열어 봄</p></div>""",
     "완료 여부의 최종 판단은 사용자")

# ── 마무리 ────────────────────────────────────────────
def col(k, cls, txt, items):
    return (f'<div class="tcx {cls}"><h3>{k}</h3><p>{txt}</p><div>' + "".join(f"<span>{i}</span>" for i in items) + "</div></div>")


page("요청 한 건 다시 보기", "마무리", '<div class="again">' + "".join([
    col("요청", "u", "지난달 문의를 보고서로 정리해 달라고 요청", ["요청문", "지시 파일"]),
    col("맥락 구성", "a", "팀 규칙, 문의 유형, 보고서 작성법을 모음", ["Context window", "메모리", "Agent Skills"]),
    col("판단", "a", "수집, 분류, 집계, 작성, 저장 순서로 계획", ["LLM", "Planning"]),
    col("실행", "a", "문의를 가져와<br>건수를 집계하고,<br>승인을 받아 저장", ["도구와 서비스 연결", "권한과 승인"]),
    col("결과 확인", "u", "건수를 대조하고 제안의 근거를 확인", ["결과 확인"])])
    + '<div class="lb"><span>계획한 일이 끝날 때까지 반복</span></div></div>')

page("상황별 구성요소 선택", "마무리", table(["겪는 상황", "살펴볼 구성요소", "단계"], [
    ["같은 설명을 매번 다시 함", "지시 파일, 메모리", "요청, 맥락 구성"],
    ["늘 같은 형식의 결과물이 필요함", "Agent Skills", "맥락 구성"],
    ["긴 작업에서 앞 내용을 놓침", "Context window", "맥락 구성"],
    ["엉뚱한 방향으로 작업을 시작함", "요청문, Planning", "요청, 판단"],
    ["회사 자료를 보지 못함", "도구와 서비스 연결", "실행"],
    ["멋대로 보내거나 지울까 걱정됨", "권한과 승인", "실행"],
    ["끝났다는데 빠진 것이 있음", "요청문의 완료 기준, 결과 확인", "요청, 결과 확인"]], "sit"))

page("정리", "마무리", diagram({
    "요청": ["목적과 완료 기준을", "분명하게 전달"], "맥락 구성": ["필요한 정보만 모으고", "무관한 일은 분리"],
    "판단": ["틀릴 수 있으므로", "계획을 먼저 확인"], "실행": ["서비스는 필요한 것만 연결", "중요한 동작은 승인"],
    "결과 확인": ["요약 대신", "원본으로 확인"]}), "맡기기 전에 기준을 정하고, 끝난 뒤에 기준으로 확인", "fp sm")

# ── 더 알아보기(배포용) ───────────────────────────────
def more(name, vis, does, looks, ref):
    return (f'<div class="mr"><h3>{name}</h3><div class="mv">{vis}</div><p class="lab">하는 일</p><p>{does}</p>'
            f'<p class="lab">사용자에게 보이는 모습</p><p>{looks}</p><p class="ref">{ref}</p></div>')


page("더 알아보기: 긴 작업", "더 알아보기", '<div class="mrs">'
     + more("Sub-agent", '<span class="a">에이전트</span><i class="sa"></i><div class="cl"><span>결제 문의 분류</span><span>배송 문의 분류</span></div><i class="sa"></i><span>요약만 전달</span>',
            "별도의 맥락에서 일부를 맡고 요약만 돌려줌", "큰 작업이 여러 개로 나뉘어 진행됨", "08 Context window와 이어지는 내용")
     + more("Compaction", '<div class="cl"><span>지난 대화</span><span>지난 작업 기록</span></div><i class="sa"></i><span class="a">요약</span><i class="sa"></i><span>이어서 진행</span>',
            "지난 기록을 요약으로 바꾸고 이어서 진행", "긴 대화에서 앞의 세부 내용이 빠질 수 있음", "08 Context window와 이어지는 내용") + "</div>")

page("더 알아보기: 안전과 검증", "더 알아보기", '<div class="mrs">'
     + more("Sandbox", '<span class="a">에이전트</span><div class="cl"><div><i class="sa"></i><span>정해진 폴더</span></div><div><i class="sx">✕</i><span class="em">그 밖의 파일</span></div></div>',
            "정해진 폴더와 네트워크 안에서만 실행", "범위 밖의 파일이나 사이트에 접근하지 못함", "14 권한과 승인과 이어지는 내용")
     + more("Hook", '<span>저장 직전</span><i class="sa"></i><span class="a">검사 코드</span>',
            "정해진 시점마다 등록된 코드를 자동 실행", "저장 직전 검사에 걸려 작업이 멈춤", "07 지시 파일과 이어지는 내용")
     + more("완료 검증", '<span>완료 보고</span><i class="sa"></i><span class="a">기준 달성 판정</span>',
            "판정 모델이나 코드가 완료 기준 달성을 판정", "지원하는 제품에서는 기준에 못 미치면 작업을 이어 감", "15 결과 확인과 이어지는 내용") + "</div>",
     "주로 개발자용 제품에서 직접 설정하는 기능")

EXTRA_CSS = (HERE / "extra.css").read_text(encoding="utf-8")
common = (BASE / "common.css").read_text(encoding="utf-8")
theme = (BASE / "theme.css").read_text(encoding="utf-8")
controls = (BASE / "controls.html").read_text(encoding="utf-8")
# 리허설 시간: 발표 45분 안팎을 표지 뒤 본문 17쪽으로 나눔
assert "const RH_SEC = 60" in controls
controls = controls.replace("const RH_SEC = 60", "const RH_SEC = 160")
html = f"""<!doctype html>
<html lang="ko">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>AI Agent 구성요소와 동작 흐름</title>
<meta name="claude:search" content="업무에 AI Agent를 쓰는 비개발자를 위한 20쪽 발표 슬라이드입니다. 요청 한 건이 결과가 되는 흐름을 따라 구성요소 10개를 소개합니다. 키보드나 버튼으로 넘기고, 목록 · 펜 · 리허설 타이머를 쓸 수 있습니다.">
<meta name="claude:viewport-fit-sides" content="cover">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Space+Grotesk:wght@400..700&family=Noto+Sans+KR:wght@400;500;700&display=swap" rel="stylesheet">
{common}
{theme}
<style>
{EXTRA_CSS}</style>
</head>
<body>
<div id="stage">
{chr(10).join(slides)}
</div>
{controls}
</body>
</html>
"""
html = html.replace(" · ", "\u00a0· ")  # 가운뎃점이 줄 맨 앞에 오지 않게
OUT.write_text(html, encoding="utf-8")
print(f"{OUT.name}: {len(slides)}쪽")
