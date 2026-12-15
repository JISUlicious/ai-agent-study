# n8n-mcp 노드·템플릿 DB는 어느 서버에 있나 (2026-12-15, gh api로 받은 원문 기준)

저장소:
- czlonkowski/n8n-mcp (★23,394, v2.107.0)
- czlonkowski/n8n-skills (★6,800, 플러그인 v1.39.0)

## 결론
덱의 "DB를 서버에 포함"은 맞다. 다만 n8n-skills 플러그인이 자동으로 등록하는 서버는 **로컬 서버가 아니라 개발자가 운영하는 원격 호스팅 서버**(`https://api.n8n-mcp.com/mcp`)다. 플러그인으로 연결하면 DB는 그 호스팅 서버 쪽에 있다. 로컬에 띄우는 방식(npx, Docker)은 사용자가 직접 설정해야 하고, 이때는 패키지나 이미지에 미리 만들어진 DB가 로컬로 들어온다.

## 1. DB는 미리 만들어져 들어 있다
- 저장소에 `data/nodes.db`(SQLite, 약 91MB)가 커밋돼 있다.
- npm 패키지: `package.json`의 `files`에 `data/nodes.db`가 있고, `.npmignore`도 `!data/nodes.db`로 제외 대상에서 뺀다.
- `docs/SELF_HOSTING.md` 58행: "The package includes a pre-built database with all n8n node information."
- Docker 이미지: `Dockerfile` 78–84행이 `COPY data/nodes.db ./data/`로 DB를 넣는다.
  - 같은 DB를 `./.db-seed/nodes.db`에도 한 벌 더 복사한다.
  - 주석에 따르면, 실행용 이미지에는 n8n 패키지가 없어서 DB를 다시 만들 수 없다. 그래서 볼륨이 `/app/data`를 덮으면 entrypoint가 이 seed로 DB를 채운다.
- 실행할 때 DB를 내려받거나 새로 만들지 않는다. DB를 다시 만드는 스크립트(`npm run rebuild`, `db:rebuild`)는 개발용이다(추론: scripts 이름과 Dockerfile 주석으로 판단).

## 2. 실행 방식별 DB 위치
| 방식 | 서버가 도는 곳 | DB 위치 |
|---|---|---|
| npx 로컬 (stdio) | 사용자 PC | npm 패키지 안의 `data/nodes.db` |
| Docker (`ghcr.io/czlonkowski/n8n-mcp`) | 사용자 컨테이너 | 이미지 안의 `/app/data/nodes.db`. 볼륨으로 덮으면 `.db-seed`에서 다시 채움 |
| 호스팅 (dashboard.n8n-mcp.com) | 개발자 서버 | 개발자 서버 (원문: "run by the author of this project", "Always up-to-date") |

## 3. n8n-skills 플러그인 mcp.json은 원격 URL을 등록한다
- `czlonkowski/n8n-skills/mcp.json`: `"type": "streamable-http", "url": "https://api.n8n-mcp.com/mcp"`
- README에 따르면 호스팅 서비스는 무료로 하루 100회 도구 호출이 가능하고, 로그인은 OAuth나 API 키로 한다.
- 로컬 방식은 `.mcp.json.example`에 예시로만 있다: `npx n8n-mcp`, `MCP_MODE=stdio`, `N8N_API_URL`/`N8N_API_KEY`. 이 파일은 자동 등록되지 않는다.

## 4. 수치: 노드 수가 바뀌었다
- 현재 README는 **노드 4,104개**(core 810 + community 3,294, 그중 verified 2,808)와 **템플릿 2,352개**다.
- README는 2026-12-11 19:36 UTC 커밋(`chore: update n8n to 3.5.6 (2.107.0)`, #1276)으로 갱신됐다. 덱의 3,870은 그 직전 버전의 값으로 보인다(추론).
- 템플릿 2,352는 그대로다.

## 확인 못 한 점
- 호스팅 서버가 쓰는 DB가 npm 패키지와 같은 버전인지
- mcp.json이 Claude Code 플러그인 설치 때 실제로 등록되는지. plugin.json과 marketplace.json에는 mcp 항목이 없고, 루트 `mcp.json`의 `$schema`는 agent-plugins.org 형식이다. 어느 클라이언트가 이 파일을 읽는지는 확인하지 않았다.
- npx로 설치했을 때 DB가 놓이는 실제 경로 (npm 캐시 안의 패키지 디렉터리일 것, 추론)
