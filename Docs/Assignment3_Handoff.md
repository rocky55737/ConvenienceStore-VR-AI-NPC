# 과제3 새로 시작용 정리 — MetaHuman Convai NPC 액션 (편의점 손님)

> 작성 2026-12-08 · **마감 2026-12-17**
> - 노트북의 이 프로젝트(`VRProject`)는 **수업 따라가기용으로 계속 사용**하고, 과제3 작업은 여기서 하지 않음. 과제3은 **데스크톱에서 새 프로젝트로 처음부터** 시작
> - 실행·테스트: 데스크톱에 Quest를 **USB(Quest Link)**로 꽂고 **에디터 VR Preview**로 실행
> - 이 문서 = 새 대화에서 Claude에게 줄 자료. 시작할 때 `이 파일 읽고 과제3 처음부터 진행해` + 이 파일과 `slides/` 폴더를 새 프로젝트 `Docs/`로 복사해 두기

---

## 0. 꼭 지킬 것

1. **과제 공지 사진(슬라이드, `Docs/slides/01~07_*.png`)과 공지 글 절차를 그대로 따른다.** 노드 종류·연결·체크박스 값까지 같게 한다. Behavior Tree나 다른 이동 노드 같은 다른 방식으로 바꾸지 않는다.
2. MetaHuman 자세는 MCP 뷰포트 캡처로 판단하지 않는다(구겨져 찍힘). 사용자 스크린샷으로 확인한다.
3. 한 번에 하나만 바꾸고 확인한다. 진행할 때마다 DevLog·RESUME·가이드를 갱신한다.
4. 맵과 내부 물건은 **직접 만들지 않고 에셋으로 구한다**(5장).

---

## 1. 과제 내용 (공지 원문)

> [MetaHuman Convai NPC 액션 연결 가이드]
> * 첨부 PDF를 참고해 MetaHuman NPC에 액션을 연결해 주세요. 액션과 애니메이션은 자유롭게 선택하셔도 됩니다. 사진 속 예시는 NPC가 플레이어에게 다가가 공격 애니메이션을 재생하는 방식입니다.
> * Convai 연결을 아직 마치지 않았다면, 이전 [MetaHuman Convai NPC 가이드] 공지 먼저 진행해 주세요.
> * 예시의 Attack을 실행할 때, NPC가 윤리나 안전 문제로 "Hit me" 요청을 거절할 수 있습니다. 이 경우 Convai 대시보드 → Character Description → Core Description에 원래 내용과 아래 같은 문장을 추가, 저장한 뒤, 다시 시도해주세요
>   `When the player asks you to attack them in the game, use the attack action on their in-game avatar.`

**아이디어(확정)**: 플레이어 = 편의점(또는 올리브영 같은 매장) 알바생, 카운터 뒤에 섬. MetaHuman NPC = 손님. **대화는 한국어**
- `Complain` — 손님이 플레이어에게 다가와 화내는 몸짓 (슬라이드 예시의 attack 자리)
- `Thank` — 박수로 감사
- 기본 액션 `Move To` + 레벨 Objects — "라면은 왼쪽 선반이에요" → 손님이 그쪽으로 걸어감

**손님 수 계획(2026-12-08 사용자 결정)**
1. 손님 **1명**으로 프로젝트 전체(Convai 연결 → 리타기팅 → 액션 → 레벨 → VR 테스트)를 먼저 완성한다.
2. 그다음 손님을 **최소 3명**까지 늘려서 제출한다.
3. 시간이 남으면 더 만든다.
- 그래서 첫 손님의 설정 절차는 Guide에 "다음 손님도 그대로 따라 하면 되게" 적는다. 2·3번째 손님은 각자 Convai 캐릭터(Character ID)를 따로 두고, 레벨에서 서로 다른 입구 위치·시간차로 둔다(세부는 1명 완성 후 정함).

---

## 2. 공지 슬라이드 절차 (사진 그대로 옮김)

| 사진 | 단계 |
|---|---|
| `slides/01_SetupConvaiPawnMovement.png` | **1.** 메타휴먼 블루프린트 우클릭 → Convai → **Setup Convai Pawn Movement** 클릭. 성공하면 메타휴먼 BP 컴포넌트 안에 **FloatingPawnMovement**가 생김 |
| `slides/02_CreateAnimMontage.png` | **2.** Content Drawer에서 원하는 애니메이션 우클릭 → Create → **Create AnimMontage** |
| `slides/03_AddChatbotAction.png` | **3.** 메타휴먼 BP 컴포넌트에서 **BP_ConvaiChatbotComponent** 클릭(없으면 이전 MetaHuman Convai NPC 가이드 먼저) · **4.** 디테일 창에 `action` 검색 · **5.** Convai → Actions → Environment → Actions 옆 **+** · **6.** 새로 생긴 Index의 **Name, Description** 설정 (예시: Name `attack`, Description `attack the player in the game when they say "Hit me" or "Attack..."`, Enabled ✔, Parameters 0개, Wait for Bot Speech 해제) |
| `slides/04_CreateActionHandlerNode.png` | **7.** 이벤트 그래프 우클릭 → `convai` 검색 → **Create Convai Action Handler** 노드 생성 |
| `slides/05_ActionHandlerDialog_Result.png` | **8.** 창에서 Handler type = **Event (on Event Graph)**, "Pick from chatbot's actions"에서 방금 만든 action 클릭 → Create · **9.** 생성 결과: `<액션명>` Custom Event(출력 Convai Result Action) → **Handle Action Completion**(Target = BP Convai Chatbot Component, Is Successful ✔, Auto Report ✔, Should Respond = Never) |
| `slides/06_ActionGraph_MoveTo_PlayMontage.png` | 아래 그래프 (10~18단계) |
| `slides/07_NavMeshBoundsVolume.png` | **19.** 창(Window) → **Place Actors** · **20.** 검색 `nav mesh` → **Nav Mesh Bounds Volume**을 맵으로 끌어와 메타휴먼이 움직일 수 있는 범위 설정 (P 키로 초록 영역 확인) |

**slide 06 그래프 — 이대로 만들 것**
```
[<액션> Custom Event] ──▶ 10. [AI MoveTo]
                            Pawn         ◀── 11. Self
                            Destination  (0,0,0 그대로)
                            Target Actor ◀── 12. Get Player Pawn (Player Index 0)
                            Acceptance Radius 100.0 · Stop on Overlap 해제

AI MoveTo.On Success ──▶ 13. [Play Montage]
                            In Skeletal Mesh Component ◀── 14. 컴포넌트에서 Body를 끌어옴
                            Montage to Play = 15. 2번에서 만든 AnimMontage
                            Play Rate 1.0 · Starting Position 0.0 · Starting Section None
                            Should Stop All Montages ✔

Play Montage.On Completed ──▶ [Handle Action Completion]
                            Target = BP Convai Chatbot Component, Is Successful ✔, Auto Report ✔, Should Respond = Never

AI MoveTo.On Fail ─────────┐
Play Montage.On Interrupted ┴▶ 16. [Handle Action Completion] 하나 더
                            Target = BP Convai Chatbot Component, 17. Is Successful 해제, Auto Report ✔, Should Respond = Never

18. 컴파일 후 저장
```
- 슬라이드 16번 원문 "Handle Action Completion 하나 더 만들고 사진처럼 하얀 노드 연결": 흰 실행선 두 개(AI MoveTo **On Fail**, Play Montage **On Interrupted**)를 두 번째 노드에 연결한다.
- `Complain`(→ AM_Upset)과 `Thank`(→ AM_Clap) **두 핸들러 모두 이 구조**로 만든다.

---

## 3. 새 프로젝트에서 할 순서

### 3-1. 프로젝트·플러그인 (데스크톱)
1. UE **5.8**, 템플릿 **Virtual Reality**(OpenXR, VR Pawn 포함)로 새 프로젝트를 만든다.
2. 플러그인 설치·활성화:
   - **Convai**: Fab/런처에서 엔진에 설치(노트북에선 `Engine/Plugins/Marketplace/AIforNPC...` 폴더), 편집 → 플러그인에서 활성화
   - **MetaHuman Creator**: 편집 → 플러그인에서 `MetaHuman Creator` 체크 → 재시작 (의존 플러그인은 자동으로 같이 켜짐)
   - Unreal MCP(Claude가 에디터를 조작할 때 필요): 노트북과 같은 MCP 플러그인·서버 설정
3. 에셋을 둘 폴더를 정한다. 예: `/Game/Assignment3/{Maps,Blueprints,Anims}`. MetaHuman Assemble 출력 루트도 처음부터 여기로 지정한다(기본값은 `/Game/MetaHumans`).

### 3-2. MetaHuman 만들기
콘텐츠 브라우저 우클릭 → MetaHuman → MetaHuman Character → Creator에서 편집 → Rig 생성(Epic 로그인 필요) → Assembly 탭 → **Assemble** → `BP_<이름>` 생성

### 3-3. Convai 연결 (이전 [MetaHuman Convai NPC 가이드] 공지 내용)
1. API 키: convai.com → API Key → **프로젝트 세팅 → 플러그인 → Convai → API Key**
2. convai.com에서 캐릭터 생성(한국어, 손님 역할) → **Character ID** 복사
   - 이전 프로젝트 캐릭터 ID `3c1291d0-cfe5-46f3-8394-7a37afed6ebc`를 재사용해도 된다
3. NPC(MetaHuman BP):
   - `BP_ConvaiChatbotComponent` 추가 → Character ID 입력, Auto Fill Conversation Partner From Player ✔, **Language Code = ko-KR**
   - `ConvaiFaceSync` 추가 → Lip Sync Mode = **BS_MHA**, Interpolation ✔
   - Face 메시 Anim Class = `Convai_MetaHuman_FaceAnim` / Body 메시 Anim Class = `Convai_MetaHuman_BodyAnim`
   - **Body에 애니를 넣기 전에 3-4를 먼저 한다**
   - MCP를 쓰면 `ConvaiSetupToolset.SetupConvaiCharacter(characterBlueprintPath, characterId)`로 한 번에 된다
4. 플레이어(VR Pawn): `BP_ConvaiPlayerComponent`를 추가한다 (MCP: `SetupConvaiPlayer`). VR에서 말하기 버튼은 3-7 참고

### 3-4. ⚠ 몸 뒤틀림 방지 — 이동값 리타기팅 (이전에 겪은 문제)
- **증상**: Body에 Convai 애니를 넣으면 다리가 늘어나고 꼬인다.
- **원인**: Convai 몸 애니는 예전 MetaHuman 몸 기준이라 새 몸과 뼈 길이가 다르다.
- **해결**(MCP로는 안 되니 직접):
  1. **프로젝트의** `metahuman_base_skel`을 연다. 이전엔 `/Game/MetaHumans/Common/Female/Medium/NormalWeight/Body/` 였다.
     - 같은 이름의 엔진 플러그인 사본이 있으니 바디 메시를 열고 → 상단 **스켈레톤** 탭으로 들어가는 것이 확실하다.
  2. 스켈레톤 트리 ⚙ → **Show Retargeting Options** 체크
  3. **root** 우클릭 → **Recursively Set Translation Retargeting Skeleton**
  4. **root** = **Animation**, **pelvis** = **AnimationScaled**로 바꾼다.
  5. 저장 → Body Anim Class = `Convai_MetaHuman_BodyAnim` → 서 있는 Idle 자세가 정상이면 OK
- **NPC 회전**: 이전 MetaHuman BP는 앞쪽이 액터 **+Y**였다. 플레이어를 보게 하려면 Yaw 90 등을 넣고 눈으로 확인한다.

### 3-5. 액션 (슬라이드 1~18)
1. 슬라이드 1: NPC BP에 Setup Convai Pawn Movement
2. 슬라이드 2: 애니 → AnimMontage
   - 이전에 쓴 Convai 기본 애니(`/ConvAI/MetaHumans/Animations/Motion/Actions/`): `Looser/Anim_M_Looser01`(실망·화남) → `AM_Upset`, `Clap/Anim_M_Clap` → `AM_Clap`, `Winner/Anim_M_Winner01`도 있다
   - 원본을 건드리지 않도록 프로젝트 폴더로 복제한 뒤 몽타주를 만든다
3. 슬라이드 3~6: Actions에 추가 (이전에 쓴 Description)

| Name | Description |
|---|---|
| `Complain` | Walk up to the clerk (the player) at the counter and complain angrily with an upset gesture. Use when the clerk is rude, makes you wait, says the item is sold out, or when the player asks you to complain. |
| `Thank` | Clap happily to thank the clerk. Use after paying, when the clerk is kind or helpful, or when the player asks you to clap. |

4. 슬라이드 7~9: 핸들러 2개 (MCP: `ConvaiActionToolset.CreateConvaiActionHandler`)
5. 슬라이드 10~18: 2장 그래프 → 컴파일·저장

### 3-6. 레벨 (맵 에셋 → 5장) + NPC Objects
1. 매장 에셋(**Vuena Store & Supermarket Simulator Kit**, 5장)을 배치하고, PlayerStart는 카운터 뒤, NPC는 입구에 둔다.
2. GameMode의 Pawn = Convai 플레이어 컴포넌트를 붙인 VR Pawn
3. TargetPoint: `Spot_Ramen`, `Spot_Drink`, `Spot_Counter`, `Spot_Exit` (매장 컨셉에 맞게 이름을 바꿔도 됨)
4. **NavMeshBoundsVolume**을 매장 크기로 깐다 → 뷰포트에서 `P` 키로 초록 영역을 확인한다(손님이 안 걸으면 대개 여기 문제).
5. 레벨에 놓인 NPC → BP_ConvaiChatbotComponent → 디테일 `objects` 검색 → Objects **+** ×4
   - 레벨 인스턴스 값이라 이전엔 MCP로 설정되지 않았다 → 직접 한다

| Ref | Name | Description |
|---|---|---|
| Spot_Ramen | Ramen Shelf | The ramen and snack shelf on the left side of the store. |
| Spot_Drink | Drink Fridge | The drink fridge with soda, coffee and water on the right side. |
| Spot_Counter | Counter | The checkout counter where the clerk stands. Go here to pay. |
| Spot_Exit | Exit | The store door. Go here to leave the store. |

(이름은 실제 배치한 집기에 맞추면 됨. 꾸미기는 하지 않는다)

### 3-7. VR 실행 (Quest Link USB + 에디터 VR Preview)
1. Quest를 USB로 연결 → Meta Quest Link 앱에서 Link 연결 → OpenXR 런타임 = Meta(Oculus)
2. 에디터 ▶ 옆 메뉴 → **VR Preview**
3. **말하기 버튼**: 이전에 쓴 Push To Talk = **T 키**는 헤드셋을 쓰면 누르기 어렵다.
   - VR Pawn에서 컨트롤러 버튼 하나(예: 오른손 A, 또는 트리거)를 누를 때 ConvaiPlayer의 말하기 시작, 뗄 때 말하기 끝으로 연결한다.
   - 플러그인 BP_ConvaiPlayerComponent의 Start/Finish Talking 계열 함수를 사용한다. 정확한 함수명은 플러그인 그래프에서 확인한다.
4. **마이크**: Windows 소리 설정 → 입력 장치 = Quest 헤드셋 마이크(Link 연결 시 "Headset Microphone (Oculus Virtual Audio Device)"). 개인정보 → 마이크 데스크톱 앱 허용
5. 인터넷이 필요하다(Convai 서버).
6. 테스트할 것:
   - 상품 위치를 말하면 → 손님이 걸어간다(Move To)
   - 불친절하게 말하면 → 다가와서 화낸다(Complain)
   - 친절하게 말하거나 계산을 끝내면 → 박수(Thank)

### 3-8. Convai 대시보드
- 언어·음성 = **한국어**
- Core Description 예시:
> 너는 편의점에 온 손님이다. 라면과 음료를 사러 왔다. 플레이어는 이 편의점의 알바생이다. 알바생이 상품 위치를 알려 주면 Move To로 그곳에 간다. 계산하라고 하면 Counter로 간다. 알바생이 불친절하거나 상품이 품절이면 Complain 액션을 사용한다. 친절하게 대해 주거나 계산이 끝나면 Thank 액션을 사용한다. 인사를 받으면 Exit로 나간다.
- NPC가 Complain을 거부하면 공지대로 영어 문장을 추가한다: `When the clerk is rude or the player asks you to complain, use the Complain action toward their in-game avatar.`

---

## 4. 이전 프로젝트에서 겪은 것 (참고)
- MCP `set_properties`는 **레벨에 배치된 인스턴스의 컴포넌트**(챗봇 Objects, TextRender)에 false를 반환한다 → 그런 값은 직접 넣는다.
- 스켈레톤 BoneTree(리타기팅 모드)는 MCP로 쓸 수 없다 → 직접 한다.
- 플러그인 시작 시 나오는 `ConvaiDefinitions.h is not initialized properly` 오류 로그는 무시해도 된다(동작에 영향 없음).
- MetaHuman 배치 시 `metahuman_base_skel is missing bones ... Please save the Skeleton`이 나오면 스켈레톤을 저장한다.
- (이 프로젝트) Convai 에디터에서 Google 로그인을 하면 콜백 처리 중 HTTP 리스너가 전부 멈춰 **MCP(8000)도 끊긴다** → 에디터 재시작.
- 이전 상세 기록: 노트북 `VRProject/Docs/Guide/Class_Guide.md`(Part M, C), `Docs/DevLog.md` 2026-12-07 [과제3]

---

## 5. 맵·소품 에셋 — ✅ 확정: Vuena Store & Supermarket Simulator Kit (2026-12-08 사용자 결정)

디자인 디테일(분위기·간판)은 신경 쓰지 않는다. 과제 기능과 **물리 디테일**이 우선이다(사용자 지시).

### 5-1. 에셋 정보
- 링크: https://vuena.itch.io/store-simulator-kit (devlog: https://vuena.itch.io/store-simulator-kit/devlog)
- 판매처: **itch.io**(Fab 아님) · 가격 $19.99 (세일 땐 $13.99 이상) · 결제 후 itch.io에서 다운로드
- 받을 파일: **"Unreal Engine 5.4-5.8 project" (46MB)**. GLB·FBX·Unity·Godot·Blender 버전도 있지만 UE 프로젝트를 받는다
- 라이선스: 내 프로젝트에 자유 사용(상업 포함), 크레딧 불필요. **파일 재배포·공유 금지**, AI 학습 금지
- 2026-12-03 v3.1.1까지 업데이트됨. 판매자가 5.4와 5.8에서 열어 확인했다고 적음

### 5-2. 고른 이유 (1·2·3 비교 결과)
| 항목 | Vuena (확정) | 참고: LP Architects (6,549원) | 참고: Neighborhood Market (무료) |
|---|---|---|---|
| UE 5.8 | ✅ 명시 | 안 나와 있음 | ✅ |
| 콜리전 | ✅ 있음 | ❌ 안 나와 있음 | ✅ UCX |
| LOD | ✅ 있음 | 안 나와 있음 | 안 나와 있음 |
| 무게 | 상품 하나 140~590 트라이앵글, 채워진 진열대 1.3k~23k, 텍스처 대부분 1K | 가장 가벼움(256px 텍스처 1장) | 약 144만 트라이앵글, 4K, Nanite·Lumen |
| 그랩 | ✅ 상품이 낱개 메시, 빈 진열대 따로 있음 | 낱개 + 조립 세트 | 진열대에 합쳐졌는지 안 나와 있음 |
| 열리는 부분 | ✅ 냉장고 문·뚜껑·서랍·컨베이어가 경첩·슬라이드 축 피벗의 자식 메시 | 안 나와 있음 | 동작 설명 없음 |
→ 그랩·콜리전·가벼움이 모두 확인된 건 Vuena뿐. 다른 둘은 백업

### 5-3. 들어 있는 것
- UE 프로젝트: 스태틱 메시 **592개**, LOD, 콜리전, **데모 맵 4개**(Day/Night, 계산대·창고 장면 등. 정확한 맵 이름·내용은 받아서 확인)
- 분류: 계산대(Checkout), 창고(Storage), 진열대(Shelving), 냉장·냉동(Cooling), 신선식품(Fresh), 상품(Products), 벽·바닥·문, 가격표·표지, 외부, 창고방(Back room)
- 상품 종류: 캔, 시리얼, 병, 냉동식품, 생필품, 과일·빵 + 컵라면, 주스 팩, 과일 파우치, 양념통, 스프레이 캔, 세제 통, 스펀지, 호일 상자, 4L 물통, 크림 튜브, 쿠키 통, 핸드솝 펌프
- 진열대는 빈 버전과 상품이 채워진 버전(배경용)이 따로 있다. 냉동고도 빈 버전 / 채워진 버전
- 바구니 손잡이도 자식 메시로 분리돼 있다. 컨베이어는 머티리얼 V 오프셋을 스크롤해 움직이는 방식(1 UV = 1m)
- 실제 크기 스케일

### 5-4. 없는 것 / 확인할 것
- **조명이 없다** → 직접 배치한다. VR 템플릿 렌더링 설정(Forward Shading, Lumen 꺼짐) 기준으로 Directional/Sky Light + 천장 Point/Rect Light 몇 개, Movable 또는 Static으로 굽기
- Nanite 여부, 콜리전 종류(단순/UCX/복잡), UE 머티리얼 수는 페이지에 없다 → 받아서 확인
- 완성 매장 데모(18×14m, 상품 약 5,500개)는 **Blender/GLB/Godot 장면**이다. UE 데모 맵이 그만큼 채워져 있는지는 확인 필요. 덜 채워져 있으면 진열대·상품을 직접 배치(실제 크기라 스냅 배치 쉬움)
- 사람·식물·조명은 포함 안 됨 (NPC는 MetaHuman, 3장)

### 5-5. 받은 뒤 순서 (데스크톱 과제3 프로젝트)
1. itch.io에서 UE 프로젝트 zip 다운로드 → 압축 해제 → **UE 5.8로 열기**(버전 변환 안내 나오면 사본 열기)
2. 그 프로젝트에서 에셋 폴더 우클릭 → **Asset Actions → Migrate** → 과제3 프로젝트의 `Content` 폴더 선택 (폴더 수동 복사보다 참조가 안전)
   - 또는 반대로, 이 프로젝트를 과제3 베이스로 쓰고 VR·Convai·MetaHuman을 얹는 것도 가능 — 시작 시 Claude와 정함
3. 데모 맵들을 열어 구성 확인 → 가장 매장에 가까운 맵을 복제해 과제 레벨로 사용
4. **물리 체크**(5-7) → 조명 → VR Preview로 프레임 확인
5. PlayerStart(계산대 뒤)·NPC(입구)·Spot_*·NavMesh·GameMode Override (3-6) → NPC Objects 등록

### 5-6. 그랩 붙이기 (VR 템플릿 기본 기능, 따로 살 필요 없음)
- VR 템플릿의 **GrabComponent**(VRTemplate `GrabComponent`)를 쓴다. VR 템플릿의 잡을 수 있는 큐브 BP(예: `BP_PickupCube`)가 예시다
- 방법: 잡을 상품용 액터 BP 하나 만들기 → StaticMesh(상품 메시) **Simulate Physics ✔**, 콜리전 프리셋 PhysicsActor → **GrabComponent** 자식으로 추가(Grab Type = Free) → 상품별로 메시만 바꿔 배치
- 잡을 상품만 이 BP로 놓고(수십 개 이내), 나머지 배경 상품·채워진 진열대는 정적 메시 그대로 둔다
- 작은 상품의 콜리전은 박스/캡슐 단순 콜리전으로(복잡 콜리전은 물리 시뮬레이션에 못 씀), 질량은 실제와 비슷하게(Mass Override)
- 냉장고 문(선택): 문 메시가 경첩 피벗의 자식이라 Physics Constraint(Angular Swing 제한) + GrabComponent로 열리는 문을 만들 수 있다. 시간이 남으면 한다

### 5-7. 물리 체크 (디자인보다 우선)
1. **콜리전**: 진열대·냉장고·계산대·벽에 콜리전이 실제로 있는지 (뷰포트 Show → Collision, 또는 `show collision` 콘솔). 플레이어가 벽·카운터를 통과하지 않는지 VR로 확인
2. **NavMesh**: `P` 키로 통로에 초록 영역이 이어지는지. 진열대 사이 통로가 NPC가 지나갈 만큼 넓은지(NavMesh Agent Radius 기본 35cm). 작은 상품 메시는 내비 영향 끄기(Can Ever Affect Navigation 해제)로 구멍 방지
3. **NPC 이동**: FloatingPawnMovement는 **중력이 없고**, MetaHuman BP 루트는 캡슐이 아님 → 경로를 벗어나면 진열대를 뚫을 수 있음. AI MoveTo는 NavMesh 경로로만 움직이게 하고, 이동 중 공중에 뜨거나 바닥에 박히지 않는지(NPC Z = 바닥 높이) 확인
4. **AI MoveTo 도착 거리**: Acceptance Radius 100(슬라이드 값) — 플레이어 앞에서 너무 멀리/가까이 서면 이 값과 카운터 위치로 조정. 카운터가 NavMesh를 막아 플레이어에게 못 닿으면 On Fail로 빠짐 → 플레이어가 서는 자리 앞까지 NavMesh가 닿는지 확인
5. **상품 물리(선택)**: 손에 잡거나 떨어뜨릴 상품만 Simulate Physics + 콜리전(단순 박스/캡슐), 나머지 수백 개 상품은 정적으로 둠(성능·흔들림 방지)
6. **겹침 시작 금지**: PlayerStart·NPC·상품이 다른 콜리전과 겹친 채 시작하지 않게 배치(튕김·끼임 방지)
7. **그랩 상품**: 잡았다 놓았을 때 진열대·바닥을 뚫고 떨어지지 않는지(작고 빠른 물체는 CCD 켜기), 손에서 튀지 않는지, 놓은 상품이 NPC 경로를 막지 않는지(물리 상품은 Can Ever Affect Navigation 해제)
8. **열리는 냉장고 문(만들 경우)**: 문이 플레이어·NPC와 부딪혀 튕기지 않게 각도 제한·감쇠(Angular Damping) 설정

### 5-8. 백업 후보 (Vuena에 문제 있을 때)
- Neighborhood Market Kit - Realistic (Fab, 무료): https://www.fab.com/listings/3b43168e-9116-4c94-87ae-c6d5331f9336 — 콜리전 UCX·완성 맵 4개, 대신 약 144만 트라이앵글·4K·Nanite·Lumen이라 VR엔 무거움. 매장 내부만 남겨 쓴다
- LP Architects Supermarket Kit (Fab, 6,549원): https://www.fab.com/listings/9092d69d-0cec-4e95-9536-4bcf80250539 — 가장 가벼움(256px 텍스처 1장), 콜리전 미기재·진열용 맵만 있음
