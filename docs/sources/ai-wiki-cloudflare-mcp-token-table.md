# cloudflare/mcp README: Code Mode 비교 수치는 무엇을 쟀나

근거: 2026-12-15에 gh api로 받은 README 원문(239줄)과 README 커밋 이력.
- 저장소: ★1,267, 설명 "MCP server for the Cloudflare API".
- README 최근 수정: 2026-12-10(TELEMETRY 절 추가), 2026-12-02(명세 출처 변경). 두 커밋 모두 표와 수치는 바꾸지 않았다.

## 1. 표 원문 (README 5–12행, "## Token Comparison")
| Approach | Tools | Token cost | Context used (200K) |
|---|---|---|---|
| Raw OpenAPI spec in prompt | — | ~2,000,000 | 977% |
| Native MCP (full schemas) | 2,594 | 1,170,523 | 585% |
| Native MCP (minimal — required params only) | 2,594 | 244,047 | 122% |
| Code mode | 3 | ~1,100 | 0.5% |

- 열 이름은 "Token cost"와 "Context used (200K)"다. 즉 **그 방식대로 했을 때 모델 컨텍스트에 올라가는 양**을 컨텍스트 창 20만 토큰 대비 비율로 보여 준다.
- 각 행이 센 것(행 이름과 본문으로 판단):
  - "Raw OpenAPI spec in prompt": 명세 원문 전체를 프롬프트에 넣은 경우.
  - "Native MCP": 엔드포인트마다 도구 하나씩 만들었을 때의 **도구 정의(스키마) 합계**. 전체 스키마와 필수 인자만 남긴 스키마 두 가지다.
  - "Code mode": 도구 3개 정의의 합계.
  - 도구 정의 토큰이라는 해석은 (추론). 다만 93행 "leak this entire context to the main agent"와 77행 "~244k tokens vs ~1k tokens"가 이 해석을 뒷받침한다.
- **토크나이저와 측정 방법: 원문에 없음.** README와 수치를 고친 커밋("docs: update README with accurate token counts", 2026-02-20, PR #30) 어디에도 측정 스크립트나 토크나이저 이름이 없다. 그 PR의 본문은 비어 있다.
- 참고: 그 커밋 전 README는 명세를 "2.3 million tokens in JSON format", TypeScript 요약으로 줄여도 "~200k"라고 적었다. 이후 "2 million"과 "~244k"로 바뀌었다.

## 2. 2,594는 엔드포인트인가, operation인가
- 표의 열 이름은 "Tools"다. 엔드포인트마다 도구 하나를 만들기 때문에(72행 "Each API endpoint is registered as its own tool") **도구 수 = 엔드포인트(경로+메서드, 즉 operation) 수**로 읽힌다 (추론).
- README 표기도 섞여 있다.
  - 3행: "2500 endpoints in 1k tokens"
  - 52행: `?codemode=false`로 켜는 forge 도구는 "a tool for each Cloudflare API method ... about 3,000"
- 따라서 2,594는 표를 만들 때의 수치다. 지금 명세에서 메서드별 도구는 약 3,000개다. 덱 표지의 "API 2,594개"는 "API 메서드(엔드포인트) 2,594개, 표 작성 시점 기준"으로 쓰는 편이 정확하다.

## 3. Code Mode 도구 이름과 "3"
- 표의 Code mode 행은 Tools 3이다.
- 그런데 지금 README의 Tools 표(101–106행)에는 **4개**가 있다.
  - `docs`: 개발자 문서 검색
  - `search`: "Write JavaScript to query `spec.paths` and find endpoints"
  - `execute`: "Write JavaScript to call `cloudflare.request()`"
  - `whoami`: 연결된 사용자나 계정 반환
- 커밋 이력을 보면 `docs`는 2026-06-08(#148)에, `whoami`는 2026-10-07(#258)에 추가됐다. 52행에 따르면 `docs`와 `whoami`는 Code Mode를 꺼도 남는다.
- 그래서 "3개"가 search·execute·docs의 합인지, 그보다 앞선 시점의 구성인지는 원문으로 확정할 수 없다. 덱의 "도구 3개(docs 포함)"는 근거가 없다. 지금 README 기준으로는 "Code Mode 도구 search·execute + docs·whoami = 4개"다.
- 약 1,100이 정확히 어느 도구들의 정의를 합친 값인지도 원문에 없다.

## 4. "약 6,000토큰 상한" (README 81행, "### Tool Result Truncation")
- 원문: "In code mode, the server caps each `search` and `execute` result at ~6,000 tokens, to avoid context overload."
- 즉 **search와 execute 호출 한 번의 결과 크기 상한**이다.
- 잘린 결과도 유효한 JSON으로 유지된다. 긴 목록은 앞 항목을 통째로 남기고, 긴 문자열은 자르고, 자른 곳마다 `--- TRUNCATED ---`를 표시한다.
- 결과를 대화 컨텍스트로 읽지 않고 파일이나 파이프로 바로 보낼 때는 `truncate: false`로 결과 전체를 받을 수 있다.
- 커밋 이력: 2026-09-24 #220(전체 결과를 받는 옵션 추가), #222(잘라도 유효한 JSON 유지).

## 5. 지금 README와 덱 비교
| 덱 서술 | 지금 README | 판정 |
|---|---|---|
| 약 200만, OpenAPI 명세 원문 | ~2,000,000, "Raw OpenAPI spec in prompt" | 맞음 |
| 1,170,523, 엔드포인트마다 도구 하나(전체 스키마) | 같음 | 맞음 |
| 244,047, 필수 인자만 | 같음 | 맞음 |
| 약 1,100, Code Mode 도구 3개(docs 포함) | ~1,100, Tools 3 | 수치는 맞음. "docs 포함"은 근거 없고, 지금 도구 표에는 4개 |
| API 2,594개를 도구 3개와 코드로 | 표 2,594. 본문은 "2500 endpoints", forge 도구는 약 3,000 | 표 기준으로는 맞음. 시점 표기 권장 |
| 결과 한 번에 약 6,000토큰 상한 | search와 execute 결과 각각 ~6,000 | 맞음 |
| search는 JS로 명세 검색, execute는 JS로 cloudflare.request() | 같음 | 맞음 |

## 확인 못 한 점
- 토큰을 센 토크나이저와 방법(원문에 없음)
- 표의 "Tools 3"과 "~1,100"이 어느 도구 조합을 기준으로 한 값인지
- 2,594를 센 시점의 명세 버전
