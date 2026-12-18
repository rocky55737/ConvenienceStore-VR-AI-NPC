# 과제3 재현 가이드 — 편의점 손님 MetaHuman Convai NPC (UE 5.8 VR)

> 이 문서만 보고 사람이 **처음부터 똑같이** 만들 수 있도록, 진행한 작업을 순서대로 적는다.
> 작업이 진행될 때마다 이어서 추가된다. 설계·배경 설명은 `Assignment3_Handoff.md` 참고.
> 표기: `메뉴 → 하위 메뉴`, **굵게** = 눌러야 하는 버튼/입력값, ✔ = 체크, ☐ = 체크 해제

---

## 0. 준비물
- Windows PC, Unreal Engine **5.8** (Epic Games Launcher)
- Meta Quest + USB-C 케이블 (Quest Link)
- Git + Git LFS (`git lfs version`으로 확인)
- Convai 계정(convai.com), Epic 계정(MetaHuman Rig 생성에 필요)
- (선택) Claude Code — MCP로 에디터 조작

---

## 1. 프로젝트 만들기
1. Epic Games Launcher → Unreal Engine 5.8 **실행**
2. 프로젝트 브라우저 → **게임(Games)** → 템플릿 **Virtual Reality** 선택
3. 프로젝트 설정: Blueprint, 데스크톱, 품질 프리셋 기본값, 시작용 콘텐츠 포함
4. 위치 `C:\Study\Unive\ExtendedReality\ExtendedReality_P3\`, 이름 **ConvenienceStoreGame** → **생성**

## 2. Git 저장소 설정
1. GitHub 저장소는 **Private**으로 둔다 (Vuena 에셋은 재배포 금지, Convai API 키가 `Config/*.ini`에 저장됨).
   - 웹: 저장소 → Settings → General → Danger Zone → Change visibility → Private
   - 또는 `gh repo edit <owner>/<repo> --visibility private --accept-visibility-change-consequences`
2. Git LFS 사용: 프로젝트 폴더(`ConvenienceStoreGame/`)에서 `git lfs install` 후 `.gitattributes` 작성 — 이 저장소의 `.gitattributes`를 그대로 복사하면 된다(`*.uasset`, `*.umap`, `*.fbx`, 이미지·오디오 → LFS).
3. `.gitignore`는 프로젝트 폴더 안에 둔다(패턴이 `.gitignore` 위치 기준). UE 기본 무시 목록(`Binaries/ Intermediate/ Saved/ DerivedDataCache/ .vs/ *.sln`)에 다음을 추가:
   ```
   .idea/  .vscode/  *.code-workspace
   .claude/settings.local.json
   *.zip  *.7z  *.rar  _Downloads/
   Content/Developers/
   ```
4. 커밋되는 것: `Config/`, `Content/`, `*.uproject`, `Docs/`, `CLAUDE.md`, `.mcp.json`, `.claude/settings.json`

## 3. 플러그인 + Unreal MCP 자동 연결
### 3-1. 플러그인 켜기 (에디터에서 손으로)
`편집 → 플러그인`에서 검색해 ✔ 후 **에디터 재시작**:
| 검색어 | 플러그인 | 용도 |
|---|---|---|
| `Unreal MCP` | Unreal MCP (ModelContextProtocol, Experimental) | Claude가 에디터 조작 |
| `All Toolsets` | All Toolsets (Experimental) | MCP가 쓸 에디터 도구 모음 |
| `Convai` | Convai | NPC 대화·액션 (먼저 Fab/런처에서 **엔진에 설치**) |
| `MetaHuman Creator` | MetaHuman Creator | MetaHuman 만들기 (의존 플러그인 자동) |

→ 결과적으로 `.uproject`의 `Plugins`에 `ModelContextProtocol`, `AllToolsets`, `ConvAI`, `MetaHumanCharacter`가 `Enabled: true`로 들어간다.

### 3-2. MCP 서버 자동 시작
- `편집 → 에디터 개인설정 → (플러그인) Model Context Protocol` → **Auto Start Server ✔**, Server Port Number **8000**, Server Url Path **/mcp**
- 이 설정은 개인 설정(`Saved/`)에 저장돼 Git에 안 올라가므로, 저장소에는 `Config/DefaultEditorPerProjectUserSettings.ini`로 기본값을 넣어 두었다:
  ```ini
  [/Script/ModelContextProtocolEngine.ModelContextProtocolSettings]
  bAutoStartServer=True
  ServerPortNumber=8000
  ServerUrlPath=/mcp
  ```
- 확인: 에디터 재시작 후 `창 → 출력 로그`에서 `LogModelContextProtocol` 검색 → 서버 시작 로그

### 3-3. Claude Code 연결
- 프로젝트 폴더에 `.mcp.json`:
  ```json
  { "mcpServers": { "unreal": { "type": "http", "url": "http://127.0.0.1:8000/mcp" } } }
  ```
- `.claude/settings.json`에 `"enableAllProjectMcpServers": true` → 승인 묻지 않고 자동 연결
- Claude Code를 `ConvenienceStoreGame/` 폴더에서 실행 → `/mcp`에서 `unreal` ✔ 확인 (에디터가 먼저 켜져 있어야 함)

### 3-4. 재시작 후 확인 (결과)
- 에디터를 껐다 켠 뒤 Claude Code를 실행하면 `unreal` 서버가 자동 연결된다(따로 승인 없음).
- 손으로 확인하려면: `편집 → 플러그인` 검색 `Convai` → 버전 **4.0.0-beta.27** ✔, `MetaHuman Creator` ✔
- Convai 플러그인 콘텐츠 확인: 콘텐츠 브라우저 오른쪽 위 **세팅(⚙) → 플러그인 콘텐츠 표시 ✔** → `ConvAI 콘텐츠/MetaHumans/Animations/Motion/Actions/` 아래 `Looser`, `Clap`, `Winner` 등 폴더가 보이면 OK

---

## 4. 폴더 구성
1. 콘텐츠 브라우저에서 `Content`(= `/Game`) 선택 → 빈 곳 우클릭 → **새 폴더** → 이름 **Assignment3**
2. `Assignment3` 안에서 같은 방법으로 폴더 4개: **Maps**, **Blueprints**, **Anims**, **MetaHumans**
   - `MetaHumans`는 나중에 MetaHuman Assemble 출력 루트로 쓴다(기본값 `/Game/MetaHumans` 대신)
3. 참고: 빈 폴더는 Git에 올라가지 않는다. 다른 PC에서 받았을 때 폴더가 없으면 다시 만든다(에셋이 들어가면 자동으로 생김).

## 4-1. 공지 슬라이드 보관
- 공지 사진 7장을 `Docs/slides/`에 목적별 이름으로 둔다:
  | 파일 | 단계 |
  |---|---|
  | `01_SetupConvaiPawnMovement.png` | 1 |
  | `02_CreateAnimMontage.png` | 2 |
  | `03_AddChatbotAction.png` | 3~6 |
  | `04_CreateActionHandlerNode.png` | 7 |
  | `05_ActionHandlerDialog_Result.png` | 8~9 |
  | `06_ActionGraph_MoveTo_PlayMontage.png` | 10~18 |
  | `07_NavMeshBoundsVolume.png` | 19~20 |

## 4-2. Convai API 키
1. 에디터 상단의 Convai 창(홈) → **로그인**(Google) → 브라우저에서 로그인 완료하면 키가 자동으로 들어간다.
   - 또는 `편집 → 프로젝트 세팅 → 플러그인 → Convai → API Key`에 convai.com의 키를 붙여 넣는다.
2. 저장 위치: `Config/DefaultEngine.ini`의 `[/Script/Convai.ConvaiSettings]` → `API_Key=`. 저장소가 private이라 커밋한다.
3. ⚠ **Google 로그인 직후 Unreal MCP가 끊긴다.** Convai 로그인 콜백이 HTTP 서버의 리스너를 전부 멈추면서(로그 `LogHttpServerModule: Stopping all listeners...`) MCP 포트 8000도 닫힌다 → **에디터를 재시작**하면 복구된다.

## 4-3. "GameFeatureData 항목이 없습니다" 팝업
- 메시지: "에셋 매니저 세팅에 게임 피처 플러그인이 작동하기 위해 필요한 GameFeatureData 타입의 에셋을 위한 항목이 포함되어 있지 않습니다. 스캔할 프라이머리 에셋 타입에 항목을 추가할까요?"
- **예**를 누른다. → `Config/DefaultGame.ini`의 `[/Script/Engine.AssetManagerSettings]`에 `+PrimaryAssetTypesToScan=(PrimaryAssetType="GameFeatureData", ...)`이 추가된다.
- 손으로 확인: `편집 → 프로젝트 세팅 → 게임 → 에셋 매니저 → Primary Asset Types to Scan`에 `GameFeatureData` 항목이 있으면 OK. 에디터를 다시 켰을 때 팝업이 안 뜨면 해결된 것.
- 같이 바뀌는 것: 엔진 기본 `Map`, `PrimaryAssetLabel` 항목이 `-`/`+`로 다시 쓰이고 `bOnlyCookProductionAssets` 등 기본값이 함께 적힌다(정상).

## 5. Vuena Store Kit 가져오기
1. itch.io(https://vuena.itch.io/store-simulator-kit)에서 구매 → **"Unreal Engine 5.4-5.8 project"** 받기 → `Store-Simulator-Kit-v3.1.1-Unreal-itch.zip`(약 48MB) 압축 풀기
2. 풀린 폴더 구성: `VuenaStore/VuenaStore.uproject`(EngineAssociation 5.4) + `VuenaStore/Content/VuenaStore/{Cinematics, Maps, Materials, Meshes, Textures}`
   - `Meshes` 하위: Checkout, Cooling, Exterior, Fresh, Products, Shell, Shelving, Signage, Storage
   - 데모 맵 4개: `Demo_Checkout_BackRoom`, `Demo_Store_Day`, `Demo_Store_Night`, `Overview`
3. 가져오는 방법 (둘 중 하나, 결과 같음)
   - **A. 폴더 복사 (이번에 사용)**: 과제3 에디터를 **끈 상태**에서 `VuenaStore/Content/VuenaStore` 폴더를 통째로 과제3 프로젝트의 `Content/` 아래에 복사 → `Content/VuenaStore`. 에셋 경로가 원래대로 `/Game/VuenaStore/...`라 참조가 깨지지 않는다.
     - 근거: 키트 에셋이 참조하는 패키지는 `/Game/VuenaStore`와 엔진 기본(`/Engine/BasicShapes` 등)뿐이다(다른 `/Game/` 폴더 참조 없음). 그래서 폴더 이름만 바꾸지 않으면 Migrate와 같다.
   - **B. Migrate**: `VuenaStore.uproject`를 UE 5.8로 열기(변환 안내 → 사본 열기) → 콘텐츠 브라우저 `VuenaStore` 폴더 우클릭 → **Asset Actions → Migrate** → 확인 → 대상 폴더로 과제3 프로젝트의 `Content` 선택
4. 결과: 파일 899개(.uasset/.umap), 약 67MB. 에디터를 켜면 콘텐츠 브라우저에 `VuenaStore` 폴더가 보인다.
5. 라이선스상 재배포 금지 → 저장소는 private 유지(LFS로 커밋).
6. 확인: 에디터를 켜서 `VuenaStore/Maps/Demo_Store_Day`를 더블클릭해 열기 → 출력 로그에 Vuena 관련 Error/Warning 없음.
   - Demo_Store_Day는 **완성된 매장**이다: 스태틱 메시 약 5,850개 + 조명(Directional·Sky·Rect 28·Spot 6·Point 2) + PlayerStart 1 + 시네 카메라·레벨 시퀀스.
   - 아웃라이너 폴더: `Cameras, Cinematics, Gameplay, Lighting/{Interior,Sky}, Store/{Exterior, Fixtures/{Checkout,Cooling,Exterior,Fresh,Shelving,Signage,Storage}, Shell, Stock}`

## 5-1. 과제 레벨 만들기 (데모 맵 복제)
1. 콘텐츠 브라우저 `VuenaStore/Maps/Demo_Store_Day` 우클릭 → **복제(Duplicate)** → 이름 **L_Store**
2. 만든 `L_Store`를 `Assignment3/Maps` 폴더로 끌어다 놓기 → **여기로 이동** (또는 처음부터 `Assignment3/Maps`에서 복제)
3. `L_Store` 저장(Ctrl+S) → 더블클릭해 열기. 이후 작업은 모두 `/Game/Assignment3/Maps/L_Store`에서 한다(원본 데모 맵은 건드리지 않음).

### 매장 배치 (좌표: 앞벽·창문 = Y 0, 매장 안쪽 = -Y, 입구 = X 약 300)
- 원래 PlayerStart: (400, -80, 100), Yaw -90 — 입구 바로 안쪽

## 5-2. 계산대 3개 → 1개
1. 아웃라이너에서 `Store/Fixtures/Checkout` 폴더를 펼친다. 컨베이어 계산대 `checkout_conveyor_300_0299`(X 1060), `_0300`(X 1240), `_0301`(X 1420)이 있다.
2. **가운데 `_0300`만 남긴다.** `_0299`와 `_0301`을 선택하고 Delete.
3. 지운 계산대 위에 올려져 있던 상품도 지운다(안 지우면 공중에 뜸). 아웃라이너 검색창에 이름을 넣어 찾아서 Delete:
   - `_0299` 위: `prod_cereal_l_a_5753`, `prod_can_6pack_b_5754`, `prod_chips_bag_c_5755`
   - `_0301` 위: `prod_pizza_box_a_5758`, `prod_milk_carton_b_5759`, `prod_coffee_bag_c_5760`
4. Ctrl+S. 셀프 계산대 3대(`self_checkout_0302~0304`, X 1753)는 그대로 둔다.

## 5-3. 남은 계산대를 창문과 나란히 돌리기
1. 아웃라이너에서 `checkout_conveyor_300_0300` 선택 → 디테일 **Transform → Rotation Z(Yaw)** `90` → **0**. 위치 (1240, -205, 0)은 그대로(피벗이 계산대 한가운데라 제자리에서 돈다).
   - 결과 범위: X 1090~1390, Y -253~-157 (창문과 나란히 300cm)
   - ⚠ Yaw **180**으로 하면 같은 자리지만 앞뒤가 반대로 놓인다. **0**이 맞다.
2. 계산대 위 상품 2개도 같은 중심으로 돌린다(위치와 Yaw를 둘 다 바꿈):
   | 액터 | Location 전 → 후 | Yaw 전 → 후 |
   |---|---|---|
   | `prod_detergent_jug_a_5756` | (1244, -280, 86) → **(1165, -209, 86)** | -85 → **-175** |
   | `prod_bread_sliced_b_5757` | (1233, -315, 86) → **(1130, -198, 86)** | -90 → **-180** |
3. Ctrl+S.

## 5-4. 출구 문 추가 (계산대 옆)
- 앞벽(Y 0) 구성, 2m 모듈: `wall_2m_0126`(X 0~200) · **`door_sliding_auto_0127`(X 200~400, 입구)** · `wall_2m_storefront_0128~0133`(유리창 6칸, X 400~1600) · `wall_2m_0134`(X 1600~1800). 뒷벽에 `door_back_steel_0158`(직원용, EXIT 표지)이 있지만 계산대와 멀다.
1. 아웃라이너에서 `wall_2m_storefront_0133`(X 1400~1600, 계산대 바로 오른쪽 유리창 칸) 선택 → Delete
2. 콘텐츠 브라우저 `VuenaStore/Meshes/Shell/SM_door_sliding_auto`를 뷰포트로 끌어다 놓기
3. 디테일 Transform: Location **(1600, 0, 0)**, Rotation Yaw **180**, Scale 1 (입구 문과 같은 피벗 규칙 → X 1400~1600에 딱 맞음)
4. 아웃라이너에서 이름을 **door_sliding_auto_exit**로 바꾸고(F2) `Store/Shell/Shell` 폴더로 끌어 넣기 → Ctrl+S

## 5-5. PlayerStart를 계산대 뒤로 (유리창과 계산대 사이)
1. 아웃라이너 `Gameplay` 폴더의 **PlayerStart** 선택
2. 디테일 Transform: Location **(1240, -80, 100)**, Rotation Yaw **-90** (매장 안쪽·입구 쪽을 봄)
   - Y -80 = 유리창(Y 0)과 계산대 뒷면(Y -157) 사이 한가운데, X 1240 = 계산대 가운데
   - 원래 값은 (400, -80, 100), 입구 바로 안쪽
3. 그 자리에 겹치는 물건이 없는지 확인(아이콘에 "BAD size" 경고가 없으면 OK) → Ctrl+S

## 5-6. GameMode를 VR용으로 (중요)
- 데모 맵을 복제했기 때문에 `L_Store`의 월드 세팅이 GameMode를 **GameModeBase**로 덮어쓰고 있었다 → 이대로면 VR Pawn이 아니라 기본 폰으로 시작한다.
1. `창 → 월드 세팅` → **Game Mode → GameMode Override** = **BP_XRGameMode** (`/Game/XRFramework/Blueprints/`) → Ctrl+S
   - 프로젝트 기본값(`DefaultEngine.ini`의 `GlobalDefaultGameMode`)과 같은 것. 나중에 Convai 플레이어 컴포넌트를 붙인 VR Pawn으로 바꿀 때 다시 손댄다(Handoff 3-6).

## 5-7. 물리 체크 결과 (Handoff 5-7)
손으로 확인하려면 뷰포트 `표시(Show) → 콜리전` 또는 콘솔 `show collision`.
| 확인 | 결과 |
|---|---|
| 벽·유리창·바닥·바깥 바닥 | 충돌 있음 (막힘) |
| 계산대 | 충돌 있음 — 플레이어 쪽에서 계산대 뒷면(Y -160)에 막힘 |
| 진열대 통로 | 충돌 있음 |
| 자동문 2개(입구·출구) | **닫힌 정적 메시 + BlockAll** → 사람·NPC 모두 못 지나감 |
| 데모 시네마틱 `FlyThrough_Day_Player` | Auto Play **꺼짐** → 플레이 시작 때 재생 안 됨 (그대로 둠) |
| NavMesh | 처음엔 없었음 → 5-8에서 추가 |

## 5-8. NavMesh 깔기 (텔레포트가 안 될 때)
- 증상: VR Preview에서 시작 위치는 맞는데 **텔레포트가 안 된다**. 템플릿 `BP_XRPawn`의 텔레포트는 조준한 지점을 NavMesh 위로 투영(`ProjectPointToNavigation`)해서, NavMesh가 없으면 아무 데도 갈 수 없다. 템플릿 맵 `L_XRTemplate`에는 NavMesh가 있지만, Vuena 데모 맵을 복제한 `L_Store`에는 없다.
- 회전이 "툭툭 끊기는" 건 템플릿 기본값인 **스냅 턴**이라 정상이다.
1. `창 → 액터 배치(Place Actors)` → 검색 `Nav Mesh Bounds Volume` → 뷰포트로 끌어 놓기
2. 디테일 패널:
   - 이름 `NavMeshBounds_Store`
   - Location **X 900, Y -700, Z 100**
   - Scale **X 8.9, Y 6.9, Z 2** (기본 크기가 200 cm 박스라서 → X 10~1790, Y -1390~-10, Z -100~300, 매장 안쪽 전체)
3. 뷰포트에서 **P** 키 → 바닥이 초록색으로 덮이면 NavMesh가 생긴 것 (아웃라이너에 `RecastNavMesh-Default`도 자동 생성됨) → Ctrl+S
- 손님(NPC) 이동(슬라이드 19~20)에도 이 NavMesh를 그대로 쓴다.
- 조작(Quest, `IMC_Default` 기준): **오른손 썸스틱을 앞으로 밀고 있으면** 텔레포트 포물선이 나오고, 놓으면 그 자리로 이동한다(`IA_Move` = Right Thumbstick Y). **왼손 썸스틱 좌우** = 스냅 턴(`IA_Turn` = Left Thumbstick X). 스틱으로 걷는 연속 이동은 템플릿에 없다.

## 5-9. MimicPro 플레이어 넣기 (최종 과제: IK Rig + 핸드 트래킹 + VR 템플릿 연동)
노트북 `VRProject`의 과제2 최종본(AnimBP v14b_final)을 `MimicPro_Transfer` 패키지로 옮겨 왔다. 원본 재현 문서: 패키지의 `Extras/Docs/Assignment2_Rebuild.docx`.
1. **에디터를 끈 상태에서** `MimicPro_Transfer/Content/MimicPro` 폴더를 통째로 `<프로젝트>/Content/` 아래에 복사 → `Content/MimicPro/{Animation,Blueprints,Demo}` (272개 파일, 약 454MB)
   - 폴더 이름·위치를 바꾸면 내부 참조 `/Game/MimicPro/...`가 깨진다. `Content/MimicPro/MimicPro/`처럼 한 단계 더 들어가도 안 된다.
2. (선택) 캘리브레이션 재사용: `Extras/SaveGames/VRBodySave.sav` → `<프로젝트>/Saved/SaveGames/`에 복사 (Saved는 Git에 안 올라감)
3. 플러그인: OpenXR · OpenXRHandTracking · OpenXREyeTracker는 VR 템플릿에서 이미 켜져 있음 → 할 일 없음
4. 입력: `편집 → 프로젝트 세팅 → 엔진 → Enhanced Input → Default Mapping Contexts`에서 **첫 줄 `IMC_Default`를 `IMC_VRBody_Character`(`/Game/MimicPro/Blueprints/Input/`)로 바꾼다** (Priority 0, Add Immediately ✔, Register With User Settings ☐). IMC_Hands / Weapon_Left / Weapon_Right / Menu는 그대로 → **에디터 재시작**
   - 파일로 하면 `Config/DefaultInput.ini`의 `[/Script/EnhancedInput.EnhancedInputDeveloperSettings]` 첫 줄을:
     `+DefaultMappingContexts=(InputMappingContext="/Game/MimicPro/Blueprints/Input/IMC_VRBody_Character.IMC_VRBody_Character",Priority=0,bAddImmediately=True,bRegisterWithUserSettings=False)`
   - 왜 IMC_Default를 빼나: 이전 프로젝트(노트북 VRProject, 정상 동작 확인본)가 이렇게 되어 있다. IMC_Default는 **그립 → IA_Grab_*_Pressed/Released, 오른쪽 스틱 Y → IA_Move**를 매핑하는데 IMC_VRBody_Character도 같은 액션을 매핑해서, 둘 다 켜 두면 잡기·텔레포트 입력이 두 번씩 들어간다. (처음엔 둘 다 켜 뒀다가 2026-12-10에 이전 프로젝트와 맞춤)
5. 에디터 켜기 → 확인
   - 콘텐츠 브라우저 `MimicPro` 우클릭 → **Fix Up Redirectors** (리디렉터 0개였음)
   - `BP_VRCharacter`, `BP_VRBodyComponent`, `VRBody_GameMode`, `UE5_VRBody_AnimBP`(Animation/UE5Skeleton), `Demo/Blueprints/UI/UI_BP` 열어서 **컴파일** → 5개 모두 에러·경고 없음
   - `VRBody_GameMode` → 클래스 디폴트 **Default Pawn Class = BP_VRCharacter** 확인
6. `L_Store` 열기 → `창 → 월드 세팅` → **GameMode Override = VRBody_GameMode** (5-6의 BP_XRGameMode에서 바꿈)
7. 아웃라이너 `RecastNavMesh-Default` 선택 → 디테일 **Runtime Generation = Dynamic** (Static이면 MimicPro 텔레포트가 항상 무효였음 — Rebuild 문서 4-4) → Ctrl+S
8. 핸드 트래킹 쪽 준비 (PC·헤드셋, 처음 한 번)
   - PC Meta Horizon(Link) 앱: 설정 → 일반 → **OpenXR Runtime = Meta** / 설정 → 베타 → **개발자 런타임 기능** 켜기 (v210부터 "OpenXR을 통한 손 추적" 스위치는 없음 — 5-11 3번)
   - 헤드셋: 설정 → 움직임 추적 → **핸드 트래킹** 켜기, **자동 전환(컨트롤러↔손)** 켜기
   - **Link를 먼저 연결한 뒤** 에디터 실행 (먼저 켜면 VR Preview가 비활성)
   - 확인: `Saved/Logs/ConvenienceStoreGame.log`에 `Initialized OpenXR on Oculus runtime`, `XR_EXT_hand_tracking`
9. VR Preview 조작 (MimicPro)
   - 시작 후 **똑바로 서서 왼쪽 스틱 클릭 = 캘리브레이션** (README는 Seated 모드 권장. 팔이 길어 보이면 `Saved/SaveGames/VRBodySave.sav` 지우고 다시)
   - 오른손 **B 누르고 있기** = 텔레포트 포물선 → 떼면 이동 / 왼쪽 스틱 = 걷기(다리 애니) / 오른쪽 스틱 아래 = 앉기
   - 그립 = 잡기 / 컨트롤러를 내려놓으면 맨손: 쥐기 = 잡기, 검지 = 사격, 엄지척

## 5-10. 손↔컨트롤러 전환 (이전 프로젝트 원래 식 유지)
- 전환 식은 이전 프로젝트(VRProject, 노트북에서 실측 정상)와 **같게 둔다**: `HTHandMode = bValid AND NOT(Cast To MotionControllerComponent(Left/Right Controller).IsTracked)` → `HTBlend = FInterpTo(..., 12)` (Rebuild 문서 3-5). 할 일 없음.
- 기록: 2026-12-10에 "bValid는 한 번 받으면 계속 true"라는 엔진 코드를 근거로 `TrackingStatus == Tracked` 식으로 바꿔 봤으나 VR에서 여전히 전환이 안 돼서 **원래 식으로 되돌렸다**. 이전 프로젝트와 실제로 달랐던 것은 입력 설정(5-9 4번, IMC_Default)이었다.
- 확인 (VR Preview): 컨트롤러를 쥐면 손이 컨트롤러를 따라감 → 내려놓고 Quest가 손으로 바뀌면 0.3초에 걸쳐 실제 손으로 → 다시 집으면 컨트롤러로 복귀
- 그래도 안 되면 확인할 것 (데스크톱은 새 PC): 5-11 절차(Link 베타 → 개발자 런타임 기능, USB 디버깅, MQDH) / 헤드셋 핸드 트래킹·자동 전환 켜기 / **Link 연결 후 에디터 실행**

## 5-11. 새 PC에서 Quest 연결 다시 하기 (Link + MQDH, 수업 가이드)
- 배경: 노트북에서 잘 되던 MimicPro가 데스크톱(새 PC)에서는 **컨트롤러가 전혀 추적되지 않았다**(5-10, 측정 2). 프로젝트 설정은 이전과 같아서 PC 쪽 Link·개발자 설정이 원인일 가능성이 높다. **다른 PC에 연결하면 Link 연결, USB 디버깅 승인, MQDH 설정을 처음부터 다시 해야 한다.**
1. 프로그램 설치·로그인 (PC): **Meta Horizon Link**와 **Meta Quest Developer Hub(MQDH)** 설치 → 둘 다 Quest·폰 앱과 **같은 Meta 계정**으로 로그인
2. 개발자 모드 (스마트폰): Meta Horizon 앱 → 연결된 Quest → 헤드셋 설정 → **개발자 모드 ON** (이미 켜져 있으면 생략)
3. Link 설정 (PC, Meta Horizon Link v210 한국어 화면 기준): 설정 →
   - 베타 탭: **개발자 런타임 기능 ON** (MR·패스스루 실습이면 **Meta Horizon Link를 통한 패스스루**도 ON, 나머지 시선·표정·공간 데이터는 OFF 그대로)
   - 일반 탭: **알 수 없는 출처 ON**, **OpenXR 런타임** 줄이 "Meta Horizon Link가 활성 OpenXR 런타임으로 설정되었습니다"(버튼이 회색)인지 확인. 버튼이 눌리는 상태면 **Meta Horizon Link를 활성으로 설정** 클릭
   - v210에는 예전 **"OpenXR을 통한 손 추적" 스위치가 없다** → 개발자 런타임 기능만 켜면 손 추적 확장(`XR_EXT_hand_tracking`)이 들어온다. 2026-12-12 에디터 로그에서 `XR_EXT_hand_tracking` 확인됨
   - USB-C 케이블로 연결 후 Link 연결 (헤드셋 빠른 설정 → Link, 또는 MQDH Link 패널의 **Connect**)
4. USB 디버깅 (Quest 착용): 일반 홈 화면에서 `Allow USB debugging?` 팝업 → **허용**. 팝업이 안 뜨면 Link 종료 → 케이블 뽑았다 다시 꽂기. **허용해야 다음 단계로 넘어갈 수 있다.**
5. MQDH 확인 (PC): MQDH → **Device Manager** → Quest 상태가 **Active**인지. 안 보이면 2번·4번 다시 확인
6. 근접 센서 끄기 (MQDH): Device Manager → Quest 선택 → Device Actions → **Proximity Sensor → Disable** (헤드셋을 벗어도 화면이 안 꺼짐)
7. 경계 끄기 (필요할 때만): Device Actions → **Boundary → Disable** (걸어 다니는 테스트에서는 켜 두기)
8. 근접 센서가 계속 켜지면: MQDH → Settings → **Automatically Disable Proximity Sensor ON**
9. 최종 확인: Link 연결됨 / MQDH에 `Active` / USB 디버깅 허용됨 / 근접 센서·경계 설정 확인
10. 그다음 **Link 연결 상태에서** 에디터를 켜고 L_Store VR Preview → 컨트롤러를 쥐면 손이 컨트롤러를 따라오는지, 내려놓으면 맨손으로 바뀌는지(5-10 확인 항목)
- ※ 프로그램 버전에 따라 메뉴 위치가 다를 수 있다.
- ※ **NVIDIA 드라이버**: Link 앱 상단에 "591.86 이전 버전으로 롤백하세요" 빨간 배너가 뜨면 따른다 (2026-12-12 이 PC는 610.88 → 롤백). NVIDIA 드라이버 다운로드 페이지에서 591.86을 받아 설치 → 사용자 지정 설치 → "새로 설치 실행" 체크 → PC 재시작.
- ※ **컨트롤러를 쥐어도 Quest 시스템의 투명한 손만 보이고 언리얼에서 컨트롤러가 추적 안 되면 (2026-12-12 실제 원인·해결)**: PC Link 앱 → 기기 화면에 **"컨트롤러를 찾을 수 없음"**이 떠 있는지 본다. Meta 버튼은 눌려도 추적은 안 되는 상태다. 프로젝트 문제가 아니다(템플릿 맵·다른 프로젝트도 똑같음).
  - 해결: 헤드셋 **설정 → 기기 → 컨트롤러**에서 왼쪽·오른쪽 컨트롤러를 각각 **페어링 해제 → 다시 페어링**(폰 Meta Horizon 앱 → 기기 → 컨트롤러에서도 가능) → Link 다시 연결 → VR Preview에서 컨트롤러를 따라오는지 확인.
  - 참고: 세션 입력 포커스는 정상이었다. 에디터 콘솔(`~`)에 `log LogHMD Verbose`를 입력하고 VR Preview를 실행한 뒤 출력 로그에서 `FOCUSED`를 검색하면 확인할 수 있다.
- ※ 수업 가이드 2장(VR 템플릿 프로젝트 생성, MimicPro 압축 해제·복사)은 이 프로젝트에서 이미 했다(1장, 5-9).

## 5-12. 손가락 마디별 추적 (보이는 움직임만, 입력 판정은 그대로)
- 목표: 맨손일 때 MimicPro 손가락 뼈 15개×2를 Quest가 추적한 실제 손가락 마디 방향으로 돌린다.
- **입력 판정(세 손가락 접기 = 잡기, 검지, 엄지척)은 손대지 않는다.** `Calculate Bone Transforms`의 HTGrasp/HTIndexCurl/HTPoint/HTThumbUp 계산과 IA_Hand_* 입력은 그대로 두고, 화면의 손가락 모양만 새로 덮어쓴다.
- 원리: 뼈마다 "마디 방향(X) + 손바닥 가로축(검지 뿌리 - 새끼 뿌리, Y)"으로 프레임을 만든다. 레퍼런스 포즈에서 그 프레임과 실제 뼈 회전의 차이(오프셋 K)를 한 번 계산해 두고, 매 프레임 `뼈 월드 회전 = K ∘ 추적 프레임`으로 덮어쓴다(World Space, Replace). 손목 정렬(5-9)과 같은 MakeRotFromXY 방식.
  - ⚠ "편 손 대비 굽힘만 기본 자세에 더하기(Bone Space Additive)"로 바꿔 봤으나 잘 되던 왼손까지 망가져서 되돌림(2026-12-12). **왼손이 맞는 기준이다. 왼손은 건드리지 않는다.**
- 추적 관절 번호(OpenXR, `HandKeyLocations` 배열): 손가락 f(엄지0·검지1·중지2·약지3·새끼4), 마디 s(0~2) → 뼈 i = f×3+s, 관절 j = f×5 + 2 + s, 마디 방향 = 위치[j+1] - 위치[j]. 손바닥 가로축 = 위치[7] - 위치[22].

### A. BP_VRBodyComponent (`/Game/MimicPro/Blueprints/`)
1. 변수 추가(내 블루프린트 → 변수 +), 모두 배열(타입 옆 아이콘 → 배열):
   - `FingerBonesL` (Name 배열) 기본값 15개: `thumb_01_l, thumb_02_l, thumb_03_l, index_01_l, index_02_l, index_03_l, middle_01_l, middle_02_l, middle_03_l, ring_01_l, ring_02_l, ring_03_l, pinky_01_l, pinky_02_l, pinky_03_l`
   - `FingerBonesR` (Name 배열) — 위와 같고 끝만 `_r`
   - `FingerOffsetsL`, `FingerOffsetsR`, `FingerRotsL`, `FingerRotsR` (Rotator 배열, 기본값 비움)
2. 함수 `RefRelToHand` — 입력 `Bone`(Name), `Hand`(Name), 출력 `Rel`(Transform), 로컬 변수 `T`(Transform), `P`(Name)
   - 진입 → `Set T` = `GetRefPoseTransform(Skeletal Mesh, GetBoneIndex(Skeletal Mesh, Bone))` → `Set P` = `GetParentBone(Skeletal Mesh, Bone)`
   - → `WhileLoop`, Condition = `(P != Hand) AND (P != None)`
     - Loop Body → `Set T` = `Compose Transforms(A = T, B = GetRefPoseTransform(Skeletal Mesh, GetBoneIndex(Skeletal Mesh, P)))` → `Set P` = `GetParentBone(Skeletal Mesh, P)`
     - Completed → 반환 노드 `Rel` = `T`
   - 뜻: 레퍼런스 포즈에서 뼈의 "손(hand_l/r) 기준" 트랜스폼.
3. 함수 `ComputeFingerOffsets` — 입력 `Bones`(Name 배열), `Hand`, `IndexBone`, `PinkyBone`(Name), 출력 `Offsets`(Rotator 배열), 로컬 `Out`(Rotator 배열), `Yref`(Vector)
   - 진입 → `Clear(Out)` → `RefRelToHand(IndexBone, Hand)` → `RefRelToHand(PinkyBone, Hand)` → `Set Yref` = 두 결과 Break Transform의 Location 빼기(검지 - 새끼)
   - → `ForLoop` 0~14, Loop Body:
     - `isLast` = `(Index % 3) == 2`
     - `RefRelToHand(Bones[Index], Hand)` = B, `RefRelToHand(Bones[Index + SelectInt(A=-1, B=1, bPickA=isLast)], Hand)` = O
     - 방향 `D` = `O.Location - B.Location`, isLast면 `NegateVector(D)` (`SelectVector(A=Negate, B=D, bPickA=isLast)`) — 마지막 마디(_03)는 자식 뼈가 없어서 앞 마디 방향을 쓴다
     - `Add(Out, CombineRotators(A = B.Rotation, B = InvertRotator(MakeRotFromXY(X = 방향, Y = Yref))))`
   - Loop Body 끝(위 Add 다음) → `Add(Frames, MakeRotFromXY 출력)` (로컬 `Frames` Rotator 배열 추가 — 레퍼런스 프레임 저장)
   - Completed → `RefRelToHand(Bones[6](=middle_01), Hand)` → `Append Array(Target = Out, Source = Frames)` → `Add(Out, MakeRotFromXY(X = 그 결과 Location, Y = Yref))`(손 프레임) → 반환 `Offsets` = `Out`
   - 결과 배열 31개: [0~14] = K, [15~29] = 레퍼런스 프레임, [30] = 레퍼런스 손 프레임 (지금은 [0~14]만 쓴다. 손으로 만들 때 이 추가 부분을 빼면 아래 길이 검사 31을 15로)
4. 함수 `UpdateFingerRots` — 입력 `Pos`(Vector 배열), `Offsets`(Rotator 배열), 출력 `Rots`(Rotator 배열), 로컬 `Out`, `Y`(Vector)
   - 진입 → `Clear(Out)` → `Set Y` = `Pos[7] - Pos[22]` → `ForLoop` 0~14, Loop Body:
     - `j` = `(Index / 3) * 5 + (Index % 3) + 2`
     - `Add(Out, CombineRotators(A = Offsets[Index], B = MakeRotFromXY(X = Pos[j+1] - Pos[j], Y = Yuse)))`
     - **엄지 끝마디(thumb_03, Index 2)만** `Yuse`를 바꾼다: `Yuse = SelectVector(A = GetRightVector(MakeRotFromXY(X = Pos[4] - Pos[3], Y = Y)), B = Y, bPickA = (Index == 2))`. 나머지 손가락은 B(= Y) 그대로.
       - 손으로: MakeRotFromXY의 Y 핀에 연결된 `Get Y`를 빼고 `Select Vector` 출력을 꽂는다. A 쪽: `Pos` Get 4, Get 3 → 빼기 → `MakeRotFromXY`(Y = Get Y) → `Get Right Vector`(수학|벡터). bPickA: 루프 Index `==` 2.
       - 이유: 엄지를 쭉 펴면 엄지 방향이 손바닥 가로축(검지 뿌리-새끼 뿌리)과 거의 나란해져 기준축이 무너지고 끝마디가 길이 방향으로 돌아갔다. 끝마디(IP 관절)는 앞뒤로만 접히는 경첩이라 바로 아래 마디(thumb_02)의 옆축을 기준으로 쓰면 비틀림이 없다.
   - Completed → 반환 `Rots` = `Out`
5. 함수 `UpdateHandFingerTracking` (입력 없음), 로컬 `TrackedPos`(Vector 배열)
   - 진입 → `Sequence`(핀 4개)
   - then_0: Branch(`Length(FingerOffsetsL) != 31` AND `IsValid(Skeletal Mesh)` AND `GetBoneIndex(Skeletal Mesh, hand_l) != -1`) → True → `ComputeFingerOffsets(FingerBonesL, Hand=hand_l, IndexBone=index_01_l, PinkyBone=pinky_01_l)` → `Set FingerOffsetsL` (처음 한 번만 계산)
     - 손으로: 기존 AND 출력과 새 `!=` 출력을 새 `AND` 노드에 넣고 그 출력을 Branch Condition에 연결. `GetBoneIndex`의 Target = `Skeletal Mesh` 변수, Bone Name = `hand_l`; `!=`(정수) B = `-1`.
     - ⚠ 이 조건이 없으면 MimicPro가 런타임에 메시를 넣기 전(첫 프레임)에 계산돼 뼈를 못 찾고 보정값이 전부 0으로 굳는다 → 오른손 손가락이 반대로 접힘(왼손은 우연히 맞아 보임).
   - then_1: 같은 것 오른쪽 (`FingerBonesR`, hand_r, index_01_r, pinky_01_r → `FingerOffsetsR`, 조건의 Bone Name = `hand_r`)
     - **오른손만 추가**: `Set FingerOffsetsR` 다음 → `ForLoop`(First 0, Last 14) → Loop Body → `Set Array Elem`(Target = `FingerOffsetsR`, Index = 루프 Index, Item = `Make Rotator(Roll 0, Pitch 0, Yaw 180)`)
     - 이유: Manny 오른손 손가락 뼈는 왼손 뼈를 거울로 뒤집은 축이라 X축이 반대(Yaw 180° 차이). 왼손은 보정 0으로 잘 맞으므로, 오른손을 왼손의 거울로 만드는 보정값을 계산하면 15개 모두 정확히 (0, 180, 0)이다(Manny 레퍼런스 포즈로 계산, 2026-12-12).
     - 참고: `RefRelToHand`로 계산한 보정값은 런타임에 전부 0으로 나온다(원인 미해결). 왼손은 그 0이 기준이라 건드리지 않는다.
   - then_2: `GetHandTrackingState(XRSpaceType = UnrealWorldSpace, Hand = Left)` → Branch(`bValid` AND `Length(FingerOffsetsL) == 31`) → True → `Set TrackedPos` = `HandKeyLocations` → `UpdateFingerRots(Pos = TrackedPos, Offsets = FingerOffsetsL)` → `Set FingerRotsL`
     - ※ `HandKeyLocations`를 함수 입력에 바로 꽂으면 "레퍼런스 파라미터에 읽기 전용 변수를 전달할 수 없습니다" 컴파일 오류 → 로컬 변수에 한 번 담아서 넘긴다
   - then_3: 같은 것 오른쪽 (Hand = Right → `FingerRotsR`)
6. 컴파일 → 저장

### B. UE5_VRBody_AnimBP (`/Game/MimicPro/Animation/UE5Skeleton/`)
1. 변수 추가: `FingerRotsL`, `FingerRotsR` (Rotator 배열), `FingerAlphaL`, `FingerAlphaR` (Float)
2. 함수 `UpdateFingerTracking`: 진입 → `VRBodyComponent.UpdateHandFingerTracking` → `Set FingerRotsL` = `VRBodyComponent.FingerRotsL` → `Set FingerRotsR` = `VRBodyComponent.FingerRotsR` → `Set FingerAlphaL` = `SelectFloat(A = VRBodyComponent.HTBlendL, B = 0, bPickA = Length(VRBodyComponent.FingerRotsL) == 15)` → `Set FingerAlphaR` (오른쪽 같은 식)
   - Alpha를 HTBlend로 쓰므로 컨트롤러를 쥐면(HTBlend → 0) 기존 손 애니메이션으로 자연스럽게 돌아간다
3. 이벤트 그래프: `Blueprint Update Animation` 흐름 끝의 **`ComputeArmBodyCorrection` 노드 실행 출력 → `UpdateFingerTracking`** 호출 추가
4. 애님 그래프: 맨 끝 `본 트랜스폼(변경) - head` 노드와 `컴포넌트에서 로컬로` 노드 사이 연결을 끊고, 그 사이에 **`본 트랜스폼(변경)` 노드 30개**를 순서대로 이어 붙인다 (왼손 15개 → 오른손 15개, 각 손은 thumb_01, 02, 03, index_01 … pinky_03 순서 = 부모 먼저)
   - 각 노드 디테일: **Bone to Modify** = 해당 뼈, **Rotation Mode = Replace Existing**, **Rotation Space = World Space**, Translation·Scale Mode = Ignore(기본값)
   - **Rotation 핀** ← `FingerRotsL` → `Get(사본)` 인덱스 0~14 (오른손은 `FingerRotsR`)
   - **Alpha 핀** ← `FingerAlphaL` (오른손은 `FingerAlphaR`)
   - 마지막 노드 Pose → `컴포넌트에서 로컬로` → 출력 포즈
5. 컴파일 → 저장
- 확인 방법(VR Preview): 컨트롤러를 내려놓고 맨손 → 손가락을 하나씩 접었다 펴 보기, 약지만·새끼만 접기, 손가락 벌리기. 컨트롤러를 다시 쥐면 기존 손 포즈로 돌아오는지. 잡기·검지·엄지척 입력이 예전처럼 동작하는지.

## 5-13. 텔레포트 조준(포물선·도착 표시)이 L_Store에서만 안 보임 → 머티리얼 노출 보정
- 증상: B 텔레포트는 되는데 조준선·도착 원이 안 보임. MimicPro 데모 맵·L_XRTemplate에서는 잘 보임.
- 원인: L_Store(Vuena 맵 복제)의 `PostProcessVolume_0`이 **노출 수동(Manual), Exposure Compensation(노출 보정) -8**. 매장은 실제 밝기 조명이라 정상으로 보이지만, 조준 이펙트 머티리얼은 Additive·Unlit 발광이라 1/256로 어두워져 안 보인다.
  - 블루프린트 로직은 정상(측정: Visualizer 스폰·숨김 해제, 경로 점 9~20개).
- 해결(매장 밝기는 그대로, 조준 머티리얼만): `/Game/XRFramework/Materials/` 의 **`M_TeleportNoise`**(포물선·원 리본), **`M_TeleportCylinder`**(도착 원기둥) 두 개 각각:
  1. 머티리얼 더블클릭 → 그래프에서 메인 노드 **Emissive Color**에 연결된 `Lerp` 노드 확인
  2. 빈 곳 우클릭 → **`EyeAdaptationInverse`** 검색해 추가
  3. `Lerp` 출력 → `EyeAdaptationInverse`의 **Light Value** 입력, Alpha는 비워 둠(기본 1 = 노출을 전부 되돌림)
  4. `EyeAdaptationInverse` 출력 → 메인 노드 **Emissive Color** (기존 Lerp 연결은 이걸로 바뀜)
  5. 적용(Apply) → 저장
  - 노출을 되돌리는 노드라 다른 맵(정상 노출)에서도 똑같이 보인다.
- **포물선 선은 머티리얼이 따로**: `NS_TeleportTrace`는 **`/Game/XRFramework/Materials/DefaultRibbonMaterial_NoGradient`** 를 쓴다(원·원기둥은 위 두 개). 같은 방법으로:
  - Emissive Color에 연결된 `Particle Color` 노드의 **RGB** 출력 → `EyeAdaptationInverse`의 Light Value → 출력 → Emissive Color → 적용·저장
  - 어떤 머티리얼을 쓰는지 찾는 법: 나이아가라 시스템 열기 → 이미터의 렌더러(Ribbon Renderer) 선택 → 디테일의 Material

## 6. 손님 1 MetaHuman 만들기 (Handoff 3-2) — 다음 손님도 이대로
> Creator 편집·Rig 생성(Epic 로그인)은 화면 작업이라 사용자가 직접. 메뉴 이름이 다르면 실제 이름으로 고쳐 적는다.
0. **(먼저) 무료 의상 추가** — 기본 의상이 적어서 에픽 공식 무료 의상을 받는다 (2026-12-12)
   - Fab에서 받은 것(모두 Epic Games, 무료, 형식 = 메타휴먼 / 파라메트릭 의상 = Creator에서 체형에 맞춰 크기 변함):
     - MetaHuman Hoodie(후드티) https://www.fab.com/listings/fae6467c-1d14-412c-b9b0-a579f0eb1b22
     - MetaHuman Sweater(스웨터) https://www.fab.com/listings/d401d47a-204f-4fde-aaec-c230042e7f60
     - MetaHuman T Shirt Variants(티셔츠 5종) https://www.fab.com/listings/1b1009ae-4327-4c9d-9567-9314d88e7a86
     - MetaHuman Jeans(청바지) https://www.fab.com/listings/07dc895c-7402-411c-a74a-e1c47b33ac68
     - MetaHuman Cargo Pants(카고 바지) https://www.fab.com/listings/586d2fd4-9ae9-4d91-9e61-2a362008d052
   - 손으로: 에디터 상단 **Fab** 창(또는 창 → Fab) → 로그인 → 위 이름 검색 → 형식 **MetaHuman** 선택 → **프로젝트에 추가**. (MCP로 할 때: FabSignIn → InstallFabListing, assetFormat = metahuman)
   - 결과: **`/Game/Fab/MetaHuman/`** 에 `OA_<이름>`(의상 에셋, ChaosOutfitAsset)·`WI_OA_<이름>`(옷장 항목)과 하위 폴더가 생김. 용량 약 2.8GB
     - **저장소에 커밋하지 않음**(`.gitignore`에 `Content/Fab/`). 다른 PC에서 받으면 위 5개를 Fab에서 다시 설치해야 한다
   - **Creator 의상 목록에 보이게 하기**: **편집 → 프로젝트 세팅 → 플러그인 → MetaHuman Character** → **Wardrobe Paths(의상 경로)** 배열 **+** →
     - Content Directory To Monitor = **`/Game/Fab/MetaHuman`**
     - Slot Name = **`Outfits`**
     - Classes To Filter **+** → **`ChaosOutfitAsset`**
     - (엔진 기본 의상도 같은 방식: 엔진 `MetaHumanCharacter/Config/Editor.ini`의 `WardrobeSections`, Outfits 슬롯 = ChaosOutfitAsset)
     - 저장되는 곳: `Config/DefaultMetaHumanCharacter.ini`의 `+WardrobePaths=...`
   - Creator 창이 열려 있었다면 닫았다가 다시 연다 → 의상(Outfits) 목록에서 새 옷 확인
   - **손님 얼굴 시작점(동양인)**: Fab 무료 **Seo - Editable MetaHuman Character**(Groomchenko, 개인용 무료, 태그 Asian) https://www.fab.com/listings/3693be83-9054-4fd3-9b2e-0b6d5b45fe22
     - Fab 창에서 형식 **MetaHuman**, UE 5.8로 **프로젝트에 추가** → `/Game/Fab/MetaHuman/MHC_Seo`(MetaHuman Character, 약 150MB) 생김. 엔진 기본 머리·옷만 써서 `Fab` 폴더 없이도 동작
     - 무료 한국인 프리셋은 Fab에 없었음. 사진·일반 영상으로는 얼굴 생성 불가(Identity는 아이폰 Face ID 깊이 영상 또는 스테레오 카메라 필요, 또는 3D 스캔 메시 Conform)
1. **MetaHuman Character 에셋 만들기**
   - **손님 1 = Seo 복사본 (2026-12-12)**: 콘텐츠 브라우저에서 `/Game/Fab/MetaHuman/MHC_Seo` 우클릭 → **복제(Duplicate)** → `/Game/Assignment3/MetaHumans`로 옮기고 이름 `MHC_Customer1` (원본 Seo는 손님 2·3용으로 그대로 둠). 이미 빈 `MHC_Customer1`이 있으면 그 탭을 저장 안 하고 닫은 뒤 삭제하고 복제
   - (처음부터 만들 때)
   - 콘텐츠 드로어(Ctrl+Space) → `Content → Assignment3 → MetaHumans` (없으면 `Assignment3` 우클릭 → 새 폴더 → `MetaHumans`)
   - 빈 곳 우클릭 → **MetaHuman → MetaHuman Character** → 이름 `MHC_Customer1` → Enter (손님 2·3은 `MHC_Customer2`, `MHC_Customer3`)
2. **MetaHuman Creator에서 손님 모습 만들기** — `MHC_Customer1` 더블클릭. 왼쪽 카테고리를 위에서부터:
   - **Presets(프리셋)**: 마음에 드는 얼굴 선택(가장 빠름). Blend로 섞기는 선택
   - **Body(몸)**: **보통 키·보통 체형**. Convai 애니가 표준 몸 기준이라 체형 차이가 크면 8장(리타기팅)에서 다리가 늘어나거나 꼬이기 쉽다
   - **Head / Skin / Eyes / Makeup**: 자유. Skin에 텍스처 내려받기 버튼이 있으면 눌러 둔다(안 하면 저해상도)
   - **Hair & Clothing(머리·의상)**: 머리·눈썹·수염 자유. **Outfits(의상)에 6-0에서 받은 옷이 보이는지 확인** → 상의·하의 조합 선택(예: 후드티+청바지). 색은 오른쪽 디테일 패널
3. **Rig 생성(Epic 로그인 필요)** — 뼈·표정 컨트롤 생성. 없으면 움직이거나 립싱크를 못 함
   - 툴바 **Rig(자동 리그)** → 선택지가 있으면 **전체 리그(Full, 얼굴 표정 포함)** — Convai 립싱크가 표정을 쓴다
   - Epic 로그인 요청 시 로그인 → 완료까지 대기(클라우드 처리, 수 초~수 분). 실패 시 인터넷·로그인 확인 후 재시도
4. **Assembly(조립)** 탭 — 레벨에 놓을 수 있는 `BP_...` 블루프린트로 만든다
   - 파이프라인/품질: 기본값 유지(Convai 설정이 Body·Face 분리 구조 기준). VR 성능은 나중에 확인 후 낮춘다
   - 출력 폴더(Root Directory) = 기본값 **`/Game/MetaHumans`** 그대로 사용(실제 손님 1 결과). 공용 에셋이 `/Game/MetaHumans/Common`에 모이므로 손님 2·3도 같은 루트로 조립한다
   - 결과 이름은 캐릭터 내부 이름을 따른다: 손님 1(Seo 복사본) → **`/Game/MetaHumans/MHC_Seo/BP_MHC_Seo`** (+ Body·Face·Clothing·Grooms 폴더, 약 450MB + Common 약 180MB)
   - 주의: 의상 머티리얼(`Clothing/MI_WI_OA_*`)이 `/Game/Fab/...`(git 제외) 원본 머티리얼을 참조한다 → 다른 PC에선 6-0 의상을 Fab에서 먼저 다시 설치해야 옷이 제대로 보인다
   - 이름은 그대로 또는 `Customer1` → **Assemble** → 완료까지 대기(수 분)
5. **결과 확인·저장**
   - `/Game/Assignment3/MetaHumans/` 아래 **`BP_<이름>`** 생성 확인 → **모두 저장(Ctrl+Shift+S)**
   - `BP_<이름>` 열기 → 왼쪽 컴포넌트에 **Body·Face**(그 외 Hair, Outfit 등) 있는지 확인
   - **아직 레벨에 배치하지 않는다**(7 Convai 연결 → 8 뒤틀림 방지 후에)
> 메뉴 이름이 실제와 다르면 실제 이름으로 고쳐 적는다(Creator 화면은 사용자 확인 기준).

### 6-A. ⚠ 어셈블 전에 Forward Shading 끄기 (안 하면 얼굴이 가까이서 회색) (2026-12-13)
- 증상: 게임에서 손님에게 가까이 가면 얼굴만 짙은 회색(멀리선 정상), Creator 미리보기 얼굴도 회색 체크무늬
- 원인: 이 프로젝트는 VR이라 Forward Shading이 켜져 있다 → Creator 피부 머티리얼 `M_skin_unified_UI`가 "Shader is using too many SRVs (64개 초과)"로 컴파일 실패 → 얼굴 피부색 텍스처 `Face/Baked/T_Head_BC`가 **회색 체크무늬로 구워진다**(출력 로그에서 `too many SRVs` 검색으로 확인)
- **다음 손님부터 어셈블 절차**:
  1. 편집 → 프로젝트 세팅 → 엔진 → 렌더링 → Forward Renderer → **Forward Shading 체크 해제** → 재시작(셰이더 컴파일 오래 걸림, 끝날 때까지 대기)
  2. Creator에서 미리보기 얼굴이 살색인지 확인 → 어셈블
  3. 프로젝트 세팅에서 **Forward Shading 다시 체크** → 재시작
- 손님 1 복구 방법(이미 잘못 구운 경우): Forward Shading 끈 상태에서 **다른 출력 폴더** `/Game/Assignment3/MetaHumans/_Rebake`로 어셈블(기존 BP의 Convai 설정 보호) → `/Game/MetaHumans/MHC_Seo/Face/Materials/MI_Face_Skin_Baked_LOD0` 더블클릭 → 파라미터 그룹에서 **Basecolor Baked** → `_Rebake/MHC_Seo/Face/Baked/T_Head_BC`로 바꿈 → 저장 (LOD1~4 머티리얼은 LOD0를 물려받아 같이 바뀜)
  - 정리(2026-12-13 완료): `_Rebake`에서 T_Head_BC 빼고 모두 삭제 → 기존 회색 `MHC_Seo/Face/Baked/T_Head_BC` 삭제 → 새 T_Head_BC를 콘텐츠 브라우저에서 `MHC_Seo/Face/Baked`로 끌어다 **여기로 이동** → `_Rebake` 폴더 삭제 → 모두 저장. 머티리얼은 이동한 경로를 자동으로 따라감

### 6-B. 머리카락은 항상 카드로 (VR) (2026-12-13)
- 증상: 가까이 가면 머리카락이 듬성듬성해 두피가 보임(가닥 Strands 방식), 멀리선 정상(카드 Cards 방식)
- 설정: `Config/DefaultEngine.ini` 맨 끝에 추가(에디터 재시작 후 적용, 프로젝트 전체·모든 손님 적용)
  ```
  [SystemSettings]
  r.HairStrands.Strands=0
  ```
- 바로 시험할 땐 콘솔(`~`)에 `r.HairStrands.Strands 0`. VR에서는 카드가 성능도 훨씬 낫다

## 7. 몸 뒤틀림 방지 리타기팅 (Convai 몸 애니를 넣기 **전에**, 사용자 직접 — MCP 불가) (2026-12-13 손님 1 완료)
Convai 몸 애니는 예전 메타휴먼 몸 기준이라 그대로 넣으면 다리가 늘어나고 꼬인다. 프로젝트 스켈레톤의 이동값 리타기팅을 바꾼다. **스켈레톤은 손님 모두 공용이라 한 번만** 하면 된다.
1. 콘텐츠 드로어 → `/Game/MetaHumans/Common/Female/Medium/NormalWeight/Body/` → **`metahuman_base_skel`** 더블클릭 (엔진 플러그인에 같은 이름 사본이 있으니 경로가 `/Game/MetaHumans/...`인지 확인)
2. 왼쪽 스켈레톤 트리 패널 **⚙(톱니)** → **Show Retargeting Options** 체크
3. **root** 우클릭 → **Recursively Set Translation Retargeting Skeleton**
4. 트리 오른쪽 리타기팅 칸: **root = Animation**, **pelvis = AnimationScaled**
5. **Ctrl+S** 저장
   - 손님 2·3이 다른 체형(남성/다른 키·몸무게)이면 `Common/<성별>/<키>/<체중>/Body/` 아래 다른 스켈레톤이 생길 수 있다 → 그 스켈레톤에도 똑같이 한다

## 8. Convai 연결 (2026-12-13 손님 1 완료, MCP)
- 대상: `/Game/MetaHumans/MHC_Seo/BP_MHC_Seo`
- **에디터에서 손으로 하면** (BP 열기 → 왼쪽 컴포넌트 패널):
  1. **+ 추가** → `BP_ConvaiChatbotComponent` 추가(이 프로젝트에선 이름 `ConvaiChatbot`) → 디테일:
     - **Character ID** = `3c1291d0-cfe5-46f3-8394-7a37afed6ebc` (이전 프로젝트 손님 캐릭터 재사용. 손님 2·3은 convai.com에서 각자 새 캐릭터 → ID)
     - **Auto Fill Conversation Partner From Player** ✔
     - **Language Code** = `ko-KR`
  2. **+ 추가** → `ConvaiFaceSync` → **Lip Sync Mode = BS_MHA**, **Interpolation** ✔
  3. 컴포넌트 **Face** 선택 → Animation → **Anim Class = `Convai_MetaHuman_FaceAnim`**
  4. 컴포넌트 **Body** 선택 → Animation → **Anim Class = `Convai_MetaHuman_BodyAnim`**
  5. 컴파일 → 저장
- MCP로 할 때: `ConvaiSetupToolset.SetupConvaiCharacter(BP, CharacterID)` → 1~5를 한 번에(언어 제외). 언어는 `SetBlueprintPropertyAndPropagate(BP, "ConvaiChatbot", "LanguageCode", "ko-KR")`
- API 키: 프로젝트 세팅 → 플러그인 → Convai → API Key (convai.com → API Key에서 복사)
- 확인: BP 뷰포트(또는 레벨에 놓고)에서 **서 있는 Idle 자세가 정상**(다리 늘어남·꼬임 없음)이면 OK

## 9. 액션 Complain / Thank (공지 슬라이드 1~18) (2026-12-13 손님 1)
대상 `/Game/MetaHumans/MHC_Seo/BP_MHC_Seo` (Seo는 여성 → 애니도 `Anim_F_*`)
1. **슬라이드 1**: 콘텐츠 브라우저에서 `BP_MHC_Seo` 우클릭 → **Convai → Setup Convai Pawn Movement** → 부모가 Pawn으로 바뀌고 컴포넌트에 **FloatingPawnMovement** 생김 (MCP: `SetupConvaiPawnMovement`)
2. **애니 복제**(원본 보호): `/ConvAI/MetaHumans/Animations/Motion/Actions/Looser/Anim_F_Looser01`, `.../Clap/Anim_F_Clap` 우클릭 → 복제 → `/Game/Assignment3/Anims/`로 (스켈레톤 = 프로젝트 `metahuman_base_skel`, 7장 리타기팅 적용됨)
3. **슬라이드 2 (몽타주)**: `/Game/Assignment3/Anims/Anim_F_Looser01` 우클릭 → **생성(Create) → 애님 몽타주 생성(Create AnimMontage)** → 이름 **`AM_Upset`** / `Anim_F_Clap` → **`AM_Clap`** → 저장
4. **슬라이드 3~6 (액션 등록)**: BP 컴포넌트 **ConvaiChatbot** 선택 → 디테일 `action` 검색 → Convai → Actions → Environment → Actions **+** → Name / Description, Enabled ✔, Parameters 0개, Wait for Bot Speech 해제
   - `Complain`: Walk up to the clerk (the player) at the counter and complain angrily with an upset gesture. Use when the clerk is rude, makes you wait, says the item is sold out, or when the player asks you to complain.
   - `Thank`: Clap happily to thank the clerk. Use after paying, when the clerk is kind or helpful, or when the player asks you to clap.
   - (기본 액션 Move To / Move / Follow / Stop Moving 등은 그대로 둔다) (MCP: `AddConvaiAction`)
5. **슬라이드 7~9 (핸들러)**: 이벤트 그래프 우클릭 → `convai` → **Create Convai Action Handler** → Handler type **Event (on Event Graph)** → 액션 선택 → Create. Complain, Thank 각각 → `<액션>` 커스텀 이벤트 + **Handle Action Completion**(Is Successful ✔, Auto Report ✔, Should Respond Never) (MCP: `CreateConvaiActionHandler`)
6. **슬라이드 10~18 (그래프)** — 두 이벤트 모두 같은 구조:
   - 이벤트 실행선을 Handle Action Completion에서 떼고 → **AI MoveTo**(Pawn ← **Self**, Destination 0,0,0, Target Actor ← **Get Player Pawn**(Player Index 0), Acceptance Radius **100**, Stop on Overlap 해제)
   - AI MoveTo **On Success** → **Play Montage**(In Skeletal Mesh Component ← 컴포넌트 **Body** 끌어오기, Montage to Play = Complain은 **AM_Upset** / Thank는 **AM_Clap**, Play Rate 1, Starting Position 0, Section None, Should Stop All Montages ✔)
   - Play Montage **On Completed** → 원래 Handle Action Completion(성공)
   - **Handle Action Completion 하나 더**(Target ← ConvaiChatbot, **Is Successful 해제**, Auto Report ✔, Should Respond Never) ← AI MoveTo **On Fail** + Play Montage **On Interrupted** 두 흰 선 연결
   - 컴파일 → 저장
   - 배치: Complain 줄 Y=0, Thank 줄 Y=800
   - **(2026-12-13 사용자 변경) Thank는 걸어오지 않고 제자리에서 박수**: Thank 줄의 AI MoveTo·Self·Get Player Pawn 노드 삭제 → **Thank 이벤트 → Play Montage(AM_Clap)** 바로 연결. (On Completed → 성공 Handle Action Completion, On Interrupted → 실패 Handle Action Completion은 그대로.) Complain은 그대로 플레이어에게 걸어와서 함
7. **몽타주 지정** (2026-12-13 완료): 이벤트 그래프에서 Complain 줄(Y=0)의 **Play Montage** 노드 → **Montage to Play** 드롭다운 → `AM_Upset` / Thank 줄(Y=800)의 Play Montage → `AM_Clap` → 컴파일 → Ctrl+S
   - (MCP 메모) `set_pin_value`만으로는 BP가 "변경됨"으로 표시되지 않아 저장이 안 됐다 → 노드를 한 번 건드려(위치 재설정) 변경 표시 후 저장. 손으로 할 땐 해당 없음

## 10. 레벨 (Handoff 3-6) (2026-12-13 손님 1)
1. **손님 배치**: L_Store 아웃라이너에서 `BP_MHC_Seo` 선택(없으면 콘텐츠 브라우저 `/Game/MetaHumans/MHC_Seo/BP_MHC_Seo`를 뷰포트로 끌어다 놓기) → 디테일 Transform: Location **(300, -250, 20)**, Rotation Yaw **-90** (입구 자동문 X 200~400 바로 안쪽, 매장 안쪽(-Y)을 봄. Yaw 180은 왼쪽 벽을 봐서 틀림 — 앞쪽 = 액터 +X)
2. **플레이어에 Convai 플레이어 컴포넌트**: `/Game/MimicPro/Blueprints/BP_VRCharacter` 열기 → 컴포넌트 **+추가** → `BP_ConvaiPlayerComponent` → 컴파일 → 저장 (MCP: `SetupConvaiPlayer`). L_Store GameMode = VRBody_GameMode, Pawn = BP_VRCharacter(5-9)

3. **TargetPoint 8개**: 액터 배치 패널(창 → 액터 배치)에서 **Target Point**를 뷰포트로 8번 끌어다 놓고, 각각 이름(F2)과 Location을 아래처럼(Z는 모두 20, 회전 0). 아웃라이너에서 8개 선택 → 우클릭 → 폴더로 이동 → 새 폴더 `Gameplay/Spots`
   | 이름 | Location | 자리 |
   |---|---|---|
   | `Spot_Snack` | (580, -750, 20) | 왼쪽 첫 진열대(gondola X 637~723) 왼쪽 통로 — 과자·칩이 몰린 곳 |
   | `Spot_Entrance` | (300, -130, 20) | 입구 자동문(door_sliding_auto_0127, X 200~400) 안쪽 |
   | `Spot_Drink` | (1620, -1090, 20) | 오른쪽 벽 음료 냉장고(drinks_cooler X 1725, Y -942~-1245) 앞 |
   | `Spot_Counter` | (1240, -330, 20) | 계산대(Y -157~-253) 손님 쪽 앞 |
   | `Spot_Exit` | (1500, -120, 20) | 출구 문(door_sliding_auto_exit, X 1400~1600) 안쪽 |
   | `Spot_FrozenFood` | (1030, -1240, 20) | 뒷벽 냉동고(freezer_glass, Y -1312)와 가운데 냉동 아일랜드(Y -1168) 사이 |
   | `Spot_Dairy` | (555, -1240, 20) | 뒷벽 유제품 냉장(dairy_wall X 300~806) 앞 |
   | `Spot_Butcher` | (290, -1080, 20) | 왼쪽 벽 정육 카운터(deli_counter X 91~199, Y -1000~-1150) 손님 쪽 앞 |
   - 정육 카운터 뒤(X 10~91)는 직원 자리라 NavMesh가 없는 게 정상(손님이 갈 필요 없음)
   - 각 자리 반경 40cm 안에 물건 없음 확인(바닥 높이 0)
   - **도난 방지 게이트를 출구로**: `security_gate_0234` Location (230,-155,0) → **(1430, -155, 0)**, `security_gate_0235` (370,-155,0) → **(1570, -155, 0)** (Yaw -90 그대로, 출구 문 X 1400~1600 양쪽)
4. **NavMesh**: 이미 `NavMeshBounds_Store`(5-8)가 매장 전체(X 10~1790, Y -1390~-10)를 덮음 → 뷰포트에서 **P** 키로 초록 영역에 Spot 4개와 손님 자리가 들어가는지 확인
5. Ctrl+S(L_Store 저장)

6. **챗봇 Objects 8개 (사용자 직접 — 레벨에 놓인 손님에만 저장되는 값이라 MCP 불가)**: AI가 매장 안 물건 이름과 위치를 알게 하는 목록. "음료 냉장고로 가 봐" → Move To가 해당 Spot으로 걸어감
   1. L_Store 아웃라이너에서 `BP_MHC_Seo` 클릭 → 디테일 맨 위 컴포넌트 목록에서 **ConvaiChatbot** 클릭
   2. 디테일 검색창 `objects` → **Objects** 줄 끝 **+** 8번 → 각 칸 ▶ 펼침
   3. **Ref** = 드롭다운에서 Spot 선택(또는 스포이드로 뷰포트의 Spot 클릭), **Name**·**Description** 입력:
   | Ref | Name | Description |
   |---|---|---|
   | Spot_Snack | Snack Shelf | The snack shelf in the left aisle. |
   | Spot_Drink | Drink Fridge | The drink fridge with soda and water on the right wall. |
   | Spot_FrozenFood | Frozen Food | The frozen food freezers at the back of the store. |
   | Spot_Dairy | Dairy | The dairy and chilled section with milk and yogurt at the back wall. |
   | Spot_Butcher | Butcher | The butcher and deli counter with fresh meat on the left wall. |
   | Spot_Counter | Counter | The checkout counter where the clerk stands. Go here to pay or to ask about the store. |
   | Spot_Entrance | Entrance | The store entrance door. |
   | Spot_Exit | Exit | The store exit door next to the counter. Go here to leave the store. |
   4. Ctrl+S

## 11. VR 말하기 버튼 = 왼손 Y (Handoff 3-7)
헤드셋을 쓰면 T 키를 못 누르므로, **왼손 Y를 누르고 있는 동안 말하기**로 바꾼다. (A·B·스틱·그립·트리거는 이미 이동·텔레포트·잡기에 쓰임. 지금 캐릭터 입력에서 Y 클릭은 비어 있음)
1. **입력 액션 만들기**: 콘텐츠 브라우저 `/Game/Assignment3/Input` 폴더 → 우클릭 → 입력 → **입력 액션** → 이름 `IA_PushToTalk` → 열어서 **Value Type = Digital (bool)** 확인 → 저장
2. **Y 버튼 매핑**: `/Game/MimicPro/Blueprints/Input/IMC_VRBody_Character` 열기 → **Mappings** 줄 **+** → 새 칸의 액션 = `IA_PushToTalk`, 키 = **Oculus Touch (L) Y Press** (`OculusTouch_Left_Y_Click`) → 저장
   - 왜 IMC_VRBody_Character인가: 이 캐릭터는 IMC_Default를 쓰지 않는다(Guide 5장). IMC_Default의 Y는 메뉴 토글이지만 켜져 있지 않아서 충돌 없음
3. **BP_VRCharacter 이벤트 그래프** (`/Game/MimicPro/Blueprints/BP_VRCharacter`), IA_Jump 노드 아래쪽 빈 곳:
   1. 내 블루프린트 패널의 변수 **ConvaiPlayer**를 그래프로 끌어 **Get** 노드 만들기
   2. ConvaiPlayer 핀에서 끌어 **Start Talking** 노드, 한 번 더 끌어 **Stop Talking** 노드 만들기 (Start Talking의 **Chatbot** 핀은 비워 둠 — 플러그인의 T 키 처리도 비워 둔 채로 부름. 비우면 바라보는/가까운 손님에게 말함)
   3. 빈 곳 우클릭 → `IA_PushToTalk` 검색 → **Enhanced Action Events → IA_PushToTalk** 노드 추가
   4. **Started → Start Talking** 실행 핀, **Completed → Stop Talking** 실행 핀 연결
   5. 컴파일 → 저장
   - (MCP 기록) 1·2와 3-1·3-2는 MCP로 했다. 3-3 이벤트 노드는 MCP 노드 목록에 새 입력 액션이 안 떠서 사용자가 직접 놓는다
   - (주의, MCP) 이미 그래프에 있는 입력 이벤트(예: IA_Jump)를 create_node로 또 만들면 새 노드가 아니라 **기존 노드가 돌아온다**. 그걸 지우면 원래 노드가 지워진다. 2026-12-13에 이렇게 IA_Jump(Triggered → Jump)를 지웠다가 저장 전 같은 자리·같은 연결로 복구함

## 12. 물건 집기 1단계 — 플레이어 (진열 상품 → 손엔 원래 크기, 진열품은 줄어듦)
규칙(사용자 결정 2026-12-13): Snack·Drink·FrozenFood·Dairy(·Butcher) 앞의 **레벨에 원래 놓여 있던 상품 하나**를 잡을 수 있게 한다(위치·모습 그대로). 가까이 가면 상품 테두리가 은은하게 빛남(텔레포트 착지 지점 느낌). 잡으면 손에 복제품이 들리고 진열 자리에는 같은 상품이 그대로 남는다 — **손에 든 것·진열품 모두 항상 원래 크기, 몇 번이든 꺼낼 수 있음**(2026-12-13 사용자 정정: 처음에 '세 번 꺼내면 없어짐'을 진열품 축소로 잘못 이해해 만들었다가 뺌). 물건은 손에 들고 다님(최대 2개). **손에 안 쥔(바닥에 떨어진) 물건이 5개를 넘으면 가장 오래된 것부터 삭제**(처음 3개 → 사용자가 빡빡하다고 5개로), 떨어진 뒤 **30초** 안에 다시 안 잡으면 삭제.

### 12-1. 원리
- XR 템플릿 잡기: 그립을 누르면 손 주변 반경 10의 구체 트레이스(**오브젝트 타입 PhysicsBody만**)로 액터를 찾고 그 액터의 `BP_GrabComponent`에 **TryGrab**. 잡히면 **OnGrabbed**, 놓으면 **OnDropped** 신호
- 캐릭터는 그대로 두고 물건 쪽에서 처리: 진열품이 잡히는 순간 → 잡힌 물건은 손에 든 물건이 되고, 같은 자리에 같은 메시·재질·크기의 진열품을 새로 스폰 → 진열 자리는 항상 차 있음
- 냉장고·선반은 WorldStatic이라 손 트레이스에 안 걸림 → 냉장고 안 상품도 손을 넣으면 잡힘
- 빛: 메시 컴포넌트의 **Overlay Material**(메시를 한 번 더 덧그리는 재질)에 가장자리 발광 재질을 넣었다 뺐다 한다

### 12-2. 빛 재질 M_ItemGlow
콘텐츠 브라우저 `/Game/Assignment3/Items` 우클릭 → 머티리얼 → 이름 `M_ItemGlow` → 열기
- 디테일: **Blend Mode = Translucent**, **Shading Model = Unlit**
- 노드: **Fresnel**(Exponent **1.5**) → Multiply(A = **Constant3Vector (0.8, 3.0, 4.5)**, B = Fresnel) → **EyeAdaptationInverse**(Light Value 입력, Alpha 비움) → **Emissive Color** / Fresnel → Multiply(B = 0.7) → **Opacity**
- ⚠ **EyeAdaptationInverse 필수**: 이 레벨은 노출이 -8이라(5-13 텔레포트 조준과 같은 원인) 이게 없으면 빛이 거의 안 보인다(2026-12-13 사용자: "빛이 적용 안 됨"). 처음 값(Exponent 2.5, 색 0.4/1.6/2.4)은 너무 희미해서 올림
- 적용 → 저장

### 12-3. BP_ShopItem
1. `/Game/XRFramework/Blueprints/BP_Grabbable_SmallCube` 우클릭 → 복제 → `/Game/Assignment3/Items/BP_ShopItem` (루트 `StaticMesh`(PhysicsActor 프로필) + 자식 `GrabComponent`)
2. 컴포넌트:
   - **StaticMesh** → 피직스 **Simulate Physics 해제**, 머티리얼 **Element 0 덮어쓰기(MI_VRColorway) 지우기**(⚠ 안 지우면 다른 메시에서 보라색으로 나옴 — 2026-12-13 실제로 발생)
   - **GrabComponent** → **Simulate on Drop 체크**
3. 클래스 디폴트: 액터 틱 **Start with Tick Enabled 체크**, **Tick Interval 0.1**
4. 변수: `bIsDisplay`(Boolean, 인스턴스 편집 가능), `bOnFloor`(Boolean), `DropTime`(Float), `DisplayTransform`(Transform), `Remaining`(Integer — 지금은 안 씀), `FullScale`(Vector), `DisplayScale`(Vector), `bGlowOn`(Boolean)
5. 함수:
   - **GetFloorInfo** — 출력 `OnFloorOut`(Boolean), `TimeOut`(Float) ← bOnFloor, DropTime
   - **ExpireIfOnFloor** — Branch(bOnFloor) → True: DestroyActor
   - **MakeDisplay** (MCP로 다시 만들면서 이름이 `MakeDisplay_0`이 됨) — 입력 `NewMesh`(Static Mesh), `NewMaterials`(Material Interface **배열**), `NewFullScale`(Vector), `NewRemaining`(Integer), `NewScale`(Vector). 진입 → Set Static Mesh(StaticMesh 컴포넌트, NewMesh) → **For Each Loop**(NewMaterials): Loop Body → **Set Material**(StaticMesh 컴포넌트, Element Index = Array Index, Material = Array Element) / Completed → **Set Actor Scale 3D**(NewScale) → Set DisplayScale = NewScale → Set FullScale = NewFullScale → Set Remaining = NewRemaining → Set bIsDisplay = true → Set DisplayTransform = GetActorTransform
   - **HandleGrabbed** — 진입 → Clear Timer by Function Name(Self, `ExpireIfOnFloor`) → Set bOnFloor = false → Branch(bIsDisplay) → True: Set bIsDisplay = false → Set bGlowOn = false → **Set Overlay Material**(StaticMesh 컴포넌트, 비움) → **Set Actor Scale 3D**(Get FullScale) → **Spawn Actor from Class**(BP_ShopItem, Spawn Transform = Get DisplayTransform, Always Spawn, Ignore Collisions) → **MakeDisplay**(Target = 스폰 결과, NewMesh = StaticMesh 컴포넌트 Get Static Mesh, NewMaterials = StaticMesh 컴포넌트 **Get Materials**, NewFullScale = Get FullScale, NewRemaining 비움(안 씀), NewScale = **Get DisplayScale**(원래 크기 그대로))
   - **HandleDropped** — Set bOnFloor = true → Set DropTime = Get Game Time in Seconds → Set Timer by Function Name(Self, `ExpireIfOnFloor`, Time **30**) → EnforceFloorCap
   - **EnforceFloorCap** — 로컬 `FloorCount`(Integer), `OldestTime`(Float), `Oldest`(BP_ShopItem). Get All Actors Of Class(BP_ShopItem) → FloorCount = 0 → OldestTime = 1000000000 → For Each Loop: Cast To BP_ShopItem → GetFloorInfo(Target = 캐스트) → Branch(OnFloorOut) → IncrementInt(FloorCount) → Branch(TimeOut < OldestTime) → Oldest = 캐스트, OldestTime = TimeOut / Completed → Branch(FloorCount **> 5**) → DestroyActor(Target = Oldest)
6. 이벤트 그래프:
   - **BeginPlay** → Set DisplayTransform = GetActorTransform → Set FullScale = **GetActorScale3D** → Set DisplayScale = GetActorScale3D
   - GrabComponent **On Grabbed** → HandleGrabbed, **On Dropped** → HandleDropped
   - **Event Tick** → Branch(bIsDisplay) → True: **Cast To BP_VRCharacter**(Object = **Get Player Pawn**(0)) → 성공 시: near = **Min(Float)**( **Distance (Vector)**(As BP VRCharacter의 **Left Controller** → Get World Location, **Get Actor Location**), Distance (Vector)(**Right Controller** → Get World Location, Get Actor Location) ) **< 150** → Branch(near **!=** bGlowOn)
  - 처음엔 폰 액터와의 거리(< 150)를 썼는데 VR에서는 폰 위치가 실제 손·머리 위치와 달라 안 켜졌다 → **양손 중 가까운 손과의 거리**로 바꿈. 30cm는 너무 가까워야 켜져서 **150cm(1.5m)** 로 (2026-12-13 사용자 요청) → True: Set bGlowOn = near → Branch(near) → True: Set Overlay Material(StaticMesh 컴포넌트, **M_ItemGlow**) / False: Set Overlay Material(비움)
   - (Set Overlay Material 노드가 두 종류 — 대상이 **Mesh Component**인 것을 고른다. Skeletal Mesh용은 연결 안 됨)
7. 컴파일(경고 없음) → 저장

### 12-4. 레벨의 원래 상품을 BP_ShopItem으로 교체
원래 상품(StaticMeshActor)의 **위치·회전·크기·메시**를 그대로 옮긴다(상품들은 재질 덮어쓰기 없음). 방법: 원래 상품 선택 → 디테일에서 트랜스폼·Static Mesh 확인 → BP_ShopItem을 끌어 놓고 같은 트랜스폼 입력, StaticMesh 컴포넌트의 Static Mesh를 같은 것으로, **bIsDisplay 체크** → 원래 상품 삭제. 아웃라이너 폴더 `Gameplay/Items`.

| 이름 | 원래 상품(삭제됨) | 메시 | 위치 (X, Y, Z) | Yaw |
|---|---|---|---|---|
| Item_Snack | prod_chips_bag_b_2731 | SM_prod_chips_bag_b | 644, -746.15, 109.15 | 90 |
| Item_Drink | prod_can_energy_a_5340 | SM_prod_can_energy_a | 1734.8, -1085.2, 102 | 90 |
| Item_FrozenFood | (새로 놓음 — 서 있는 냉동고 `freezer_glass_3door_stocked_0255` 오른쪽 문, 가운데 칸의 Berry Ice Pops 3개 중 가운데) | **SM_prod_lolly_box_b** (Berry Ice Pops. _a는 Fruit Lollies) | 1000.5, -1328.5, 75 | 0 |
| Item_Dairy | prod_milk_carton_c_0850 | SM_prod_milk_carton_c | 536.5, -1323.57, 47 | 0 |
| Item_Butcher | (원래 상품 없음 — 새로 놓음, 정육 진열대 `serveover_200_stocked` 뒤 작업대) | SM_prod_meat_steak_a | 102, **-1260**, 90 | 90 |
- 교체 전후 경계 상자(bounds)가 4개 모두 같음을 확인 (Snack·Drink·FrozenFood·Dairy)
- **냉동(FrozenFood) 변경**(2026-12-13 사용자): 처음엔 섬형 냉동고(island_freezer)의 아이스크림 통이었는데, 서 있는 냉동고가 잘 보이고 잘 잡힌다고 해서 Berry Ice Pops로 바꿈
  - 서 있는 냉동고는 **상품이 냉동고 메시에 통째로 붙어 있어** 따로 잡을 액터가 없다 → 같은 모양의 상자(SM_prod_lolly_box_b, 17×6.5×21cm, 피벗 바닥 가운데)를 BP_ShopItem으로 **원래 상자 자리에 겹쳐** 놓음. 위치는 뷰포트에서 겹쳐 보이는지 보며 맞춤
  - 아이스크림 통은 원래대로 되돌림: StaticMeshActor `prod_icecream_tub_c_2387`, SM_prod_icecream_tub_c, 위치 (1052.98, -1145.58, 46.38)
  - 손이 유리문을 통과해도 잡힌다(잡기 트레이스는 PhysicsBody만 보고, 냉동고는 WorldStatic)
- **정육(Butcher)은 플레이 방식이 다름**(사용자 결정 2026-12-13): 정육 카운터의 고기는 카운터 메시의 일부라 잡을 수 없다. 그래서 **정육 진열대(serveover) 안쪽 뒤 작업대(높이 90cm, X 92~116)** 에 스테이크를 하나 놓았다(처음엔 옆의 deli 카운터 뒤 Y -1075에 놓았다가 사용자 지적으로 정육 쪽 Y -1260으로 옮김). 손님은 직접 못 집고, 플레이어(점원)에게 고기를 달라고 하면 → 플레이어가 카운터 안쪽(벽 X 0과 카운터 X 91 사이 통로, 북쪽 Y -1000 쪽 입구)으로 들어가서 → 집어서 손님에게 건네준다
  - 손으로 놓기: BP_ShopItem을 끌어 놓고 위치 (102, -1260, 90), 회전 Yaw 90, StaticMesh 컴포넌트의 Static Mesh = `SM_prod_meat_steak_a`(피벗이 바닥이라 Z = 작업대 높이 90), bIsDisplay 체크, 이름 `Item_Butcher`, 폴더 `Gameplay/Items`
  - **카운터 안쪽 내비메시**(텔레포트용): 통로 폭이 90cm(벽 X 0 ~ 카운터 X 90)인데, 원래 설정(Agent Radius 35, Cell Size 19)에서는 양쪽이 38cm씩 깎여 내비메시가 안 깔렸다(걸어서는 들어감). 아웃라이너에서 `RecastNavMesh-Default` 선택 → 디테일:
    - **Generation → Agent Radius = 35** (원래 값 그대로)
    - **Generation → Nav Mesh Resolution Params**: **Default**와 **High**의 **Cell Size = 10** (원래 19). Low(38)는 그대로
    - 원리: 내비메시는 벽·물체에서 Agent Radius를 셀 단위로 올림한 만큼 깎인다. 19cm 셀이면 35 → 2칸 = 38cm씩 깎여 90cm 통로가 다 없어지고, 10cm 셀이면 40cm씩 깎여 가운데 약 10cm가 남는다. 폭 80cm 이하인 진열대 윗면은 다 깎여서 안 생긴다
    - 메뉴 **빌드 → 경로 빌드(Build Paths)** → 뷰포트에서 **P** 키로 통로에 초록 영역이 있고 진열대 위에는 없는지 확인 → 저장
    - ⚠ 실패 기록(2026-12-13): ① Agent Radius 30 + Cell 10 → 통로는 깔렸지만 진열대·과일 진열대·바구니 윗면에도 생김. ② 그걸 막으려고 매장 전체 Z 25~300에 Nav Modifier Volume(NavArea_Null)을 놓았더니 **바닥 내비메시까지 전부 사라짐**(모디파이어는 에이전트 키만큼 아래쪽까지 적용됨) → 볼륨 삭제
  - 손님 1 챗봇 Objects의 Spot_Butcher Description(사용자 입력): `The butcher counter. Customers cannot reach the meat behind the counter. To buy meat, ask the clerk to bring it, then wait here for the clerk to hand it over.`
- 저장(Ctrl+S)
- (2026-12-13 1차 시도 실패 기록) 처음엔 새 위치를 추정해서 상품을 새로 놓았는데, 위치가 어긋나고 SmallCube의 재질 덮어쓰기 때문에 보라색으로 나왔다 → 지우고 이 방식으로 다시 함
- (MCP 기록) write_graph_dsl은 이 에디터에서 아무것도 만들지 않아 노드를 create_node + connect_pins로 하나씩 만들었다

## 13. 손님 흐름 — 입구 스폰 → 장보기(Pick Up) → 계산(단말기) → 건네받기 → 출구에서 소멸 (2026-12-13)
사용자 결정(2026-12-13):
- 손님은 **Entrance에서 스폰**된다. 살 목표 = 개수 **1~2개 랜덤**, 종류는 5곳(Snack·Drink·FrozenFood·Dairy·Butcher) 중 **매번 독립 랜덤**이라 같은 종류가 두 번 나올 수 있다
- 계산은 **A안**: 계산대에 놓은 카드 단말기를 플레이어 손으로 터치 → "PAYMENT REQUESTED..." → 3초 뒤 "PAYMENT COMPLETE!"
- 결제한 물건은 플레이어가 **손으로 직접 손님에게 건네준다**. 다 받으면 손님이 Exit으로 걸어가 물건과 함께 사라진다
- **(2026-12-13 VR 1차 후 사용자 변경)**
  - 결제가 끝나면 플레이어가 건네주지 않고 **손님이 계산대 위 물건을 다시 집어서** 나간다
  - **고기**: 플레이어가 정육 진열대 뒤 스테이크를 들고 **계산대 위에 놓고** 결제 → 손님이 같이 집어서 나간다(정육 앞에서 건네받기 없음)
  - 박수(Thank)는 제자리에서 (9장)
  - 손님이 **Exit Spot에 닿으면(80cm 안)** 손에 든 물건과 함께 바로 삭제(Destroy)
  - 물건이 손에서 살짝 떠 보임 → 물건 중심을 손바닥 중심(손목 hand와 가운뎃손가락 첫마디 middle_01의 가운데)에 맞춤
- 같이 한 정리: 계산대 위 상품 2개(prod_detergent_jug_a_5756, prod_bread_sliced_b_5757)와 매장 안 CineCameraActor 7개(Cam_Hero·Aisle·Checkout·Freezers·Overview·Aerial·FlyThrough) 삭제

### 13-1. 원리
- 레벨에 놓은 손님은 챗봇 **Objects**를 손으로 넣었지만, **스폰된 손님에게는 그게 없다** → Spot 8개에 태그를 달아 두고, 손님이 시작할 때 태그를 읽어 **Add Objects**로 등록한다
- 살 목록은 AI에게 **Set Context Fact**(늘 기억하는 사실)로 알려 준다. 진행 상황(다 샀다·결제됐다)은 **Add Context Event**로 알려 준다
- 진열대에서 집는 건 Convai 액션 **Pick Up**(AI가 판단) — 정육(Butcher)은 손님이 못 집고 플레이어가 건네준다
- 계산대로 가기·물건 내려놓기·나가기는 AI 판단이 아니라 **블루프린트가 순서대로** 한다(목록을 다 채우면 자동)
- 이 흐름 전체를 **액터 컴포넌트 BC_Customer** 하나에 넣었다 → 손님 2·3에도 컴포넌트만 붙이면 된다

### 13-2. Spot 태그 (레벨, 손으로 하면)
아웃라이너에서 각 Spot 액터(예: `Spot_Butcher` = TargetPoint_7) 선택 → 디테일 패널 위 검색창에 **`Tags`** 입력(또는 액터 → 고급 펼치기) → **태그(Tags)** 에 + 를 세 번 눌러 순서대로 `Spot`, 이름, 설명 입력 (손님 1 챗봇 Objects에 사용자가 넣은 값 그대로). ⚠ 설명 글은 아웃라이너 검색에 안 나온다 — 액터 이름으로 찾아서 디테일의 Tags **인덱스 2**를 고친다. 레벨에 놓았던 Seo가 없어져서 챗봇 Objects 칸은 이제 없다:

| 액터 | Tags[1] 이름 | Tags[2] 설명 |
|---|---|---|
| TargetPoint_0 | Snack Shelf | The snack shelf in the left aisle. |
| TargetPoint_1 | Drink Fridge | The drink fridge with soda and water on the right wall. |
| TargetPoint_5 | Frozen Food | The frozen food freezers at the back of the store. |
| TargetPoint_6 | Dairy | The dairy and chilled section with milk and yogurt at the back wall. |
| TargetPoint_7 | Butcher | The butcher counter. Customers cannot reach the meat behind the counter. To buy meat, ask the clerk to bring it to the checkout Counter, then pay for it there. (2026-12-13 변경 — 처음엔 '여기서 기다렸다 건네받기') |
| TargetPoint_2 | Counter | The checkout counter where the clerk stands. Go here to pay. or to ask about the store |
| TargetPoint_4 | Entrance | The store entrance door. |
| TargetPoint_3 | Exit | The store exit door next to the counter. Go here to leave the store. |

### 13-3. BP_ShopItem에 더한 것 (12-3에 이어서)
1. 변수 `Category`(Name, **인스턴스 편집 가능**). 레벨의 Item_Snack/Drink/FrozenFood/Dairy/Butcher 선택 → 디테일 Category = `Snack` / `Drink` / `FrozenFood` / `Dairy` / `Butcher`
2. **MakeDisplay_0**에 입력 `NewCategory`(Name) 추가 → 맨 끝(Set DisplayTransform 뒤)에 Set Category = NewCategory. HandleGrabbed의 MakeDisplay 호출 노드에 NewCategory = **Get Category** 연결 (⚠ 입력을 추가하면 기존 호출 노드가 깨지니 지우고 다시 놓고 연결)
3. 새 함수 **MarkHeldByCustomer**: Clear Timer by Function Name(Self, `ExpireIfOnFloor`) → Set bOnFloor false → Set bIsDisplay false → Set bGlowOn false → Set Overlay Material(StaticMesh, 비움) → Set Simulate Physics(StaticMesh, false) → Set Collision Enabled(StaticMesh, **No Collision**)
4. 새 함수 **PlaceOnCounter**(입력 NewLocation Vector, NewRotation Rotator): Detach From Actor(위치·회전·크기 모두 Keep World) → Set Actor Location And Rotation(NewLocation, NewRotation, **Teleport 체크**) → Set Simulate Physics(false) → Set Collision Enabled(**Query and Physics**) — 계산대 위에서 플레이어가 다시 잡을 수 있게
5. **HandleDropped** 맨 앞에 "손님에게 건네기" 추가(기존 노드는 오른쪽으로 밀어 둠). 로컬 변수 `Given`(Boolean):
   - 진입 → Set Given = false → Get All Actors with Tag(`Customer`) → **For Each Loop with Break**
   - Loop Body → Branch( **Distance 2D**(Get Actor Location(self), Get Actor Location(Array Element)) **< 80** ) → True: Get Component by Class(Array Element, **BC_Customer**) → **ReceiveFromPlayer**(Target = 그 컴포넌트, Item = self) → Branch(Success) → True: Set Given = true → **Break**
   - Completed → Branch(Given) → False: 원래 흐름(Set bOnFloor true → DropTime → 30초 타이머 → EnforceFloorCap)
   - 즉 **손님 몸에서 80cm 안에서 손을 놓으면** 건네기, 아니면 그냥 떨어뜨림
   - (2026-12-13) 건네기 방식을 없애서 지금은 ReceiveFromPlayer가 항상 false → 그냥 떨어뜨림과 같다(노드는 남겨 둠)
6. **ExpireIfOnFloor**(30초 뒤 삭제) 조건을 `bOnFloor` → **bOnFloor AND NOT IsPointInBox**(Get Actor Location, Box Origin **1240, -205, 125**, Box Extent **170, 70, 45**)로 바꿈 — **계산대 위에 놓은 물건(고기)은 30초가 지나도 안 없어진다**
7. 컴파일 → 저장

### 13-4. BC_Customer (액터 컴포넌트)
콘텐츠 브라우저 `/Game/Assignment3/Blueprints` 우클릭 → 블루프린트 클래스 → **Actor Component** → 이름 `BC_Customer`
1. 변수:
   - `Goal`, `Remaining`, `ToReceive`, `Categories` — Name **배열**
   - `CategoryTexts` — String 배열
   - `State` — Integer (0 장보는 중 / 1 계산대로 가는 중 / 2 결제 대기 / 3 결제됨·건네받는 중 / 4 나가는 중)
   - `ShopText` — String
   - `Held` — BP_ShopItem 오브젝트 레퍼런스 배열
   - `Body` — Skeletal Mesh Component 레퍼런스, `Chatbot` — Convai Chatbot Component 레퍼런스
2. 클래스 디폴트:
   - Categories = `Snack`, `Drink`, `FrozenFood`, `Dairy`, `Butcher`
   - CategoryTexts(같은 순서) =
     - `one bag of potato chips from the Snack Shelf`
     - `one can of energy drink from the Drink Fridge`
     - `one box of Berry Ice Pops from the Frozen Food freezer`
     - `one carton of milk from the Dairy section`
     - `one steak from the Butcher (you cannot reach the meat yourself: ask the clerk to bring the steak to the checkout counter; you pay for it there and take it after paying)` (2026-12-13 변경)
3. 함수 **GetSpot**(입력 SpotName Name → 출력 Spot Actor), 로컬 `Found`(Actor): Get All Actors with Tag(`Spot`) → For Each Loop with Break → Get Tags(Array Element) → Get(사본) 인덱스 1 **==** SpotName → Branch → Set Found = Array Element → Break / Completed → Return(Found)
4. 함수 **Init**(입력 InBody Skeletal Mesh Component, InChatbot Convai Chatbot Component), 로컬 `Objs`(Convai Object Entry 배열):
   1. Set Body = InBody → Set Chatbot = InChatbot
   2. Get All Actors with Tag(`Spot`) → For Each Loop: **Make ConvaiObjectEntry**(Ref = Array Element, Name = **To String(Name)**(Tags[1]), Description = To String(Tags[2]), Acceptance Radius **150**) → Objs에 Add / Completed → **Add Objects**(Target = Chatbot, Objects = Objs)
   3. **For Loop**(First 1, Last = **Random Integer in Range(1, 2)**) → Goal에 Add( Categories[ Random Integer in Range(**0, 4**) ] ) — 독립 시행이라 같은 게 두 번 나올 수 있음
   4. Set Remaining = Goal → For Each(Goal) → ShopText = **Append**(ShopText, CategoryTexts[ Categories.**Find**(Array Element) ], `; `)
   5. **Set Context Fact**(Target Chatbot, Key `shopping_list`, Sentence = Append(`Your shopping list for this visit: `, ShopText, ` Buy exactly these items and nothing else. To take an item from a shelf or freezer, use the Pick Up action on that place. When you have everything, you will walk to the Counter to pay.`))
   6. **Add Context Event**(Target Chatbot, Text `You just walked into the convenience store. Briefly greet the clerk, then start shopping for the items on your list.`, Should Respond **Always**)
   7. → **CheckDone** 호출 (2026-12-13 추가 — 목록이 고기뿐이면 집을 게 없으니 바로 계산대로)
5. 함수 **AcquireItem**(입력 Item BP_ShopItem), 로컬 `HandName`, `FingerName`(Name) — (2026-12-13 손바닥 맞춤으로 다시 만듦):
   1. MarkHeldByCustomer(Item) → Branch(Held 길이 == 0)
      - True: HandName = `hand_r`, FingerName = `middle_01_r` / False: HandName = `hand_l`, FingerName = `middle_01_l`
   2. **Attach Actor To Component**(Item, Parent = Body, Socket = HandName, 위치·회전 Snap to Target, 크기 Keep World)
   3. 손바닥 중심 = ( Body → **Get Socket Location**(HandName) **+** Get Socket Location(FingerName) ) **×** (0.5, 0.5, 0.5)
   4. **Add Actor World Offset**(Item, Delta = 손바닥 중심 **−** **Get Actor Bounds**(Item) → Origin, Teleport 체크) — 붙인 뒤 물건 중심을 손바닥 중심으로 옮긴다(붙은 상태라 상대 위치로 저장됨)
      - 원래는 소켓(손목 뼈 원점)에 물건 **바닥**이 붙어서 손에서 떠 보였다
   5. Held에 Add(Item) → idx = Remaining.Find(Item.Category) → Branch(idx >= 0) → Remove Index → 두 갈래 모두 **CheckDone**
6. 함수 **TryPickUp**(입력 Spot Actor → 출력 Success Boolean), 로컬 `Best`(BP_ShopItem), `BestDist`(Float):
   1. BestDist = 100000 → Get All Actors of Class(BP_ShopItem) → For Each: Branch(Get IsDisplay) → d = Distance(Spot 위치, 물건 위치) → Branch(d < BestDist) → Best = 물건, BestDist = d
   2. Completed → 실패하면 Return(false): Is Valid(Best) → Best.Category != `Butcher` → Remaining **Contains** Best.Category → Held 길이 < 2
   (2026-12-15) 성공 경로 끝: Set OK(true) → **Montage Play**(Target = Get Body → Get Anim Instance, `AM_PickUp`) → 반환 — 진열대에서 집을 때도 픽업 동작
   3. 모두 통과 → **Spawn Actor from Class**(BP_ShopItem, Transform = Body의 **Get Socket Transform**(`hand_r`), Always Spawn) → MakeDisplay_0(Target 스폰 결과, NewMesh = Best의 StaticMesh → Get Static Mesh, NewMaterials = Get Materials, NewFullScale·NewScale = Best.FullScale, NewCategory = Best.Category) → AcquireItem(스폰 결과) → Return(true)
7. 새 함수들 (2026-12-13):
   - **NeedsShelfItem** → 출력 Need(Boolean): For Each Loop with Break(Remaining) → Branch(Array Element **!=** `Butcher`) → True: 반환 노드 추가(Need **true**) / Completed → 반환(Need false). "진열대에서 집을 게 남았나"
   - **MeatNeeded** → 출력 Count(Integer), 로컬 N: N = 0 → For Each(Remaining) → Branch(== `Butcher`) → N = N + 1 / Completed → 반환(N)
   - **CounterMeat** → 출력 Items(BP_ShopItem **배열**), 로컬 Found(배열): Found Clear → Get All Actors of Class(BP_ShopItem) → For Each → Cast To BP_ShopItem → Branch( Category == `Butcher` **AND** NOT IsDisplay **AND** **IsPointInBox**(위치, Origin 1240, -205, 125, Extent 170, 70, 45) ) → Is Valid(**Get Attach Parent Actor**) → **Is Not Valid**(누가 들고 있지 않음) → Found Add / Completed → 반환(Found). "계산대 위에 놓인 고기"
   - **Vanish** (2026-12-14 다시 만듦 — **바로 지우지 않고 가게 밖으로 옮겨 숨긴다**):
     - 변수 추가 `Gone`(Boolean, 기본 false)
     - 진입 → **Abort Action Sequence**(Target = `Chatbot` 변수, Event Text 비움 — 노드 검색 `Abort Action Sequence`, Convai → Actions) → For Each(Held) DestroyActor → For Each(Placed) DestroyActor
     - 두 번째 For Each **Completed** → **Set Gone = true** → **Set Actor Hidden In Game**(Target = Get Owner, New Hidden ✔) → **Set Actor Enable Collision**(Target = Get Owner, New Actor Enable Collision 해제) → **Set Actor Location**(Target = Get Owner, New Location **1500, 450, 20** = 출구 문 밖 주차장, Teleport ✔)
       - (2026-12-14 바꿈) 처음엔 (0, 0, -5000) 지하로 보냈는데, 손님이 안 지워지고 다음 손님도 안 나왔다(아직 돌던 이동이 손님을 끌고 감 — FloatingPawnMovement 평면 제한 Z가 높이를 매장 바닥으로 되돌림). 사용자 결정: **문 밖 주차장으로 옮긴다**
     - → **Cast To Pawn**(Object = Get Owner) → **Stop Movement**(Target = As Pawn → **Get Controller**) — 돌던 AI MoveTo/이동을 멈춰 주차장에서 다시 끌려가지 않게
     - → **Print String**(In String = **Append**(`[Customer] Exit reached -> moved to parking lot: `, **To String (Vector)**(Get Actor Location(Get Owner))), **Print to Screen 해제**, Print to Log ✔) — 출력 로그에 위치가 찍힌다
     - 원래 있던 마지막 **DestroyActor(Get Owner)는 삭제** — 실제 삭제는 Event Tick이 한다(11번 맨 앞)
     - ⚠ 왜: 손님을 Vanish에서 바로 지우면 **에디터 크래시**(`UConvaiMoveToTask::StartOwnedMove` 접근 위반, 2026-12-14 두 번). 결제 후 Leave의 AI MoveTo(Exit)가 가는 중에 박수 몽타주가 끝나면 Convai가 AI가 보낸 `Move To Exit`을 시작하고, 그 이동이 우리 AI MoveTo를 취소해 **On Fail → Vanish가 Convai 함수 안에서 바로 실행**된다 → 손님·컨트롤러가 지워진 채 Convai 함수가 계속 돌다 죽는다. 옮기기만 하면 손님은 살아 있으니 안전하고, 삭제는 다음 틱(Convai 밖)에서 한다
   - 변수 추가: `Placed`(BP_ShopItem 배열 — 계산대에 내려놓은 물건), `ExitSpot`(Actor)
8. 함수 **OnPaid** (2026-12-13 다시 만듦): Set State = 3 → Add Context Event(Never, `The card payment went through. You pick your paid items back up from the checkout counter.`) → For Each(**Placed**) → AcquireItem / Completed → Placed **Clear** → CounterMeat → For Each(Items) → Branch(Remaining **Contains** `Butcher`) → AcquireItem / Completed → **Leave**
9. 함수 **IsWaitingPayment** → 출력 Waiting (2026-12-13 다시 만듦): MeatNeeded → CounterMeat → Waiting = (State == 2) **AND** (CounterMeat 길이 **>=** MeatNeeded) — 고기가 목록에 있으면 계산대 위에 고기가 올라와야 결제 가능
   - **ReceiveFromPlayer**: 지금은 진입 → 반환(Success **false**)만 (손으로 건네주기 없앰)
10. 이벤트 그래프(커스텀 이벤트 3개):
   - **GoToCounter**: Set State 1 → Add Context Event(Should Respond Never, `You now have every item…walking to the Counter to pay.`) → GetSpot(`Counter`) → Cast To Pawn(Get Owner) → **AI MoveTo**(Pawn, Target Actor = Spot, Acceptance Radius **40**)
     - On Fail → Delay 1 → GoToCounter(다시)
     - On Success → For Each(Held): 인덱스 0이면 PlaceOnCounter(**1190, -212, 108**), 아니면 (**1250, -212, 108**) → **Placed에 Add(그 물건)** / Completed → Held **Clear** → Set State 2 → Add Context Event(Always, `You put your items on the checkout counter. If your list includes meat from the Butcher, ask the clerk to bring it to the checkout counter. Then ask the clerk to ring you up on the card terminal and wait.`)
     - 처음 Add Context Event 문구도 `You have taken everything you can get from the shelves. You are walking to the Counter to pay.`로 바꿈
   - **CheckDone**: Branch(State == 0) → **NeedsShelfItem** → Branch(Need) → **False** → GoToCounter (남은 게 고기뿐이어도 계산대로)
   - (2026-12-15) **Add Context Event 중 Should Respond = Always인 것 3개**(Init 인사, GoToCounter 도착, Leave 인사) → 노드 아래 ▼ 펼쳐 **Delivery = Wait Until Conversation Is Idle**. 원래(Send Normally)는 손님이 말하는 중에 보내져 **자기 말을 끊었다**(로그 `InterruptSpeech`)
   - **Leave**: Set State 4 → Add Context Event(Always, `You picked up all of your paid items. Thank the clerk warmly and say goodbye, then leave the store through the Exit.`) → **Delay 6**(인사할 시간) → GetSpot(`Exit`) → Cast To Pawn(Get Owner) → AI MoveTo(radius **60**) → ~~성공·실패·캐스트 실패 모두 → Vanish~~
     - (2026-12-14 바꿈) **Leave에서는 Vanish를 부르지 않는다** — Exit 80cm 안에 닿았을 때 Tick만 Vanish를 부른다(Spot Exit 도착 확인 후 옮김, 사용자 결정). Vanish 노드 삭제
     - (2026-12-15) **Delay 6 → (새) Branch(Condition = `Chatbot` → Is Talking)** → True: **Delay 0.5** → 같은 Branch로 되돌림 / False: GetSpot(`Exit`) — 인사가 끝난 뒤 출구로 걸어감
     - AI MoveTo **On Fail** → Branch(**Get Gone**) → False → **Delay 1** → GetSpot(`Exit`) 실행 핀으로 되돌아가 다시 이동 (Convai의 Move To가 우리 이동을 취소해도 다시 Exit로 감). On Success·캐스트 실패는 연결 없음
11. **발바닥 바닥 붙이기(중력)** (2026-12-13 사용자: "커스토머들 무조건 중력 적용해서 발바닥 땅에 닿게"):
   - 손님은 FloatingPawnMovement라 중력이 없다 → 컴포넌트가 매 프레임 바로 아래 바닥을 찾아 발(액터 원점 = Body 루트 = 발바닥)을 거기에 놓는다
   - 클래스 디폴트 → 컴포넌트 틱 → **Component Tick → Can Ever Tick(bCanEverTick) 체크**, Start with Tick Enabled 체크
   - (2026-12-14 맨 앞에 추가 — "주차장에 있는 게 확인되면 삭제") **Event Tick** → **Branch**(Condition = **Get Gone**)
     - True → **Branch**( **Is Point in Box**(Point = Get Actor Location(Get Owner), Box Origin **925, 450, 100**, Box Extent **875, 250, 200**) ) — 주차장 영역 = 주차칸 parking_bay_0219~0225(X 50~1800, Y 200~700)
       - True → Print String(`[Customer] In parking lot -> destroyed at: ` + 위치, 화면 해제) → **DestroyActor**(Target = Get Owner)
       - False → **Do Once** → Print String(`[Customer] Hidden but NOT in parking lot, at: ` + 위치, 화면 해제) — 숨겼는데 주차장 밖이면 한 번만 로그
     - False(아직 매장 안) → **위치 로그(1초마다)**: 변수 `NextLogTime`(Float) 추가 → Branch( **Get Game Time in Seconds** **>** NextLogTime ) → True: Set NextLogTime = Game Time **+ 1** → Print String(`[Customer] pos: ` + 위치 + `  State=` + **To String (Integer)**(State), 화면 해제) → Line Trace / False: 바로 Line Trace
     - 로그 보는 법: 에디터 **창 → 출력 로그**(또는 `Saved/Logs/ConvenienceStoreGame.log`)에서 `[Customer]` 검색. State: 0 장보기 / 1 계산대로 / 2 결제 대기 / 3 결제됨 / 4 나가는 중
   - 이벤트 그래프 **Event Tick** → (위 Branch의 False) → **Line Trace For Objects**
     - Start = Get Owner → Get Actor Location **+ (0, 0, 50)** (`+` 노드, B에 0,0,50)
     - End = 같은 위치 **- (0, 0, 300)**
     - Object Types = **Make Array**([0] = **WorldStatic**) — 바닥·벽만. 진열 상품(PhysicsBody)·플레이어(Pawn)는 안 밟음
     - Ignore Self 체크(기본)
   - → Branch(Return Value) → True: **Set Actor Location**(Target = Get Owner, New Location = **Break Hit Result → Location**, **Teleport 체크**)
   - 무릎 높이(50cm)에서 쏘니까 진열대 선반 위로 올라타지 않는다
   - **천장 위로 못 가게**(2026-12-15 추가): 두 번째 Jameson이 냉동고 쪽(1005, -1310)에서 1초 만에 Z 1 → **325**(천장 윗면 Z≈320 위)로 올라가 사라짐. 그 뒤 발 붙이기 선이 Z 375에서 시작해 천장 윗면을 바닥으로 잡아 계속 거기 머묾. 그래서:
     - `+ (0,0,50)` 노드와 Line Trace **Start** 사이에 **Vector Component Min**(노드 검색 `Component Min`, 수학 → 벡터) 추가: A = `+` 결과, B = **(100000, 100000, 250)** → 결과를 Start에
     - **End**의 `-` 노드: A를 Get Actor Location 대신 **Component Min 결과**로, B = **(0, 0, 350)** (평소엔 예전과 같은 위치 −300)
     - 효과: 선 시작 높이가 최대 Z 250(천장 아래면 Z≈318보다 낮음)이라, 손님이 어떤 이유로 천장 위에 올라가도 다음 프레임에 바닥(Z 0)으로 내려온다
   - **(2026-12-15 2차) `+` 노드 B를 (0,0,50) → (0,0,20)**: 손님이 냉동고 위로 올라가는 게 재현됨(사용자 확인). 원인 = 발 위 50cm에서 아래로 쏘니 냉동고에 붙으면 50cm 이하 턱을 바닥으로 잡아 올라서고, 거기서 또 50cm 위를 찾아 **계단처럼 기어오름**(천장 Z 325도 이것). 매장 바닥은 평평하므로 올라설 수 있는 높이를 20cm로 줄임
   - **말하는 동안 멈추기**(2026-12-15, 사용자: "동작 도중에 말하면 말 먼저 다 끝나고 멈춘 동작 이어서"): Line Trace **앞에** 끼워 넣음(위치 로그 Print String과 Branch False가 들어오던 실행선을 여기로):
     1. **Set Move Block Detection**(Target = **Get AI Controller**(Controlled Actor = Get Owner), bEnable **해제**) — 멈춰 있어도 "막혔다"고 이동을 포기하지 않게
     2. **Set Max Speed**(Target = **Get Component by Class**(Get Owner, Component Class **FloatingPawnMovement**), Max Speed = **Select Float**(A **0**, B **375**, Pick A = `Chatbot` → **Is Talking**)) → Line Trace
     - 말하는 동안 속도 0(이동 명령은 살아 있음) → 말이 끝나면 375로 돌아와 하던 이동을 이어감. 손님 3명 MaxSpeed가 모두 375
   - **Exit 도착 시 삭제**(2026-12-13): Set Actor Location 다음(트레이스 실패 시 Branch False에서도) → Is Valid(ExitSpot) → Is Not Valid: GetSpot(`Exit`) → Set ExitSpot / Is Valid: Branch( **Distance 2D**(Get Owner 위치, ExitSpot 위치) **< 120** (처음 80 → 2026-12-15 Jun Ho가 출구 93cm 앞에서 멈춰 안 사라져 120) ) → **Vanish**. 어떤 이유로든(Convai Move To 포함) Exit에 닿으면 손님·든 물건이 사라진다(Destroy Actor = 메모리 해제는 엔진 가비지 컬렉션이 함)
12. 컴파일(경고 없음) → 저장

### 13-5. BP_MHC_Seo에 붙이기 (손님 2·3도 똑같이)
1. 컴포넌트 패널 + 추가 → **BC_Customer**, 이름 `Customer`
   - ⚠ (2026-12-15 발견) 붙인 `Customer` 컴포넌트 선택 → 디테일 **컴포넌트 틱 → Can Ever Tick이 체크돼 있는지** 확인. **BP_MHC_Seo만 꺼져 있었다** → Seo는 Tick(발 붙이기·출구 80cm 판정·위치 로그)이 하나도 안 돌아, 나갈 때 말을 걸어 이동이 끊기면 출구에 닿아도 사라지지 않았다. 체크 → 컴파일 → 저장
2. 클래스 디폴트:
   - 액터 → **Tags** = `Customer`
   - 폰 → **Auto Possess AI = Placed in World or Spawned** (⚠ 원래 Placed in World라 스폰된 손님이 AI 컨트롤러가 없어 못 걸었을 것)
   - AI Controller Class = AIController
   - 컴포넌트 **FloatingPawnMovement** 선택 → 디테일 → 평면 이동 제한(Planar Movement) → **Constrain to Plane 체크**, **Plane Constraint Axis Setting = Z** (2026-12-13 추가)
     - ⚠ 이게 없으면 손님이 **천장을 뚫고 올라간다**(2026-12-13 실제로 발생). FloatingPawnMovement는 중력이 없는 이동이라, 목표 지점 근처 바닥에 내비메시가 없어 진열대·냉동고 **위쪽** 내비메시로 길을 잡으면 그대로 날아 올라간다. 로그: `Convai Move To: No Convai-resolved navigation path reached destination 'Frozen Food'`
3. 이벤트 그래프 **BeginPlay**(원래 비어 있던 것) → **Delay 5**(Convai 접속 대기) → **Init**(Target = **Customer** 컴포넌트, InBody = **Body**, InChatbot = **ConvaiChatbot** 컴포넌트)
   - ⚠ 노드 검색에서 "Get Convai Chatbot"이 두 개 나온다 — **변수(컴포넌트) 쪽**을 골라야 한다. Convai_MetaHuman_FaceAnim의 것을 고르면 "Target에 연결이 있어야 합니다" 컴파일 오류(2026-12-13 실제로 겪음)
4. Convai 액션 **Pick Up** 추가(9장 Complain/Thank와 같은 방법): ConvaiChatbot 컴포넌트 → 액션 목록에 + →
   - 이름 `Pick Up`
   - 설명 `Walk to a store section and take one item from it for your shopping list. The target must be the place that sells the item: Snack Shelf, Drink Fridge, Frozen Food or Dairy. Meat at the Butcher cannot be picked up; ask the clerk to bring it instead.`
   - 파라미터 1개: 이름 `target`, 설명 `The store section to take the item from.`, 타입 **Reference**
5. 핸들러(커스텀 이벤트 **Pick Up**, 입력 ConvaiResultAction):
   - Pick Up → **AI MoveTo**(Pawn = Self, Target Actor = **Break ConvaiResultAction** → Related Object Or Character → **Break ConvaiObjectEntry** → Ref, Acceptance Radius ~~60~~ → **100**(2026-12-15, 냉동고에 너무 붙지 않게; 냉동식품 스폿은 폭 150 통로 가운데, 양쪽 냉동고까지 약 75cm))
   - On Success → **TryPickUp**(Target = Get Customer, Spot = 같은 Ref) → Branch(Success)
     - True → **Handle Action Completion**(Target ConvaiChatbot, Is Successful **true**)
     - False → Handle Action Completion(Is Successful **false**, Additional Note `Could not pick it up: the item is not on your shopping list, your hands are full, or it is meat that the clerk must hand to you.`)
   - On Fail(못 감) → 위의 실패 Handle Action Completion
6. 컴파일 → 저장

### 13-6. 카드 단말기 BP_PayTerminal
매장에 계산대용 단말기가 따로 없어서, 셀프 계산대 세트의 `SM_card_terminal_countertop`을 계산대에 놓았다.
1. 글자 재질: `/Engine/EngineMaterials/DefaultTextMaterialOpaque`를 `/Game/Assignment3/Blueprints/M_TerminalText`로 복제(콘텐츠 브라우저 설정에서 엔진 콘텐츠 표시 → 우클릭 복제 → 폴더로 이동) → 열기:
   - Shading Model = **Unlit**
   - Vertex Color → **Multiply**(B = **6**) → **EyeAdaptationInverse**(Light Value) → **Emissive Color** (Base Color·Opacity Mask 연결은 그대로)
   - ⚠ 이것도 노출 -8 문제: 기본 재질이면 글자가 거의 안 보인다(캡처로 확인함)
2. 블루프린트 클래스 → **Actor** → `/Game/Assignment3/Blueprints/BP_PayTerminal`
   - 컴포넌트: **Static Mesh** `Terminal`(메시 SM_card_terminal_countertop), **Text Render** `Screen`(Text `READY`, Horizontal Alignment **Center**, World Size **4**, 위치 (0, 0, **22**), 회전 Yaw **90**, Text Material **M_TerminalText**)
   - 변수 `Busy`(Boolean), `Target`(BC_Customer 레퍼런스)
3. 이벤트 그래프:
   - BeginPlay → **Set Actor Tick Interval**(0.1)
   - Event Tick → Branch(Busy) → False: Set Target(비움) → Get All Actors with Tag(`Customer`) → For Each Loop with Break
     - (2026-12-13) Set Target(비움) 다음에 **Set Text(`READY`)** 추가
     - Loop Body → Get Component by Class(Array Element, BC_Customer) → Is Valid → **IsWaitingPayment**(Target 컴포넌트, ⚠ 실행 핀이 있는 함수라 실행선에 끼움) → Branch(Waiting) → (2026-12-13) **Set Text(`TAP TO CHARGE`)** → **Cast To BP_VRCharacter**(Get Player Pawn) → Branch( **Min(Float)**( Distance(Left Controller → Get World Location, Terminal → Get World Location), Distance(Right Controller …, Terminal …) ) **< 20** (처음 15 → 단말기 원점이 바닥이라 화면까지 닿기 어려워 20) ) → Set Target = 컴포넌트 → **Break**
     - Completed → Is Valid(Target) → Set Busy true → **Set Text**(Screen, To Text(String) `PAYMENT REQUESTED...`) → **Delay 3** → Set Text(`PAYMENT COMPLETE!`) → **OnPaid**(Target) → Delay 3 → Set Text(`READY`) → Set Busy false
   - (Set Text의 Value 핀은 Text 타입이라 MCP로 값을 못 넣어 To Text(String) 노드를 거침. 손으로는 핀에 직접 입력해도 된다)
4. 레벨: 계산대 컨베이어 `checkout_conveyor_300_0300`(X 1090~1390, Y -252~-157, 윗면 Z 106) 오른쪽 끝 → BP_PayTerminal을 위치 (**1330, -190, 106**), Yaw **0**, 이름 `PayTerminal`, 폴더 `Gameplay`. 화면이 +Y(점원 쪽)를 봄

### 13-7. 손님 스포너 BP_CustomerSpawner
1. 블루프린트 클래스 → **Actor** → `/Game/Assignment3/Blueprints/BP_CustomerSpawner`. 변수 `Current`(Actor). 커스텀 이벤트 `SpawnNext`, `WatchCurrent`
2. 이벤트 그래프:
   - BeginPlay → Delay **3** → SpawnNext
   - **SpawnNext** → **Spawn Actor from Class**(Class **BP_MHC_Seo**, Spawn Transform = **Get Actor Transform**(스포너 자신), Collision Handling = **Try To Adjust Location, But Always Spawn**) → Set Current = 결과 → WatchCurrent
   - **WatchCurrent** → Delay **2** → Is Valid(Current) → Is Valid: WatchCurrent(다시) / Is Not Valid(손님이 나가서 사라짐): Delay **5** → SpawnNext
3. 레벨: BP_CustomerSpawner를 Spot_Entrance(TargetPoint_4) 자리 (**300, -130, 20**), Yaw **-90**(원래 Seo가 보던 방향)에 놓기, 이름 `CustomerSpawner`, 폴더 `Gameplay`
4. 레벨에 직접 놓았던 손님 `BP_MHC_Seo_C_1`은 **삭제**(이제 스포너가 만든다. 챗봇 Objects는 13-1대로 런타임 등록)
5. 저장(Ctrl+S)

### 13-8. 단말기 쓰는 법과 테스트 순서 (VR)
- **단말기 화면 글자**: `READY` = 결제 기다리는 손님 없음 / `TAP TO CHARGE` = 손님이 계산대에 물건을 내려놓고 결제 대기 중(고기가 목록에 있으면 고기도 계산대 위에 있어야 뜬다) → **아무 손(컨트롤러)이나 단말기에 20cm 안으로 갖다 대면** 끝. 버튼·그립 누를 필요 없음 → `PAYMENT REQUESTED...` → 3초 → `PAYMENT COMPLETE!`
1. 시작 3초 뒤 입구에 손님 등장 → 5초 뒤 인사(살 목록이 생김)
2. 진열 물건이면 손님이 걸어가 **Pick Up** → 손바닥에 상품(오른손 → 왼손)
3. 진열대 물건을 다 모으면(목록이 고기뿐이면 바로) 손님이 계산대로 가서 물건을 계산대 위에 내려놓음
4. 고기가 목록에 있으면: 손님이 부탁 → 플레이어가 정육 진열대 뒤 스테이크를 잡아 **계산대 위(컨베이어 쪽)에 놓기**
5. `TAP TO CHARGE`가 뜨면 손으로 단말기 터치 → 3초 뒤 결제 완료 → 손님이 계산대 위 물건(+고기)을 집어 듦 → 인사 → Exit로 걸어가 **닿는 순간 물건과 함께 사라짐** → 5초 뒤 다음 손님
6. "박수 쳐 줘" → 그 자리에서 박수

## 14. 손님 Convai 캐릭터를 한국인 여성으로 새로 + ElevenLabs 목소리 (2026-12-14)
계기: 2026-12-14 VR 테스트 중 Convai 서버가 `usage-limit-reached`를 보내고 연결을 끊음(출력 로그 `OnDataPacketReceived: Unknown server type 'usage-limit-reached'` → `Disconnected from Server`). 또 기존 캐릭터(`3c1291d0-…`)는 이전 프로젝트 것이라 자기소개가 남자 이름("Jameson")이었다 → **Seo(여성 MetaHuman)에 맞게 한국인 여성 캐릭터를 새로** 만들고, 목소리는 사용자 ElevenLabs 계정 것을 쓴다.

### 14-1. ElevenLabs 키를 Convai에 연결 (convai.com, 사용자 직접)
1. ElevenLabs(elevenlabs.io) 로그인 → 프로필 → API Keys에서 키 발급
   - ⚠ **키는 비밀**: 문서·저장소·채팅 기록에 남기지 않는다(이 가이드에도 안 적음)
2. (목소리 고르기) ElevenLabs → **Voices → Explore** → 언어 필터 **Korean** → 마음에 드는 목소리(예: `Han - Conversational`) 오른쪽 **+(Add to My Voices)** → My Voices에 들어감
3. convai.com → 왼쪽 **Workspace Settings** → **API key** 탭 → 오른쪽 **Third-Party API Keys → ElevenLabs** 에 키 입력(연필 아이콘) → **Refresh** → `Voices synced` 표시 확인
   - Convai 설명: 공개 목소리는 Convai 사용량을 먼저 쓰고, 다 떨어지면 연결한 키로 넘어간다. **동기화된 내 목소리(Private Cloned)는 항상 내 키**를 쓴다

### 14-2. 새 캐릭터 만들기 (convai.com, 사용자 직접)
1. **My Characters → Create** → 이름(한국인 여성 이름), 성별 Female
2. **Description**: 편의점에 장 보러 온 손님 성격·말투. 행동 규칙(살 목록, Pick Up, 계산대)은 게임이 Context로 알려 주니 여기엔 성격만 쓴다
3. **Core AI Settings → Voice Generation** → 목소리 칸 클릭 → **Voice library** → 위 필터 **Korean (South Korea)** → **ElevenLabs / Private Cloned** 펼치기 → `Han · Casual Standard Conversational` 선택(★ 눌러 Favorites에 고정해 두면 편함) → 표시가 `Han - Conversational`로 바뀜
4. 오른쪽 위 **Save draft** → **Release** (⚠ Draft 상태로만 두면 게임이 새 설정을 못 받을 수 있다 → 반드시 Release)
5. 캐릭터 화면 주소나 설정에서 **Character ID** 복사

**(2026-12-14 실제로 만든 값)** — 대시보드 오른쪽 위 **Create Character**
- Character's Name = `Seo Yeon`
- Core Description(영어로 적음 — LLM용):
  `Seo Yeon (서연) is a Korean woman in her mid-twenties who works at an office nearby and drops by this convenience store on her way home. She is friendly, polite and a little playful, and speaks natural, casual-polite Korean (존댓말). She is a regular customer, so she chats briefly with the clerk while shopping, but she is focused on buying what she came for. She follows the shopping list and instructions the game gives her, walks around the store to pick up items, brings them to the checkout counter, and pays by card. If the clerk is rude or slow she shows mild annoyance; if the clerk is kind she thanks them warmly. She keeps her replies short, one or two sentences, and always answers in Korean.`
- 오른쪽 위 **Create & continue** → **Character ID = `35839e38-52dc-4213-b25a-57459c89c4c2`**
- **Core AI Settings → LANGUAGES**: `+ Add language` → `Korean` 검색 → **Korean (South Korea)** 선택 → `American English` 의 × 로 삭제 (Only reply in the selected languages ✔ 그대로) → 오른쪽 위 **Save draft**(디스크 아이콘)
  - ⚠ 언어를 바꾸면 목소리가 자동으로 `Andrew Multilingual`(남성)로 바뀐다 → 3번에서 여성 목소리로 다시 지정
- ⚠ 오른쪽 미리보기 채팅·영상통화는 **Convai 사용량(Interaction)을 쓴다** → 테스트용으로 누르지 않는다
- 남은 것: 목소리(사용자가 고른 ElevenLabs 한국 여성 목소리) 지정 → Save draft → **Release**

### 14-3. 언리얼에 새 캐릭터 연결
1. `/Game/MetaHumans/MHC_Seo/BP_MHC_Seo` 열기 → 컴포넌트 **ConvaiChatbot** 선택 → 디테일 **Character ID** = 새 ID **`35839e38-52dc-4213-b25a-57459c89c4c2`** (Seo Yeon, 8장과 같은 칸. Language Code `ko-KR`는 그대로)
2. 컴파일 → 저장
   - ✅ 2026-12-14 완료(MCP: `ConvaiSetupToolset.SetBlueprintPropertyAndPropagate(BP_MHC_Seo, "ConvaiChatbot", "CharacterID", <ID>)` → 컴파일·저장까지 됨. 레벨에 미리 놓인 손님은 없어서 0개 갱신)
   - 목소리(Cindy - Friendly)는 교수님 ElevenLabs 계정 My Voices 추가를 기다리는 중 → 추가되면 Workspace Settings Refresh → 캐릭터 Voice에서 Cindy 선택 → Save draft → Release
3. 액션(Complain·Thank·Pick Up)과 Objects는 **언리얼 쪽**(컴포넌트 액션 목록·BC_Customer의 Add Objects)에서 보내므로 새 캐릭터에서 다시 만들 필요 없음

### 14-4. Convai API 키 바꾸기 (교수님 키, 사용자 직접)
- ⚠ 프로젝트 세팅 → 플러그인 → Convai의 **API Key 칸은 읽기 전용**이라 고칠 수 없다(플러그인 4.0 소스: `VisibleAnywhere`, "Managed automatically by Convai Editor UI")
1. 메인 툴바(재생 버튼 옆)의 **Convai Editor** 버튼, 또는 메뉴 **창(Window) → Convai → Open Convai Editor**
2. Convai Editor 창 위쪽 메뉴의 **Account** 탭(또는 오른쪽 위 사람 아이콘)
3. **API Key** 입력칸(눈 아이콘으로 보이기/숨기기)을 비우고 새 키 붙여 넣기 → **Enter** (Enter를 눌러야 저장·검증됨 → `Config/DefaultEngine.ini`의 `[/Script/Convai.ConvaiSettings]` `API_Key=`)
   - 이 화면에 Interaction Usage(사용량)도 보인다 → 새 키의 사용량이 0인지 확인
   - (대체 방법) 에디터를 끈 상태에서 메모장으로 `Config/DefaultEngine.ini` → `API_Key=` 뒤 값만 새 키로 바꾸고 저장
3. 에디터 재시작(이미 열린 연결은 옛 키를 씀)
4. ⚠ Character ID는 **그 키의 Convai 계정(워크스페이스) 캐릭터**여야 한다. 내 계정에서 만든 Seo Yeon(`35839e38-…`)·Jameson(`3c1291d0-…`)이 교수님 키로 안 열리면 → 교수님 워크스페이스에서 캐릭터를 다시 만들거나 공유받아 새 ID로 바꾼다(8장·14-3 칸)
5. 확인: VR Preview → 출력 로그에서 `usage-limit-reached`·`Invalid API key`·`character not found` 같은 줄이 없고 손님이 대답하면 성공
- 키는 비밀: 채팅·문서에 적지 않는다(ini는 private 저장소라 커밋 OK, CLAUDE.md)

### 14-5. 키를 저장소에 안 올리기 (2026-12-14 사용자 지시)
- Convai 플러그인은 키를 항상 `Config/DefaultEngine.ini`에 저장한다(플러그인 소스 `TryUpdateDefaultConfigFile`) → 파일째 무시할 수 없어서 **커밋할 때 값만 지우는 git 필터**를 쓴다
  1. `.gitattributes` 끝에 `Config/DefaultEngine.ini filter=stripsecrets`
  2. 터미널(프로젝트 폴더):
     - `git config filter.stripsecrets.clean "sed -E 's/^(API_Key|AuthToken)=.*/\1=/'"`
     - `git config filter.stripsecrets.smudge cat`
     - (이 설정은 PC마다 따로 → 새로 clone한 PC에서도 먼저 실행)
  3. `git add --renormalize Config/DefaultEngine.ini` → 확인: `git show :./Config/DefaultEngine.ini | grep API_Key` 가 `API_Key=` (값 없음)
  - 결과: 내 PC 파일엔 키가 남아 게임은 그대로 동작, 저장소엔 빈 값. 다른 PC에선 Convai Editor → Account에서 키를 다시 넣는다(14-4)
- `.gitignore` 끝에 `*key*` (이름에 key가 든 파일은 새로 추가되지 않음. 이미 올라간 `SM_keyboard_mouse.uasset`은 그대로 추적됨)
- ⚠ 이전 커밋 기록에는 키가 남아 있음(00b0fbd 내 키, 0647261 교수님 키) → 완전히 지우려면 기록 재작성 + 강제 push 필요. 가장 확실한 건 키 재발급

## 15. 손님 2·3 MetaHuman 준비 (2026-12-14, 진행 중)
제출 기준 손님 최소 3명 = 손님 1(Seo) + 손님 2 + 손님 3. 만드는 절차는 6장(6-A Forward Shading, 6-B 머리 카드 포함) → 7장 → 8장 → 13-5 그대로.

### 15-1. 손님 2 얼굴 시작점 받기
- Fab 무료 **【Editable】TOKYO Metahuman - Frey**(판매자 TOKYO Metahuman, 태그 Japanese·Man·Asian·Editable, 형식 MetaHuman, UE 5.7) https://www.fab.com/listings/18777d2f-a05a-4509-80ea-ad87dc555f68
- 손으로: 에디터 **Fab** 창 → 위 이름 검색 → 형식 **MetaHuman** → **프로젝트에 추가** (MCP: `FabToolset.InstallFabListing`, assetFormat = metahuman, engineVersion = UE_5.7)
- 결과: `/Game/Fab/MetaHuman/MHC_Frey` + 전용 머리 `/Game/Fab/MetaHuman/Frey/Middle_part/WI_Middle_part`(`Content/Fab/`는 git 제외 → 다른 PC에선 다시 설치)
- ⚠ 메시지 로그 → 메타휴먼에 경고가 잔뜩(같은 5줄 반복, 열 때마다 검사): 원인은 전용 머리 `WI_Middle_part` 하나
  - 빨강 "UMetaHumanGroomPipeline 또는 디폴트 파이프라인에서 파생된 파이프라인을 사용해야" → 어셈블 때 머리 빠짐/실패 가능
  - 노랑 "가이드 커브 2000개 넘어 UEFN 부적합", "groom_width 누락" → 무시
  - 증상: Creator에서 Frey가 **대머리**로 나옴(원래 머리가 안 붙음)
  - 원인(MCP로 확인): `WI_Middle_part`의 **Pipeline = None**. 엔진 기본 머리(예: `WI_Hair_L_Straight`)는 Pipeline = `DefaultGroomPipeline`
  - **해결(원래 머리 살리기)**: 콘텐츠 브라우저 `/Game/Fab/MetaHuman/Frey/Middle_part/WI_Middle_part` 더블클릭 → 디테일 **Pipeline** 드롭다운 → **DefaultGroomPipeline** 선택 → 저장 → MHC_Frey Creator를 닫았다 다시 열어 머리 확인 → 메시지 로그 지우기 후 빨간 오류가 안 나오는지 확인
  - 그래도 안 되면: Creator **Hair & Clothing → Hair**에서 기본 남자 머리로 바꿈
  - VR 주의: 이 프로젝트는 머리를 카드로만 그린다(6-B). 판매자 머리에 카드가 없으면 게임에선 머리가 안 보일 수 있음 → 어셈블 후 게임에서 확인

### 15-1b. 손님 2(Frey) 조립 결과와 블루프린트 설정 (2026-12-14 완료)
- 사용자가 Creator에서 옷·Rig·Assemble 완료 → **`/Game/MetaHumans/MHC_Frey/BP_MHC_Frey`** (약 640MB, 머리는 기본 `Hair_S_BobLayered`, 눈썹 `Eyebrows_M_Full`이 Common에 추가됨)
- **스켈레톤은 손님 1과 같은 `Common/Female/Medium/NormalWeight/Body/metahuman_base_skel`** → 7장 리타기팅 다시 할 필요 없음 (확인: Body 메시 `SKM_MHC_Frey_BodyMesh`의 Skeleton)
- BP_MHC_Frey에 손님 1과 똑같이 (MCP로 함, 손으로 하면 아래 순서):
  1. 9장 1번: 우클릭 → Convai → **Setup Convai Pawn Movement** (부모 Pawn, FloatingPawnMovement)
  2. 8장: ConvaiChatbot·ConvaiFaceSync 추가, Face/Body Anim Class, Language Code `ko-KR`. Character ID → 15-1d의 Jun Ho로 교체함
  3. ConvaiChatbot 액션 목록: 손님 1과 똑같이 **Complain / Thank / Pick Up**(설명·파라미터 9장·13-5 그대로)
  4. FloatingPawnMovement: **Constrain to Plane ✔, Axis = Z**
  5. 클래스 디폴트: Tags = `Customer`, Auto Possess AI = **Placed in World or Spawned**
  6. 컴포넌트 + 추가 → **BC_Customer**, 이름 `Customer`
  7. 이벤트 그래프: 9장 6번(Complain·Thank 핸들러), 13-5 3번(BeginPlay → Delay 5 → Init), 13-5 5번(Pick Up 핸들러)을 손님 1과 똑같이. 손으로는 **BP_MHC_Seo 이벤트 그래프에서 해당 노드들을 드래그 선택 → Ctrl+C → BP_MHC_Frey 이벤트 그래프에 Ctrl+V** 가 가장 빠름(변수 이름 Body·ConvaiChatbot·Customer가 같아서 그대로 연결됨)
  8. 컴파일(경고 없음) → 저장. MCP로 두 그래프의 노드 연결·값을 비교해 같음을 확인함
- 몽타주(AM_Upset·AM_Clap)는 여성 애니(Anim_F_*)지만 스켈레톤이 같아 그대로 재생된다

### 15-1d. 손님 2 Convai 캐릭터 Jun Ho + 성격 (2026-12-14, 사용자 계정)
- convai.com → Dashboard → **Create Character** → 이름 `Jun Ho` → Description(아래) → **Create & continue** → ID **`218413d8-2a97-4072-8652-014e6fb0f683`**
- **Core AI Settings → Language**: Add language → `Korean (South Korea)` 선택 → `American English` × 로 삭제 → 목소리가 자동으로 **Andrew Male Multilingual**(남성) → **Save draft**
  - 한국 남자 ElevenLabs 목소리는 교수님께 다음 날 요청(받으면 14-1처럼 Refresh → Voice 교체)
- 사용자 지시 성격: **Seo Yeon = 친절하고 스몰토크를 자꾸 거는**, **Jun Ho = 까칠하고 건방진**. Description(Core Description) 전체를 바꾸고 Save draft:
  - Jun Ho: "…grumpy, impatient and arrogant. He talks down to the clerk in short, blunt casual Korean (반말), acts like he is always in a hurry, sighs, makes sarcastic remarks, and complains easily when the clerk is slow, makes a mistake, or an item is sold out. He never makes small talk… only in Korean. He is rude but never uses slurs or real insults."
  - Seo Yeon: "…very warm, friendly and chatty… polite Korean (존댓말), thanks the clerk often, and keeps trying to start small talk: how the clerk's day is going, the weather, snacks she likes, whether the store is busy… only in Korean, and never gets angry easily."
- **Release는 안 해도 됨**: 버전 패널 설명 "Latest follows your draft — 버전 없이 ID만 쓰는 앱은 저장된 초안을 받는다" → Save draft만 하면 게임에 반영
- 언리얼: `BP_MHC_Frey` → ConvaiChatbot **Character ID = `218413d8-…`** (MCP SetBlueprintPropertyAndPropagate, 레벨에 놓인 Frey 1개도 같이 바뀜)

### 15-1c. 스포너가 손님을 랜덤으로 (2026-12-14)
- `BP_CustomerSpawner` 이벤트 그래프 SpawnNext의 **Spawn Actor from Class**:
  1. **Class** 핀에서 끌어 **선택(Select)** 노드 추가 → Option 0 = `BP_MHC_Seo`, Option 1 = `BP_MHC_Frey`
  2. Select의 **Index** ← **Random Integer**(Max = **2**) → 0 또는 1
  3. 컴파일 → 저장
- 손님 3을 만들면: Select 노드 **핀 추가**(Option 2 = 손님 3 BP) + Random Integer Max = **3**

### 15-2. 손님 3 = 흑인 외국인 건장한 남성 (사용자 결정 2026-12-14)
- 얼굴은 Fab에서 받지 않고 **Creator 기본 프리셋**에서 고른다
  1. 콘텐츠 드로어 → `/Game/Assignment3/MetaHumans` 빈 곳 우클릭 → **MetaHuman → MetaHuman Character** → 이름 `MHC_Customer3`
  2. 더블클릭 → **Presets**에서 흑인 남성 얼굴 선택 → **Body**: 남성, 근육형(건장)·키 큼
     - 체형이 손님 1과 다르면 `Common/Male/<키>/<체중>/Body/`에 스켈레톤이 새로 생긴다 → 7장 리타기팅을 그 스켈레톤에도 한다
  3. 머리·옷 고르기 → **Rig** → 6-A(Forward Shading 끄고 재시작) → **Assemble**(출력 `/Game/MetaHumans`) → Forward Shading 다시 켬
- Convai 캐릭터는 **기존 Jameson 그대로**: Character ID `3c1291d0-cfe5-46f3-8394-7a37afed6ebc` (손님 1이 원래 쓰던 이전 프로젝트 캐릭터, 남성 외국인 페르소나)

### 15-3. 손님 3 조립 결과와 설정 (2026-12-14 완료)
- 사용자가 15-2대로 `MHC_Customer3`(Creator 프리셋, 흑인 건장한 남성) → Rig → Assemble → **`/Game/MetaHumans/MHC_Customer3/BP_MHC_Customer3`** (머리 `Hair_S_CurlyFade`, 눈썹 `Eyebrows_M_Wide`, 수염 Beards·Mustaches가 Common에 추가)
- 스켈레톤: 이번에도 **`Common/Female/Medium/NormalWeight/Body/metahuman_base_skel`** 공용 → 리타기팅 불필요
- BP 설정은 15-1b 1~8번과 똑같이(손으로는 Seo 그래프 노드 Ctrl+C → Ctrl+V). 다른 점은 **Character ID = `3c1291d0-cfe5-46f3-8394-7a37afed6ebc`(Jameson)** 하나. 컴파일 경고 없음, Seo 그래프와 연결·값 비교 일치
- 스포너(15-1c): Select 노드 **핀 추가** → Option 2 = `BP_MHC_Customer3`, Random Integer **Max = 3** → 컴파일·저장
- 시작 맵: 사용자가 프로젝트 세팅 → 맵 & 모드 → Editor Startup Map·Game Default Map = **L_Store**로 바꿈

## 16. 교수님 키로 손님 접속 확인 (데스크톱 PIE, 2026-12-15)
1. 아웃라이너 검색창에 `MHC` 입력 → 레벨에 손님이 직접 놓여 있지 않은지 확인(있으면 Delete — 손님은 `CustomerSpawner`가 만든다)
2. 툴바 **플레이(▶)** → 기본 **선택된 뷰포트** 로 실행(헤드셋 없이 됨)
3. 약 10초 기다림(3초 뒤 스폰, 5초 뒤 Init·인사) → **창 → 출력 로그** 검색창에 `Convai`
   - 성공: `OnConnectedToServer`, `Transcription received: 안녕하세요…`, `Action: Move To | … Ref: Snack Shelf` 같은 줄
   - 실패: `usage-limit-reached`(사용량), `Invalid API key`, `character not found`(키의 계정에 캐릭터 없음 → 14-4 4번)
4. **Esc** 로 종료 (손님 대화 1회가 Convai 사용량을 쓰므로 확인만 하고 끈다)
- 결과(2026-12-15): Seo Yeon(`35839e38-…`) 접속·한국어 인사·Pick Up 액션까지 정상, 오류 없음 → **교수님 키 + 내 계정 캐릭터 OK**. Frey(Jun Ho)·Customer3(Jameson)는 스포너 랜덤이라 이번엔 안 나옴 → 사용자 테스트 때 확인

- 사용자 테스트(2026-12-15): 마이크 대화 OK(중간에 접속 불량으로 한 번 끊김), 세 손님 얼굴·머리 OK, VR 흐름 OK

### 16-1. 목소리 지정 (convai.com, 2026-12-15)
1. convai.com → 왼쪽 **My Characters** → 캐릭터 카드(**Seo Yeon**) 클릭
2. 왼쪽 **Core AI Settings** → **Voice Generation** 줄 클릭 → **Voice library** 창
3. 위 검색창에 `Cindy` → **ElevenLabs / Private Cloned** 아래 `Cindy · Casual Gyeongsang Conversational` 클릭 → Voice Generation 표시가 **Cindy - Friendly**
4. 오른쪽 위 **Save draft**(디스크 아이콘, 저장되면 회색) — Release 불필요(15-1d)
- Jun Ho도 같은 방법: 검색창에 `ElevenLabs` → 교수님 계정 한국어 목소리 19개가 나옴(남자: BK·Harry Kim·Supwayb·Joon·Seungwoo·Midnight Cave·Yu Bi) → **Harry Kim · Casual Standard Conversational** 클릭 → 표시 `Harry Kim - Conversational` → Save draft (2026-12-15 완료, 사용자 선택)

### 16-2. Jameson 성격 = 아주 친근한 동네 이웃 (convai.com, 2026-12-15)
1. convai.com → My Characters → **Jameson** → 왼쪽 **Description** → **Core Description** 칸 전체 선택(Ctrl+A) 후 아래로 교체 → 오른쪽 위 **Save draft**
   `Jameson is a big, muscular, broad-shouldered Black man in his late 30s who lives just around the corner and has been coming to this convenience store for years. He is the very friendly neighborhood guy everyone knows: cheerful, warm and easygoing, with a big laugh and a booming voice. He greets the clerk like an old friend, asks how their day is going, cracks light jokes, compliments the store, and happily chats about the neighborhood, the weather and local news while he shops. He is patient and kind even when the clerk is slow or makes a mistake, and always thanks them warmly before he leaves. He follows the shopping list and instructions the game gives him, walks around the store to pick up items, brings them to the checkout counter, and pays by card. He keeps his replies short, one or two sentences, and answers in the same language the clerk speaks to him.`
   - (원래는 이전 프로젝트의 경찰관 설정이었음)

### 16-3. 계산대에 놓은 물건이 떠 있음 → 중력으로 떨어지게 (2026-12-15)
- 원인: `BP_ShopItem` 함수 **PlaceOnCounter**가 (1190/1250, -212, **108**)에 놓고 Simulate Physics를 **끈 채** 고정 → 계산대 표면보다 위에 떠 있었다
- 고친 것(`/Game/Assignment3/Items/BP_ShopItem` → 함수 **PlaceOnCounter**):
  1. 순서를 **Detach From Actor → Set Actor Location And Rotation → Set Collision Enabled(Query and Physics) → Set Simulate Physics** 로 바꿈 (Set Simulate Physics 노드를 맨 뒤로: 실행선 떼고 다시 연결)
  2. Set Simulate Physics의 **Simulate 체크(true)**
  - 콜리전을 먼저 켜야 물리가 켜진다(콜리전 없는 상태에서 Simulate를 켜면 무시됨)
  3. 컴파일 → 저장
- 결제 후 손님이 다시 집을 때는 AcquireItem → MarkHeldByCustomer가 물리·콜리전을 다시 끄므로 그대로 손에 붙는다

### 16-4. 픽업 모션 = 영상으로 만든 나만의 모션 (MetaHuman Animator 몸 추적, 2026-12-15 시작)
- 최종 과제 "나만의 모션 캡처 기반 애니메이션" 항목. 직접 촬영 대신 **영상 파일**을 엔진 안에서 몸 애니로 바꾼다(외부 서비스 안 씀)
- 쓰는 엔진 플러그인: **MetaHuman Body Tracker**(설명: 한 대의 카메라로 찍은 영상을 MetaHuman Animator에서 몸 애니메이션으로 바꿈), **MetaHuman Live Link**. 둘 다 꺼져 있었음 (MetaHuman·MetaHumanCoreTech·IKRig 의존은 이미 켜짐)
1. 메뉴 **편집 → 플러그인** → 검색 `MetaHuman Body Tracker` 체크, `MetaHuman Live Link` 체크 → **지금 재시작**
   - (결과) `ConvenienceStoreGame.uproject`의 Plugins에 `MetaHumanBodyTracker`, `MetaHumanLiveLink` 추가됨
2. 영상: `C:/Users/user/Downloads/pickup_video.mp4` (스톡 영상 — 여자가 진열 냉장고로 숙여 고기를 집고 일어남, 3.9초, 세로 1080×1920, 30fps)
3. 영상 → PNG 시퀀스 (MetaHuman Animator는 mp4를 직접 안 읽고 **이미지 시퀀스**를 읽는다)
   - 터미널: `ffmpeg -i pickup_video.mp4 -start_number 0 Footage/pickup/pickup_%04d.png` → 프로젝트 폴더 `Footage/pickup/`에 115장
   - `Footage/`는 `.gitignore`에 추가(스톡 영상이라 저장소에 안 올림 — 다른 PC에선 다시 풀어야 함)
4. 에셋 3개 만들기 — 콘텐츠 브라우저 `/Game/Assignment3/Anims/PickUp` 폴더 빈 곳 우클릭:
   1. **미디어 → Img Media Source** → 이름 `IMS_PickUp` → 열어서 **Sequence Path** = `{project_dir}/Footage/pickup`, **Frame Rate Override** = 30 / 1
   2. **MetaHuman Animator → Capture Data (Footage)** → 이름 `FCD_PickUp` → 열어서 **Image Sequences** + → `IMS_PickUp`
   3. **MetaHuman Animator → MetaHuman Performance** → 이름 `MHP_PickUp` → 디테일 **Input Type = Monocular Footage**, **Footage Capture Data = FCD_PickUp**, **Body Tracking ✔**
   - (2026-12-15) 에셋 3개는 사용자가 만들고 값은 MCP(set_properties)로 넣고 저장. FCD_PickUp Metadata Frame Rate = 30, Device Class = Unspecified(로그 경고 'assuming iPhone 13'은 무시)
5. `MHP_PickUp` 열기 → 툴바 **프로세스** → 왼쪽 이미지 리뷰에 영상, 오른쪽 A|B 뷰포트에 보라색 뼈대가 따라 움직이면 성공 (사용자 확인 2026-12-15)
6. 툴바 **애니메이션 익스포트** → 창에서:
   - Export Face **해제**(얼굴은 Convai 립싱크), Export Body ✔
   - Export Skeleton = **Existing Skeleton**
   - Target Skeleton or Skeletal Mesh = **`/Game/MetaHumans/MHC_Seo/Body/SKM_MHC_Customer1_BodyMesh`** — ⚠ 몸 애니는 **스켈레탈 메시만** 고를 수 있다(스켈레톤은 목록에서 빠짐, 엔진 소스 ShouldFilterTargetAsset). 스켈레톤이 손님 3명 공용이라 셋 다 재생됨
   - **Body Retargeter = `/MetaHumanBodyTracker/RTG_MH_IKRig`** (선택창 톱니 → 플러그인 콘텐츠 표시) — ⚠ 비우면 로그 `Body retargeter failed to initialize` + 애니가 **키 0개(빈 애니)**로 나온다
   - Unsolved Frame Behavior 기본(Hold Last Frame), 이름 `A_PickUp`, 위치 `/Game/Assignment3/Anims/PickUp`
   - 결과: `A_PickUp` 3.8초, 115키, 스켈레톤 `metahuman_base_skel`
   - (2026-12-15) 계산대에서 집을 때 **반대 방향**을 봄(사용자) → `A_PickUp` 열기 → 에셋 디테일 **루트 모션 → Force Root Lock 체크**(Root Motion Root Lock = Ref Pose 그대로) → 저장. 영상 속 사람이 카메라를 마주 봐서 루트가 180° 돌아간 것으로 추정 — 게임에서 확인 필요
   - ⚠ 애니 창에서 몸이 투명하고 손·발만 보이는 건 정상(메타휴먼 몸 메시는 옷 밑 피부를 숨김, 옷은 의상 에셋이라 미리보기에 안 붙음) → 몸 움직임은 게임에서 확인. 프리뷰 메시를 바꿔 저장하지 말 것(바꿨으면 닫을 때 저장 안 함)
7. 몽타주: `A_PickUp` 우클릭 → **생성 → 애님 몽타주 생성** → `AM_PickUp` (슬롯 DefaultSlot 그대로)
8. **결제 후 집기 동작 연결** (2026-12-15):
   - `BC_Customer`에 새 함수 **BeginPickUp**: 진입 → **Set State = 3**(결제됨 — 바로 바꿔 단말기가 다시 결제를 받지 않게) → **Montage Play**(Target = **Get Body → Get Anim Instance**, Montage to Play = `AM_PickUp`, 나머지 기본) → **Set Timer by Function Name**(Object 비움 = 자기, Function Name `OnPaid`, Time **1.5**, Looping 해제)
     - 함수 안에서는 Delay를 못 써서 타이머로 1.5초 뒤 기존 `OnPaid`(계산대 물건·고기 집기 → Leave)를 부른다 → 손이 내려간 즈음 물건이 손에 붙음
   - `BP_PayTerminal` 이벤트 그래프: 결제 완료 쪽의 **OnPaid** 호출 노드를 지우고 같은 자리에 **BeginPickUp**(Target = 같은 Customer 변수) → 실행선 앞뒤 그대로 연결
   - 두 BP 컴파일(경고 없음) → 저장
   - 확인할 것(게임): 집는 동작이 자연스러운지, 1.5초에 손이 계산대에 닿는지(아니면 Time 조정), 동작 끝나고 걷기로 잘 돌아가는지

## 17~ (다음 작업 — 진행되면 여기에 이어서 기록)
- VR 실행·테스트 결과 반영

### 16-5. 손님별 서비스 평가 기준 + 인사 받아야 움직이기 (2026-12-15)
사용자 결정: 손님마다 평가 기준이 다르다. 모든 손님은 입장 인사 후 **점원이 인사를 받아 줘야** 장보기를 시작한다. 평가는 나갈 때의 행동으로 드러난다 — **Thank**(박수), **Complain**(화내기), 아무 행동 없음.

### 게임 쪽 (BC_Customer, 손님 3명 공통)
1. 함수 **Init**의 Add Context Event Text를 아래로 바꿈(Delivery = Wait Until Conversation Is Idle 그대로):
   `You just walked into the convenience store. Greet the clerk, then stand still and wait. Do NOT use Move To or Pick Up yet. Only after the clerk greets you back (says hello or welcome) may you start shopping for the items on your list. If the clerk ignores you, greet again or wait.`
2. 이벤트 그래프 **Leave**의 Add Context Event Text를 아래로 바꿈(원래는 "Thank the clerk warmly"로 고정이라 모두 박수만 쳤음):
   `You picked up all of your paid items. Now judge the clerk's service by YOUR OWN service standards from your character description: if you are satisfied use the Thank action, if you are not satisfied use the Complain action, or do neither if your standards say so. Say goodbye in your own style, then leave the store through the Exit.`
3. 컴파일 → 저장

### Convai 대시보드 (convai.com → 캐릭터 → Description → Core Description 교체 → Save draft)
- **Seo Yeon**: 기존 설명 + 스몰토크를 좋아함. 점원이 대화를 받아 주면 더 신나서 말이 많아지고, 친절한 말투면 더 좋아함. **점원이 정말 무례하지(욕·모욕·조롱) 않는 한 Thank(박수)**, 정말 무례할 때만 Complain
- **Jun Ho**: 기존 설명(까칠·반말·바쁨) + 스몰토크를 싫어해서 말을 걸수록 더 짜증. 필요한 것만 빠르고 정확하게 처리해 주길 원함. **기본은 Complain**, 정말 빠르고 군더더기 없을 때만 **아무 행동 없이** 나감(이게 최고 평가), **Thank는 절대 안 씀**
- **Jameson**: 한국에 처음 놀러 온 쾌활한 미국인 관광객(외모 설명은 그대로). 편의점 이용법을 몰라 어디 있는지·그냥 집어도 되는지·어디서 어떻게 계산하는지·단말기 사용법을 계속 묻고, **들은 대답대로 한 단계씩 행동**. 안녕하세요·감사합니다 같은 한국어를 섞음. 친절히 설명해 주면 Thank, 무례하거나 안 도와주면 Complain. 영어로 답하되 점원이 한국어로 말하면 쉬운 한국어+영어
- 세 캐릭터 모두 Save draft 후 새로고침해서 저장 확인(Release 안 해도 게임에 반영됨)

### 16-6. 테스트 후 수정 (2026-12-15)
1. **블루프린트 런타임 오류 "Chatbot … None에 액세스"(533회)** — 16-4의 '말하는 동안 멈춤'(Set MaxSpeed)이 Chatbot 변수가 아직 비어 있는 손님(Init 전)에서도 돌아서 났다.
   - BC_Customer 이벤트 그래프 Tick: Print String(위치 로그) 출력과 Branch(발 붙이기 조건) False 출력 → **Is Valid**(Input Object = **Chatbot** 변수) 로 먼저 받음
   - Is Valid → 원래 이어지던 **Set Move Block Detection** → Set MaxSpeed → Line Trace
   - Is Not Valid → 바로 **Line Trace By Channel**(발 붙이기)
2. **마지막 Jun Ho가 안 사라짐** — 로그: State 4(나가는 중)로 (1412, −90)에서 멈춤, Exit 스폿은 (1500, −120) → 거리 93cm인데 판정은 80cm. Tick의 **Distance 2D < 80 → 120** 으로 바꿈(13-4 참고)
3. **계산대에서 반대로 서서 물건 두기·집기** — 손님 회전은 마지막으로 걸어온 방향 그대로라 계산대에 등을 지고 서는 경우가 있었다.
   - 이벤트 그래프 GoToCounter의 **AI MoveTo(계산대) On Success** → 새 노드 **Set Actor Rotation**(Target = **Get Owner**, New Rotation = **X 0, Y 90, Z 0**(Yaw 90 = +Y 쪽, 계산대 상판이 손님 자리에서 +Y로 약 47cm), Teleport Physics 체크 안 함) → 원래 이어지던 **For Each Loop**(물건 계산대에 놓기)
   - 결제 후 집는 모션도 같은 자리에서 하므로 함께 바로잡힌다
4. 컴파일 → 저장

### 16-7. 집기 모션 방향 180°·진열대에서 모션 후 물건 집기·"비켜 달라" 없애기 (2026-12-15)
**A. 집기 모션이 반대 방향** — 16-6 후 계산대에서 물건 놓기는 맞는데 집는 모션만 반대 → 애니메이션 자체가 180° 돌아가 있음(영상 속 사람이 카메라를 봄). Root Lock으론 안 고쳐짐(회전이 pelvis에 있음). 모션이 재생되는 동안 **몸 메시(Body)를 Yaw 180° 돌렸다가** 끝나면 되돌린다(애니메이션을 돌린 것과 같은 결과).
1. AM_PickUp 열기 → 디테일 **Blend Option → Blend In → Blend Time = 0**, **Blend Out → Blend Time = 0** (블렌드 동안 몸이 빙글 도는 게 보이지 않게) → 저장
2. BC_Customer → 변수 추가 **bPickFlipped**(Boolean)
3. 함수 **PlayPickUp** 추가: Entry → Branch(Condition = **bPickFlipped**)
   - False → **Add Relative Rotation**(Target = **Body**, Delta Rotation = **X 0, Y 0, Z 180**) → **Set bPickFlipped = 체크** → 아래 Montage Play로
   - True → 바로 Montage Play로
   - **Montage Play**(In Anim Instance = Body → Get Anim Instance, Montage to Play = **AM_PickUp**) → **Set Timer by Function Name**(Function Name `ShowHeldItems`, Time **1.5**) → **Set Timer by Function Name**(Function Name `EndPickUp`, Time **3.8** = AM_PickUp 길이)
4. 함수 **EndPickUp**: Entry → Branch(bPickFlipped) → True: Add Relative Rotation(Target Body, Delta Rotation **Z −180**) → Set bPickFlipped = 체크 해제
5. 함수 **ShowHeldItems**: Entry → For Each Loop(Array = **Held**) → Loop Body: **Set Actor Hidden In Game**(Target = Array Element, New Hidden = 체크 해제)
6. **BeginPickUp**: Set State(3) 다음의 Get Anim Instance·Montage Play 삭제 → 그 자리에 **PlayPickUp** 호출 → 원래의 Set Timer(OnPaid, 1.5)
7. 이벤트 그래프 Tick의 '말하는 동안 멈춤' **Select Float의 Pick A** 앞에 **OR Boolean** 끼움: A = Is Talking, B = **bPickFlipped** → 집는 3.8초 동안도 멈춤(몸을 돌린 채 걸으면 뒷걸음질처럼 보이므로)

**B. 진열대에서 모션 후에 물건이 손에** — 원래 TryPickUp은 물건을 손에 붙이고(AcquireItem) 동시에 모션을 시작해서 모션 전에 이미 들고 있었다.
- **TryPickUp**: Set OK(true) 다음의 Get Anim Instance·Montage Play 삭제 → **Set Actor Hidden In Game**(Target = Spawn Actor BP_ShopItem의 **Return Value**, New Hidden = **체크**) → **PlayPickUp** → Return Node
- 손에 붙인 물건을 숨겨 두었다가 1.5초 뒤(손이 물건에 닿는 순간, 계산대 OnPaid와 같은 타이밍) **ShowHeldItems**가 보이게 한다

**C. 막지도 않았는데 "비켜 달라"** — 로그: NPC가 스스로 `Move To Counter`/`Move To Exit`를 쓰는데, 게임(GoToCounter·Leave의 AI MoveTo)이 같은 손님을 데려가며 그 이동을 덮어씀 → Convai가 "You could not get to Counter right now"를 NPC에게 보냄 → NPC가 길이 막혔다고 말함. 계산대·출구는 게임이 자동으로 데려가므로 NPC가 Move To를 쓰지 않게 문구를 바꿈:
- Init의 쇼핑 목록 Append **C** 입력: ` Buy exactly these items and nothing else. To take an item from a shelf or freezer, use the Pick Up action on that place. When you have everything, the game walks you to the Counter automatically - never use Move To for the Counter or the Exit yourself. Nobody is blocking your way, so never ask anyone to move aside.`
- 이벤트 그래프 "선반 다 돌았음" Add Context Event Text: `You have taken everything you can get from the shelves. You are now walking to the Counter automatically - do not use Move To. Your way is clear.`
- Leave Add Context Event Text 끝부분을 `... Say goodbye in your own style. You will walk out through the Exit automatically - do not use Move To. Your way is clear; nobody is blocking you.` 로
- 컴파일 → 저장

### 16-8. 몸 돌리기 취소 → 애니메이션을 다시 만들기로, 진열대에서 물건 쪽 보기 (2026-12-15)
테스트 결과: '비켜' 없어짐, 물건이 손에 나타나는 때(1.5초) 괜찮음. 그런데 16-7 A(Body 180° 회전)는 **얼굴(Face)이 같이 돌지 않아** 몸과 얼굴이 반대가 됨 → 취소하고 **사용자가 A_PickUp을 바른 방향으로 다시 만든다**.
1. PlayPickUp: **Add Relative Rotation 삭제** → Branch의 False를 바로 Set bPickFlipped(체크)에 연결. (bPickFlipped는 이제 '집는 중' 표시 — Tick에서 이동 멈춤, 3.8초 뒤 EndPickUp이 해제)
2. EndPickUp: Add Relative Rotation과 Get Body 삭제 → Branch True → 바로 Set bPickFlipped(체크 해제)
3. AM_PickUp 블렌드 인·아웃을 다시 **0.25**로
4. **진열대에서 물건 쪽 보기** — TryPickUp: Set Actor Hidden In Game 다음, PlayPickUp 앞에 **Set Actor Rotation** 끼움
   - Target = **Get Owner**
   - New Rotation = **Make Rotator**(Yaw만) ← **Break Rotator**의 Yaw ← **Find Look at Rotation**(Start = Get Owner → Get Actor Location, Target = **Best** → Get Actor Location)
   - (Pitch·Roll은 0 → 손님이 기울지 않음)
5. 컴파일 → 저장

### 16-9. A_PickUp 방향을 에디터에서 180° 돌리기 (2026-12-15, 사용자 작업)
영상 속 사람이 카메라를 봐서 집기 모션이 반대 방향이었다. 애니메이션 안의 **root 본**을 돌리면 골반→척추→목→머리가 통째로 돌아 몸통·목 각도가 유지되고, 얼굴(Face 애님 BP가 몸 본 자세를 복사)도 맞는다. (Body **컴포넌트**를 돌리면 Face 컴포넌트가 안 돌아 얼굴만 반대가 된다 — 16-8)
1. 콘텐츠 브라우저 `Content/Assignment3/Anims/PickUp/A_PickUp` 더블클릭
2. Asset Details → **Root Motion → Force Root Lock 체크 해제** (켜 두면 root가 기본 자세로 고정돼 회전이 무시됨)
3. 스켈레톤 트리에서 **root** 선택(pelvis 아님 — pelvis는 프레임마다 각도가 달라 축이 틀어짐)
4. 뷰포트 회전 기즈모를 **월드 좌표**로 두고 **Z축 150°** 회전 (처음 180° → 너무 많이 돌아 보여 150°로. 같은 프레임에서 −30° 돌리고 Key를 다시 눌러 덮어씀 — 키는 1개만)
5. 툴바 **Key** 클릭 → 타임라인 Curves에 root 트랜스폼 커브가 생김(키 1개 = 전체 구간에 같은 회전)
6. UE5에는 예전 'Apply' 버튼이 없다 — 커브가 재생 시 자동 적용. ▶ 미리보기로 처음~끝 몸·얼굴이 같은 쪽을 보는지 확인 → **저장**

## 17. Windows 패키징 v1 (PC VR, 2026-12-15)
Quest 단독 앱(APK) 대신 **Windows 빌드 → 노트북 + Quest Link/Air Link**로 실행 (이유: Android SDK 미설치, 메타휴먼 3명은 Quest 칩에서 무거움, 지금까지 Link로 테스트함).

### 17-1. 빌드 PC 준비 (한 번만)
- 플러그인(Convai·MetaHuman 등)이 켜진 프로젝트는 블루프린트 전용이어도 패키징할 때 **C++ 컴파일**이 필요하다 → Visual Studio 2022에 C++ 도구가 있어야 함
- Visual Studio Installer → VS 2022 **수정** → 워크로드 **C++를 사용한 데스크톱 개발** + **C++를 사용한 게임 개발** 체크 → 수정 (MSVC 14.44 + Windows SDK 10.0.26100 설치됨)
  - 명령으로 하면 **관리자 PowerShell**에서: `& "C:\Program Files (x86)\Microsoft Visual Studio\Installer\setup.exe" modify --installPath "C:\Program Files\Microsoft Visual Studio\2022\Community" --add Microsoft.VisualStudio.Workload.NativeDesktop --add Microsoft.VisualStudio.Workload.NativeGame --includeRecommended --passive` (일반 PowerShell이면 Exit Code 5007로 바로 끝남)

### 17-2. 패키징
- ⚠ **언리얼 에디터를 완전히 닫고** 한다(켜져 있으면 Live Coding 때문에 `Unable to build while Live Coding is active`로 실패)
- 에디터에서 손으로 하면: 플랫폼 → Windows → 빌드 구성 **Development** → **프로젝트 패키지** → 폴더 `Builds/v1` (단, 에디터가 켜져 있으면 위 오류가 날 수 있어 명령 방식 권장)
- 명령(Git Bash, 프로젝트 폴더에서):
  `"C:/Program Files/Epic Games/UE_5.8/Engine/Build/BatchFiles/RunUAT.bat" BuildCookRun -project="<프로젝트 경로>/ConvenienceStoreGame.uproject" -noP4 -platform=Win64 -clientconfig=Development -build -cook -stage -pak -prereqs -archive -archivedirectory="<프로젝트 경로>/Builds/v1" -utf8output`
- 결과: `Builds/v1/Windows/` (3.7GB, 쿡 2,201패키지, 오류 0). `ConvenienceStoreGame.exe`가 실행 파일
- 실행 준비 파일은 빌드에 자동으로 안 들어가서 엔진의 `Engine/Extras/Redist/en-us/vc_redist.x64.exe`, `GameInputRedist.msi`를 `Builds/v1/Windows/_Prerequisites/`에 복사해 둠
- `Builds/`, `Packaged/`는 `.gitignore` — **빌드 안에 Convai API 키(교수님 키)가 들어 있으므로 공개된 곳에 올리지 않는다**

### 17-3. 노트북에서 실행 (ASUS TUF 15, RTX 4060 Laptop 8GB, RAM 32GB — 사양 충분)
1. `Builds/v1/Windows` 폴더 통째로 노트북에 복사(USB 등)
2. `_Prerequisites/vc_redist.x64.exe` 한 번 실행(이미 있으면 '이미 설치됨'), 필요하면 `GameInputRedist.msi`
3. **Meta Quest Link 앱** 설치 → 설정 → 일반 → **OpenXR 런타임 = Meta Quest Link** 활성
4. Windows 설정 → 시스템 → 디스플레이 → 그래픽 → `ConvenienceStoreGame.exe`와 Meta Quest Link 앱을 **고성능(NVIDIA)** 으로 (듀얼 GPU라 내장 그래픽으로 뜨면 VR이 안 나옴)
5. **충전기 꽂기**(배터리면 GPU 성능 크게 떨어짐), 인터넷 연결(Convai)
6. Quest를 Link(USB-C 데이터 케이블) 또는 Air Link로 연결 → Link 화면에 들어간 뒤 `ConvenienceStoreGame.exe` 실행
7. 마이크 권한: Windows 설정 → 개인 정보 → 마이크 → 데스크톱 앱 마이크 허용(Convai 말하기)

## 18. v1.1 다듬기 (2026-12-15)

### 18-1. 계산대 도착을 일정하게 + 천천히 돌아선 뒤 물건 놓기
문제: 계산대 근처에서 3m 전부터 속도가 줄어 끝에 아주 느리게 기어가며 위치를 맞추는 것처럼 보였고(감속 250 → 제동 거리 약 2.8m), 도착하면 몸이 순간적으로 확 돌았다.
1. `BP_MHC_Seo`, `BP_MHC_Frey`, `BP_MHC_Customer3` 각각 열기 → 컴포넌트 **FloatingPawnMovement** 선택 → 디테일:
   - 플로팅 폰 무브먼트 → **Deceleration 250 → 1000**
   - 내비 무브먼트(Nav Movement) → **Use Fixed Braking Distance for Paths 체크**, **Fixed Path Braking Distance = 40**
   - 컴파일·저장
2. `BC_Customer` → 이벤트 그래프의 계산대 이동(GoToCounter) 부분:
   - **AI MoveTo**(Target Actor = 계산대 지점)의 **Acceptance Radius 40 → 15** (더 정확한 자리에 도착)
   - OnSuccess 뒤에 있던 **SetActorRotation(0,90,0)** 노드 삭제
   - 대신 **Move Component To** 노드 추가:
     - Component ← `Get Owner` → **Get Root Component**
     - Target Relative Location ← `Get Owner` → **Get Actor Location** (위치는 그대로)
     - Target Relative Rotation = **Pitch 0, Yaw 90, Roll 0** (계산대 쪽)
     - **Ease Out ✔, Ease In ✔, Over Time 0.8, Force Shortest Rotation Path ✔**
   - AI MoveTo **On Success → Move Component To의 Move** 입력, Move Component To **출력 실행 핀 → ForEachLoop**(물건 놓기). 이 노드는 0.8초 회전이 끝난 뒤 다음으로 넘어가서, 다 돈 다음에 물건을 놓는다.
   - 컴파일·저장

### 18-2. 왼손 X 버튼 메뉴(게임 종료)
VR 템플릿의 메뉴(`/Game/XRFramework/Blueprints/BP_Menu`, `WBP_Menu`: 재시작·종료·방향 초기화·패스스루 버튼)를 복사해서 씀.
1. 콘텐츠 브라우저 → `XRFramework/Blueprints/WBP_Menu` 우클릭 → **복제** → `Assignment3/UI/WBP_StoreMenu` 로 이동·이름 변경. 같은 방식으로 `BP_Menu` → `Assignment3/UI/BP_StoreMenu`
2. `WBP_StoreMenu` → 그래프 → **Open Level (by Name)** 의 Level Name `VRTemplateMap` → **L_Store** (재시작 버튼이 우리 맵을 다시 열게)
3. `BP_StoreMenu` → 컴포넌트 **Widget** → 디테일 User Interface → **Widget Class = WBP_StoreMenu** → 컴파일·저장
4. `BP_VRCharacter`(MimicPro/Blueprints) 컴포넌트 추가 (메뉴가 손 포인터를 찾음):
   - **VR Playspace** 선택 → 추가 → **Motion Controller** 이름 `MotionControllerLeftAim`, Motion Source = **LeftAim**
     - 그 아래 추가 → **Widget Interaction** 이름 `WidgetInteractionLeft`, Pointer Index **0**, Interaction Distance **1000**
   - 같은 방식 `MotionControllerRightAim`(Motion Source **RightAim**) 아래 `WidgetInteractionRight`(Pointer Index **1**, Interaction Distance 1000)
5. 입력: `MimicPro/Blueprints/Input/IMC_VRBody_Character` 열기 → 매핑 **+** → 액션 **IA_Menu_Toggle_Left**(XRFramework/Input/Actions) → 키 **Oculus Touch (L) X Press** 추가, 한 줄 더 키보드 **X** (데스크톱 테스트용). 저장
   - X **터치**는 엄지척 손 모양(IA_Hand_ThumbUp_Left)에 쓰고 있어 **클릭(Press)** 으로 한다. Y는 말하기(PushToTalk)라 안 씀
6. `BP_VRCharacter` 변수 추가: **StoreMenu** (타입 BP_StoreMenu 오브젝트 레퍼런스)
7. `BP_VRCharacter` 이벤트 그래프 빈 곳(약 x -1200, y 2400):
   - **IA_Menu_Toggle_Left** (Enhanced Input 이벤트) **Started** → **Branch**
   - Condition ← **Is Valid**(Get StoreMenu)
   - True(이미 열려 있음) → **Close Menu** (Target = Get StoreMenu) → 메뉴가 줄어들며 사라짐
   - False → **Spawn Actor from Class** (Class = BP_StoreMenu, Spawn Transform ← Get Actor Transform, Collision Handling = Always Spawn, Active Menu Hand Right = 꺼짐) → **Set StoreMenu** ← Return Value
   - 컴파일·저장
8. 사용법: 왼손 **X** → 왼손 앞에 메뉴가 뜸 → **오른손**으로 가리키면 레이저 → 오른손 **트리거**로 버튼 클릭. **Exit = 게임 종료**, Restart = 매장 처음부터. 다시 X → 메뉴 닫기

### 18-3. 메뉴가 시커멓게 보이는 문제 (노출 보정)
- 원인: `L_Store`의 **PostProcessVolume_0** 이 노출 **Manual + Exposure Compensation(Bias) -8** (밝은 매장 조명용). 조명 영향을 안 받는 UI(위젯)는 이 보정 때문에 1/256로 어두워져 검게 보임
- 해결: `BP_StoreMenu` → 컴포넌트 **Widget** → 디테일 렌더링 **Tint Color and Opacity** = R **256**, G **256**, B **256**, A **1** (색 선택창에서 값을 직접 입력, 1보다 큰 값 허용) → 컴파일·저장

### 18-4. 메뉴 버튼이 안 눌리는 문제 (트레이스 채널)
- 원인: 메뉴 위젯 콜리전은 VR 템플릿 전용 채널 **3DWidget**(DefaultEngine.ini의 ECC_GameTraceChannel1)만 Block, Visibility는 Ignore. 새로 추가한 WidgetInteraction은 기본 **Visibility** 로 쏴서 메뉴를 통과함
- 해결: `BP_VRCharacter` → `WidgetInteractionLeft`, `WidgetInteractionRight` 각각 디테일 → Widget Interaction → **Trace Channel = 3DWidget** → 컴파일·저장
- 참고: 메뉴가 열려 있는 동안엔 메뉴 입력(IMC_Menu, 우선순위 2)이 오른손 트리거를 가져가서 검지 손 모양이 안 움직이는 게 정상(트리거 = 클릭). 메뉴를 닫으면 돌아옴

### 18-5. Restart 후 VR에 아이콘(로딩 화면)만 보이는 문제
- 원인: 템플릿 WBP_Menu의 Restart는 **Set Loading Screen**(아이콘 S_NavLink, Show On Set ✔) → Delay 3초 → Open Level. VR 템플릿은 이 로딩 화면을 끄는 처리가 따로 있지만 우리 맵엔 없어 계속 떠 있음
- 해결: `WBP_StoreMenu` 그래프 → **Set Loading Screen**, **Delay** 노드 삭제 → **On Clicked (RestartButton)** 실행 핀을 바로 **Open Level (by Name)**(L_Store)에 연결 → 컴파일·저장

### 18-6. 메뉴 버튼 정리 (Restart·Exit만 남김)
- `WBP_StoreMenu` 디자이너 → 계층에서 **ResetOrientationButton**, **PassthroughButton** 선택 → 디테일 Behavior → **Visibility = Collapsed** (화면에서 빠지고 자리도 안 차지함)
  - Passthrough: 매장에 BP_Passthrough가 없어 눌러도 아무 일 없음 / Reset Orientation: 몸 전체 캐릭터(MimicPro)라 머리·몸 위치가 어긋날 수 있음 → 둘 다 숨김
- Restart 보강: 메뉴가 열려 있을 때 추가된 입력 **IMC_Menu**(오른손 트리거를 가져감)는 레벨을 다시 열어도 로컬 플레이어에 남는다 → Restart 후 검지가 계속 안 먹게 됨. 그래서 그래프에서
  **On Clicked (RestartButton)** → **Remove Mapping Context**(Target ← Get Owning Player → Get Enhanced Input Local Player Subsystem, Mapping Context = **IMC_Menu**) → **Open Level (by Name)** L_Store
- 안 쓰는 노드(Get Orientation and Position, Break Vector, ÷100) 삭제. 컴파일·저장
- 남은 버튼: **Restart**(매장 처음부터), **Exit**(Quit Game = 게임 종료. 에디터 미리보기에선 미리보기만 꺼짐)
- 종료 버튼 글자: `WBP_StoreMenu` 디자이너 → ExitButton 안의 **Text_ExitButton** → Content Text `Real life`(템플릿 원래 문구) → **Exit** → 컴파일·저장

### 18-7. 물건 하나 집은 뒤 다음 행동 이어가기 (Jameson이 가만히 서 있음)
- 증상(사용자): Jameson이 음료를 집은 뒤 가만히 서 있다가 말을 걸어야 다음(우유)으로 움직임
- 원인(로그): Jameson은 설명대로 "한 단계씩" 행동해서 음료만 집고 멈춤. 그 뒤 게임이 NPC에게 보내는 알림이 없어서 다음 말을 걸 때까지 아무 반응이 없었다(NPC가 혼자 말한 건 선반을 다 돌았을 때 보내는 GoToCounter 알림 직후뿐)
- 해결: `BC_Customer` → 함수 **AcquireItem** → 맨 끝, 리스트 물건을 지운 쪽(Remove Index 다음)의 **Check Done** 뒤에 이어서:
  1. **Needs Shelf Item** 호출 → **Branch**(Condition = Needs Shelf Item의 **Need**)
  2. Branch **True** → **Add Context Event**(Target = **Chatbot** 변수)
     - Text: `You got that item. Your list still has items you must take from the shelves yourself. Keep shopping right now: if you know where the next item is, use Move To and Pick Up on that place. If you are not sure where it is or what to do next, ask the clerk for help right away - never just stand there silently.`
     - Should Respond = **Always**, Delivery = **Wait Until Conversation Is Idle**, 나머지 체크 해제
  3. 컴파일 → 저장
- 선반 물건이 남아 있을 때만 보낸다(다 집었으면 Check Done이 이미 계산대로 보냄). 손님 3명 공통이지만 Seo·Jun Ho는 원래 한 번에 다 하므로 영향이 작음

### 18-8. 스포너: 바로 전 손님은 다음에 안 나오게
- 요구(사용자): 1·2·3 중 2가 나왔으면 다음은 1·3 중에서, 그다음 1이 나왔으면 2·3 중에서 고른다(바로 전 손님만 제외)
- `BP_CustomerSpawner` → 내 블루프린트 **변수 + → `LastIndex`(Integer)** → 컴파일
- 이벤트 그래프:
  1. **BeginPlay** → 새 **Set LastIndex**(값 ← 기존 **Random Integer**(Max 3)를 Select에서 떼어 여기에 연결) → 기존 **Delay 3**
     - 첫 손님 공식이 "전 손님 빼고"라서, 시작할 때 가상의 '전 손님'을 셋 중 하나로 무작위로 정해 둔다 → 첫 손님은 셋이 똑같은 확률
  2. **SpawnNext** → 새 **Set LastIndex**(값 = (**Get LastIndex** + **Random Integer in Range**(Min 1, Max 2)) **%** 3) → 기존 **Spawn Actor from Class**
     - +1이나 +2를 하고 3으로 나눈 나머지 → 항상 전 번호와 다르고, 나머지 둘이 반반
  3. **Select**의 Index ← 2번 Set LastIndex의 출력 핀
- 컴파일(경고 없음) → 저장

### 18-9. v1.1 패키징 (2026-12-15)
- 17-2와 같은 방법(에디터 닫고 명령), `-archivedirectory`만 **`<프로젝트 경로>/Builds/v1.1`**
- 결과: `Builds/v1.1/Windows/ConvenienceStoreGame.exe`, 3.7GB, 오류 0, 1분 19초(v1 쿡 결과를 이어서 써서 빠름). 새 메뉴 `WBP_StoreMenu`가 pak 목록에 들어간 것 확인
- `_Prerequisites`에 `vc_redist.x64.exe`, `GameInputRedist.msi` 복사(17-2와 같음)
- v1.1 내용: 계산대 도착 일정·천천히 돌아서 물건 놓기(18-1), 왼손 X/키보드 X 메뉴 Restart·Exit(18-2~6), 물건 집은 뒤 다음 행동/도움 요청(18-7), 바로 전 손님 제외 스폰(18-8)
- ⚠ 18-7·18-8은 에디터에서 사용자 확인 전 빌드 → 빌드로 확인
