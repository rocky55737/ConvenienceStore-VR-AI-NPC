# 과제3 — 편의점 손님 MetaHuman Convai NPC (UE 5.8 VR)

마감 **2026-12-17**. 대화는 한국어로 한다.

## `resume` 라고만 하면
1. `Docs/RESUME.md` → `Docs/Guide.md` → `Docs/Assignment3_Handoff.md` 순서로 읽는다.
2. Unreal MCP(`unreal` 서버, http://127.0.0.1:8000/mcp) 연결을 확인한다. 안 되면 아래 "MCP" 절차대로 고친다.
3. `git status`로 남은 변경을 확인하고, RESUME의 "다음 할 일" 첫 항목부터 이어서 한다. 따로 묻지 않는다.

## 매 작업마다 반드시 (실시간 갱신)
- 단계 하나를 끝낼 때마다 바로:
  - `Docs/Guide.md` — 사람이 **똑같이 손으로 재현**할 수 있게 메뉴 경로·클릭·입력값·체크박스까지 적는다. MCP로 한 작업도 "에디터에서 손으로 하면" 방법으로 적는다.
  - `Docs/RESUME.md` — 현재 상태, 다음 할 일, 막힌 것.
  - `Docs/DevLog.md` — 날짜·한 일·문제와 해결 한 줄씩.
- 의미 있는 단위마다 커밋 후 `git push` (저장소는 private, LFS 사용). 에셋 저장(Ctrl+S)은 사용자에게 요청하거나 MCP로 저장한 뒤 커밋한다.

## 지킬 것 (Handoff 0장)
- 과제 공지 슬라이드 절차·노드·체크값을 그대로 따른다. 다른 방식(Behavior Tree 등)으로 바꾸지 않는다.
- MetaHuman 자세는 MCP 뷰포트 캡처로 판단하지 않는다 → 사용자 스크린샷으로 확인.
- 한 번에 하나만 바꾸고 확인한다.
- 맵·소품은 직접 만들지 않고 에셋(Vuena Store Kit)을 쓴다.

## MCP
- 엔진 내장 플러그인 `ModelContextProtocol`(Unreal MCP) + `AllToolsets`가 `.uproject`에서 켜져 있고, `Config/DefaultEditorPerProjectUserSettings.ini`의 `bAutoStartServer=True`로 에디터가 뜨면 서버가 자동 시작된다.
- Claude Code는 `.mcp.json`의 `unreal` 서버에 자동 연결(`.claude/settings.json`의 `enableAllProjectMcpServers`).
- 연결 실패 시: 에디터가 켜져 있는지 → 출력 로그에서 `LogModelContextProtocol` 확인 → 포트 8000 충돌이면 ini와 `.mcp.json` 포트를 같이 바꾼다 → `/mcp`에서 재연결.
- MCP로 안 되는 것(Handoff 4장): 레벨 인스턴스 컴포넌트 값(챗봇 Objects), 스켈레톤 리타기팅 옵션 → 사용자가 직접.

## 비밀값
- **API 키는 저장소에 절대 올리지 않는다** (사용자 지시 2026-12-14).
- Convai 플러그인은 키를 `Config/DefaultEngine.ini`(`[/Script/Convai.ConvaiSettings]` `API_Key=`, `AuthToken=`)에 쓴다 → `.gitattributes`의 `filter=stripsecrets`가 커밋할 때 값만 지운다(작업 파일엔 남음). 새 PC에서 clone하면 `git config filter.stripsecrets.clean "sed -E 's/^(API_Key|AuthToken)=.*/\1=/'"` 와 `git config filter.stripsecrets.smudge cat` 을 먼저 실행(Guide 14-5).
- `.gitignore`에 `*key*` (이름에 key가 든 파일은 안 올림).
- ElevenLabs 키 등 채팅에 받은 키는 문서·메모리·커밋 어디에도 적지 않는다.
