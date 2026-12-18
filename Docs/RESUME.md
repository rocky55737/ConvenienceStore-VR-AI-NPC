# RESUME — 지금 어디까지 했나

> 새 대화에서 `resume` 만 입력하면 Claude가 이 파일부터 읽고 이어서 한다. (규칙: 루트 `CLAUDE.md`)

마지막 갱신: 2026-12-15 (PIE로 교수님 키 + Seo Yeon 접속 확인, 레벨에 손님 없음 확인)

## 현재 상태
- [x] UE 5.8 **Virtual Reality** 템플릿으로 `ConvenienceStoreGame` 프로젝트 생성 (데스크톱)
- [x] Git 정리: 저장소 private 전환, Git LFS(.gitattributes), .gitignore 보강, 첫 커밋·push
- [x] Unreal MCP 자동 연결 설정 (.uproject 플러그인 + 자동 시작 ini + .mcp.json)
- [x] `.uproject`에 Convai(`ConvAI`), MetaHuman Creator(`MetaHumanCharacter`) 플러그인 활성화 추가
- [x] 에디터 재시작 → MCP 자동 연결 확인, ConvAI 4.0.0-beta.27·MetaHumanCharacter 활성 확인, Convai 액션 애니 존재 확인
- [x] 폴더 `/Game/Assignment3/{Maps,Blueprints,Anims,MetaHumans}` 생성 (빈 폴더라 Git엔 없음)

- [x] Convai API 키 입력(DefaultEngine.ini), 공지 슬라이드 7장 → `Docs/slides/01~07_*.png`
- [x] GameFeatureData 팝업 "예" → 에디터 재시작 → `DefaultGame.ini`에 항목 확인, 재시작 후 경고 없음, MCP 재연결 OK

- [x] Vuena Store Kit v3.1.1 → `Content/VuenaStore`로 폴더 복사 (Guide 5장). 로드 오류 없음
- [x] `Demo_Store_Day`(완성 매장, 메시 ~5,850·조명 포함) → `/Game/Assignment3/Maps/L_Store` 복제·저장 (Guide 5-1)
- [x] 계산대 3→1(가운데 X 1240 유지), 창문과 나란히 Yaw 0으로 회전 (Guide 5-2, 5-3)
- [x] 계산대 옆 유리창 칸(X 1400~1600)을 자동문으로 바꿔 출구 추가 (Guide 5-4). 문은 정적 메시라 안 열림 → 물리 체크 때 NPC 통과(콜리전·NavMesh) 확인 필요

- [x] PlayerStart → 유리창과 계산대 사이 (1240, -80, 100) Yaw -90 (Guide 5-5)

- [x] L_Store GameMode Override GameModeBase → BP_XRGameMode (Guide 5-6)
- [x] 물리 체크: 벽·창·계산대·진열대·바닥 충돌 OK, 시네마틱 자동재생 꺼짐, 자동문 2개는 닫힌 채 막힘 (Guide 5-7)

- [x] VR Preview 1차: 시작 위치·방향 OK. 텔레포트 안 됨 → 원인 NavMesh 없음 → NavMeshBoundsVolume 추가 (Guide 5-8). 스냅 턴은 템플릿 기본

- [x] (2026-12-10) **MimicPro 플레이어 적용** (Guide 5-9): `Content/MimicPro` 복사, IMC_VRBody_Character 기본 매핑 추가, BP 5개 컴파일 OK, L_Store GameMode = **VRBody_GameMode**(Pawn = BP_VRCharacter), NavMesh Runtime Generation = Dynamic

## 최종 과제 요구사항 (2026-12-10 사용자 제공 — 과제3 위에 이어서 만든다)
최종 과제 - AI와 함께 하는 몰입형 VR 게임 만들기
- 나만의 Map Customization (→ L_Store, Vuena)
- 개선된 MimicPro (IK Rig + Handtracking + VR Template Component 연동) 활용 (→ 5-9 완료, VR 확인 대기)
- 핸드 트래킹과 조이스틱 트래킹을 게임 요소로 자연스럽게 포함
- 메타휴먼으로 플레이 캐릭터 만들기 (MimicPro는 UE5 마네킹 스켈레톤 기준 → MetaHuman에 리타기팅/교체 필요)
- 나만의 모션 캡처 기반 애니메이션
- AI NPC 만들고 역동적 인터랙션 만들기 (→ Convai 손님)

- [x] (2026-12-10) 손↔컨트롤러 전환: TrackingStatus 식으로 바꿨다가 안 돼 **이전 프로젝트 원래 식으로 되돌림** (Guide 5-10). 입력 설정도 이전 프로젝트와 동일하게(`IMC_Default` → `IMC_VRBody_Character`, Guide 5-9 4번). 진단용 변수 `DbgCtrlTrackedL/R`(컨트롤러 IsTracked) 추가

- [x] (2026-12-12) 컨트롤러 추적 안 됨 → 헤드셋에서 컨트롤러 다시 페어링으로 해결 (Guide 5-11). 측정 기록 `Docs/measure*.txt`, 측정 도구 `Tools/pie_sampler.py`
- [x] (2026-12-12) **손가락 마디별 추적 완료 — 사용자 확인 "핸드트래킹 단계 완료"** (Guide 5-12). 입력 판정(세 손가락=잡기·검지·엄지척)은 그대로, 보이는 손가락만 OpenXR 관절로 뼈 15개×2 회전(AnimGraph Modify Bone 30개, World/Replace, Alpha=HTBlend)
   - 오른손 보정 = 15개 모두 Yaw 180(왼손 거울). 엄지 끝마디는 thumb_02 옆축 기준(쭉 펴도 안 돌아감)
   - 남은 기술 부채(동작엔 문제 없음): `RefRelToHand`가 런타임에 레퍼런스 포즈를 못 읽어 보정값이 0(왼손은 0이 맞음). 임시 에셋 `/Game/_Tmp/CR_MannyProbe`는 커밋 안 함 → 콘텐츠 브라우저에서 지워도 됨
   - 노트: 한국어 에디터라 MCP DSL(write_graph_dsl)에서 괄호 든 노드 이름이 파싱 안 됨 → 노드 생성·연결 스크립트(execute_tool_script)로 만듦

## ▶ 다음 할 일 (2026-12-15 저녁 정리) — v2 메타휴먼 플레이어 (계획만, 착수 전·사용자 고민 중)
**사용자 결정 대기**: ① 점원 외모 — Creator 프리셋으로 새로 vs Fab 무료 메타휴먼, 옷은 편의점 조끼/앞치마 느낌? ② 계산대 근처 거울(내 메타휴먼이 보이게, VR 프레임 비용) 넣을지
**재테스트 대기(v1.1 빌드로)**: 18-7 Jameson이 물건 하나 집은 뒤 스스로 다음 행동/도움 요청하는지(Seo·Jun Ho가 매번 말 덧붙이면 Jameson 전용으로 바꿈), 18-8 같은 손님 연속 안 나오는지
**참고**: Quest를 벗으면 근접 센서로 Quest 마이크(Oculus Virtual Audio Device)가 음소거됨 → MQDH Proximity Sensor 끄기 또는 자동 음소거 해제 스크립트(사용자 미결정)
**v2 계획**
0. `BP_VRCharacter` 구조 읽기(MCP, 읽기만): 메시·AnimBP(v14b_final)·IK·손가락·캘리브레이션·카메라 → 원본은 두고 `BP_VRCharacter_MH`로 복제해 작업(GameMode Pawn만 바꿔 되돌리기 쉽게)
1. 플레이어 메타휴먼 만들기(사용자 Creator 작업) → Assemble, 손님과 같은 `metahuman_base_skel` (Guide 6 절차)
2. 몸 연결, 한 번에 하나씩:
   - A안(먼저): 마네킹 메시 자리에 메타휴먼 몸 → 기존 AnimBP 그대로(뼈 이름 같음, IK가 컨트롤러 직접 추적이라 체형 달라도 손 위치 맞을 가능성)
   - B안(A 실패 시): 마네킹 숨김(애니는 계속 계산) + 메타휴먼 몸 `Retarget Pose From Mesh`(손 IK 목표로 컨트롤러와 안 어긋나게)
   - 공통: 얼굴·옷은 몸을 따라 움직이게 붙임
3. 1인칭: 얼굴·머리카락 Owner No See(카메라가 머리 안), 몸·손은 보임. 머리카락 카드/낮은 LOD
4. 확인(사용자 스크린샷/VR): 손-컨트롤러 일치, 핸드 트래킹 손가락, 캘리브레이션 키, 걷기·텔레포트, 손님 Complain 대상
5. 성능(플레이어+손님 메타휴먼 2명) → LOD 조정 → v2 패키징(`Builds/v2`) → 문서

## ▶ (12-15) **v1.1 빌드 완료 — `Builds/v1.1/Windows`** (Guide 18-9). 18-7(Jameson 다음 행동)·18-8(전 손님 제외)은 빌드로 확인 필요. 참고: Quest를 벗으면 근접 센서로 Quest 마이크가 음소거됨(센서 끄기 또는 자동 음소거 해제 스크립트). 다음: **메타휴먼 플레이어 캐릭터(v2)**

## ▶ (12-15) v1 Windows 빌드 완료 — `Builds/v1/Windows` (Guide 17). 다음: 노트북에서 Link로 실행 확인 → **메타휴먼 플레이어 캐릭터**(최종 과제 미충족 항목)

## ▶ 2026-12-15 바로 할 것 (마감 12-17)
1. **교수님께 요청**: Jun Ho용 한국 남자 ElevenLabs 목소리(받으면 Convai Workspace Settings → Refresh → Jun Ho Core AI Settings → Voice 교체 → Save draft). Seo Yeon의 Cindy는 동기화 중이었음 → Voice library에서 Cindy 골라 Save draft
   - (12-15) **Seo Yeon Voice = Cindy - Friendly 지정 + Save draft 완료**(Claude, 브라우저. 교수님 My Voices 추가로 동기화됨). **Jun Ho Voice = Harry Kim - Conversational**(ElevenLabs, 사용자 선택) + Save draft 완료
2. ~~PIE 테스트~~ **(12-15 완료, Guide 16)** MCP PIE로 Seo Yeon 접속 확인 + **사용자 마이크 대화 잘 됨**. 중간에 접속 불량으로 한 번 끊김(네트워크로 보임, 다시 나면 로그 `Disconnected` 앞뒤 확인)
3. ~~얼굴·머리~~ **(12-15 사용자 확인 OK)**
4. ~~레벨에 놓인 Frey 삭제~~ (12-15 확인: 레벨에 손님 없음)
5. VR 체크리스트(주차장 퇴장·`[Customer]` 로그·손님 2명 이상 연속) — **12-15 사용자: 잘 되는 것 같음**. 이상한 항목이 나오면 그것만 고침
6. ~~Jameson 성격~~ **(12-15 완료)** 아주 친근한 동네 이웃으로 바꿈(Guide 16-2)
7. **(12-15) 계산대 물건 중력** — PlaceOnCounter에서 물리 켬(Guide 16-3), 컴파일·저장. **VR/PIE로 확인 필요**: 계산대 위로 떨어져 멈추는지, 굴러 떨어지지 않는지
8. **(12-15 진행 중) 결제 후 집을 때 픽업 모션** — Convai·프로젝트에 집기 애니가 없음. **사용자 결정: 최종 과제 '나만의 모션 캡처 애니' 항목으로 직접 만든다. 촬영은 안 하고 영상을 찾아 영상→모션 변환**. **외부 서비스 대신 엔진의 MetaHuman Animator 몸 추적(MetaHuman Body Tracker + MetaHuman Live Link 플러그인, 사용자 지적)** — 12-15 .uproject에 두 플러그인 켬 → **에디터 재시작 필요**. 그다음: 영상 고르기 → 몸 추적 → 애님 → 몽타주 AM_PickUp → BC_Customer OnPaid에서 재생 후 집기 (Guide 16-4)
   - **(12-15) A_PickUp(115키) → AM_PickUp → BC_Customer.BeginPickUp(몽타주 + 1.5초 뒤 OnPaid), 단말기가 BeginPickUp 호출. 컴파일·저장. 게임에서 확인 필요**(동작·1.5초 타이밍·계산대 물건 중력 16-3도 같이)
   - **(12-15 VR 테스트 후)** ① Seo가 나갈 때 말 걸면 못 나감 → 원인: BP_MHC_Seo의 Customer 컴포넌트 Can Ever Tick 꺼짐(출구 판정이 Tick) → 켬. ② 두 번째 Jameson 냉동고 쪽에서 천장 위(Z 325)로 올라가 사라짐 → 발 붙이기 트레이스 시작을 최대 Z 250으로 제한(Guide 13-4 11번). **둘 다 재테스트 필요**
   - **(12-15 2차 테스트 후)** 확인됨: Seo 출구 OK, 계산대 물건 중력 OK. 고침(재테스트 필요): ① 냉동고 위로 올라감 → 발 붙이기 올라서는 높이 50→20cm + 집기 이동 반경 60→100 ② 진열대 집기에도 AM_PickUp ③ 계산대 픽업 반대 방향 → A_PickUp Force Root Lock(추정, 안 고쳐지면 다른 방법) ④ 말이 동작에 끊김 → 상황 알림 3개 Wait Until Conversation Is Idle, 나갈 때 말 끝날 때까지 대기, **말하는 동안 이동 속도 0 → 끝나면 이어감**
   - **(12-15) Guide 16-8**: Body 회전 취소(얼굴이 안 따라옴) → **A_PickUp root 150° 회전 완료(180°는 과함)(사용자, Guide 16-9) → PIE 확인 필요: 진열대·계산대에서 물건 쪽 보고 집는지, 얼굴·목이 몸과 맞는지, 집는 동안 밀리지 않는지(Root Lock 해제)**. 진열대에서 집기 전 물건 쪽으로 회전. '비켜'·물건 나타나는 때는 확인 완료
   - **(12-15) Guide 16-7**: 집기 모션 동안 Body 180° 돌림(PlayPickUp/EndPickUp, 블렌드 0), 진열대 물건은 숨겼다가 1.5초 뒤 보이기, 집는 동안 이동 멈춤, NPC가 Counter/Exit Move To 안 쓰게 문구("비켜" 원인). **확인 필요**: 집기 방향, 모션 끝에 몸이 튀지 않는지, 진열대에서 손이 닿을 때 물건이 나타나는지, '비켜' 안 하는지
   - **(12-15) 테스트 후 수정(Guide 16-6)**: Chatbot None 런타임 오류(Is Valid로 막음), 출구 판정 80→120(Jun Ho 미삭제), 계산대 도착 시 Yaw 90으로 돌려 세우기. **확인 필요**: 계산대에서 계산대를 보고 물건 놓기·집기, 손님이 모두 사라지는지, 오류 없는지
   - **(12-15) 손님별 평가 기준 + 인사 받아야 움직이기(Guide 16-5)**: Init·Leave 상황 알림 문구 변경, Convai 3명 설명 교체(Save draft). **게임에서 확인 필요**: 인사 전 안 움직이는지, Seo 박수 / Jun Ho 화내기·무반응 / Jameson 질문하고 시킨 대로 하는지

## (이전) VR 테스트 체크리스트 (Guide 13-8)
사용자가 VR로 돌려 보고 결과를 알려 주면, 안 되는 항목만 하나씩 고친다(잘 되는 건 건드리지 않음). 결과는 아래 칸에 [x]/메모로 기록.
- 준비: 에디터에서 L_Store 열기 → VR Preview. 레벨에 손님을 직접 놓지 않음 — `CustomerSpawner`(입구 300,-130)가 시작 3초 뒤 BP_MHC_Seo 스폰, 5초 뒤 Init(목록 생성·인사)
- [ ] 1. **스폰·인사**: 입구에 손님이 나타나 인사하는가. 발바닥이 바닥에 붙어 있는가(파묻힘/뜸 → BC_Customer 틱 트레이스 높이 조정)
- [ ] 2. **천장 안 뚫음**: 냉동 코너(Frozen Food)로 갈 때 위로 안 뜨는가(평면 제한 Z + 바닥 트레이스). ⚠ 로그에 `No Convai-resolved navigation path ... 'Frozen Food'`가 또 뜨고 손님이 못 가면 → Spot_FrozenFood(1030,-1240)를 내비메시 있는 통로 쪽으로 옮김
- [ ] 3. **Pick Up**: 목록 물건 코너로 가서 집는가. 들린 물건이 **손바닥 중심**에 오는가(파묻힘/떠 있음/방향 이상 → AcquireItem의 손바닥 중심 계산·회전 조정. 판단은 사용자 스크린샷으로)
- [ ] 4. **계산대 이동·내려놓기**: 진열 물건 다 모으면(고기만이면 바로) 계산대로 가서 물건을 (1190/1250, -212, 108)에 내려놓는가. 위치가 컨베이어 위로 맞는가
- [ ] 5. **고기**: 목록에 고기가 있으면 손님이 계산대로 가져와 달라고 하는가 → 플레이어가 정육 진열대 뒤 스테이크(Item_Butcher)를 계산대 위(X 1070~1410, Y -275~-135, Z 80~170 안)에 놓으면 인식되는가
- [ ] 6. **단말기**: 결제 대기 손님이 없을 때 `READY`, 대기 중(고기 필요하면 고기까지 올라온 뒤) `TAP TO CHARGE` → 손을 단말기 20cm 안에 대면 `PAYMENT REQUESTED...` → 3초 → `PAYMENT COMPLETE!`
- [ ] 7. **결제 후**: 손님이 계산대 위 물건(+고기)을 다시 집어 들고 인사 → Exit로 걸어가는가
- [ ] 8. **Exit 소멸**: Exit(1500,-120) 80cm 안에 닿는 순간 손님·든 물건이 사라지고, 5초 뒤 다음 손님이 오는가
- [ ] 9. **박수**: "박수 쳐 줘" → 걸어오지 않고 제자리에서 박수(Thank). Complain은 그대로 걸어와서
- [ ] 10. 목록 랜덤: 여러 번 돌려 1~2개·같은 종류 중복도 나오는지
- (2026-12-14 1회차) 결제 요청까지 진행 후 **에디터 크래시**(Thank 중 손님 Vanish → Convai가 다음 액션 Move To Exit를 삭제 중인 손님에 실행). → BC_Customer Vanish 맨 앞에 **Abort Action Sequence** 넣음(Guide 13-4 7번), 컴파일·저장. 같은 판에 AI가 직접 Move To Counter를 불러 블루프린트 이동과 겹친 경고 1번(`aborted or replaced`) — 문제로 보이면 다음에 처리
- (2026-12-14 2회차) 첫 손님 박수 직후 **같은 크래시**(1회차는 첫 손님은 잘 사라지고 두 번째 손님 박수 중). 진짜 원인: Leave의 AI MoveTo(Exit)가 Convai Move To Exit에 취소당해 **On Fail → Vanish가 Convai 함수 안에서 손님 삭제**. → 사용자 제안대로 **Vanish = 가게 밖(0,0,-5000)으로 옮기고 숨김·콜리전 끔 + Gone=true**, **Event Tick에서 Gone이고 Z < -4000이면 DestroyActor**(Guide 13-4 7번·11번). 컴파일(경고 없음)·저장.
- (2026-12-14 3회차) 크래시는 없었지만 ① 첫 손님이 숨겨진 뒤 안 지워져 다음 손님이 안 나옴(손님 말로는 "복도로 옮겨짐"), ② Spot Exit 도착 전에 바로 사라짐(Leave On Fail → Vanish). 사용자 결정대로 고침(Guide 13-4 7·10·11번): **Leave는 Vanish 안 부름**(On Fail → Gone 아니면 1초 뒤 Exit 재이동) / **Vanish는 Tick의 Exit 80cm 확인에서만** → 문 밖 **주차장 (1500, 450, 20)** 으로 옮기고 Controller **Stop Movement** / Tick: Gone이면 **주차장 박스(Origin 925,450,100 Extent 875,250,200) 안일 때 DestroyActor** / **`[Customer]` 로그**: 1초마다 위치+State, 주차장 이동, 삭제, 숨김인데 주차장 밖(한 번). 컴파일(경고 없음)·저장. **다시 테스트 필요** — 출력 로그에서 `[Customer]` 검색해 손님 위치 확인, 2명 이상 퇴장→다음 손님
- (2026-12-14 4회차) **실행 안 됨 = Convai `usage-limit-reached`**(서버가 접속 1초 뒤 끊음). 코드 문제 아님. 사용자 결정: **손님 Convai 캐릭터를 한국인 여성으로 새로 만들고 ElevenLabs 목소리(Han - Conversational)** 사용(Guide 14). 사용자가 convai.com에서 만들고 **Release** → 새 Character ID를 주면 BP_MHC_Seo ConvaiChatbot의 Character ID 교체(Guide 14-3) → 3회차 수정(주차장 퇴장·[Customer] 로그) 재테스트. ElevenLabs 키는 비밀 — 어디에도 적지 않음
- (2026-12-14) Convai 사용량 확인: **Interaction 100/100, 초기화 2026-12-18(마감 12-17 이후)** — 같은 계정이면 새 캐릭터도 막힘. 사용자 결정은 일단 목소리부터. **새 캐릭터 `Seo Yeon` 생성 완료(ID `35839e38-52dc-4213-b25a-57459c89c4c2`, 언어 Korean (South Korea)만, Save draft)**. 남은 것: ① 사용자가 ElevenLabs 로그인·한국 여성 목소리 My Voices 추가·Convai Third-Party 키 입력(키 입력은 Claude 불가) ② 목소리 지정 → Release ③ 에디터 켜지면 BP_MHC_Seo ConvaiChatbot Character ID 교체(Guide 14-3) ④ 사용량 문제(요금제/새 계정/기다리기) 사용자 결정
- (2026-12-14) 목소리: 사용자가 ElevenLabs **Cindy - Friendly**(부산 사투리 한국 여성) 선택. Convai Third-Party ElevenLabs 키는 이미 연결돼 `Voices synced`. ElevenLabs 계정이 교수님 것이라 **교수님께 My Voices 추가 요청 중** → 추가되면 Refresh → Seo Yeon Voice = Cindy → Save draft → Release
- (2026-12-14) **BP_MHC_Seo ConvaiChatbot Character ID = `35839e38-52dc-4213-b25a-57459c89c4c2`(Seo Yeon)로 교체 완료**(Guide 14-3, MCP, 컴파일·저장). Convai 한도 풀릴 때까지 VR 대화 테스트 보류 → 그동안 **손님 2·3 만들기**(Guide 15)
- 문제가 나면 먼저 `Saved/Logs/ConvenienceStoreGame.log`에서 `Action:` / `Convai Move To` / `LogScript: Warning` 줄을 본다
- 테스트 끝나면 → 손님 2·3 (BC_Customer 붙이기·Customer 태그·AutoPossess Spawned·FloatingPawnMovement 평면 제한·BeginPlay Init·Pick Up 액션, Guide 13-5 그대로) + 스포너가 손님 종류를 랜덤으로 고르게

## 다음 할 일 (위에서부터)
- [x] (2026-12-12) MimicPro 확인(사용자): 캘리브레이션 OK, 왼쪽 스틱 걷기 OK, 마네킹 몸 보임, B 텔레포트 됨
- [x] (2026-12-12) **문 처리 결정: 문은 그대로.** 손님은 매장 안 출구 문 안쪽 Spot_Exit까지 걸어가면 "퇴장"

- [x] (2026-12-12) **텔레포트 조준 해결 — 사용자 확인: 포물선·도착 원 잘 보임** (Guide 5-13). 원인 L_Store 노출 -8, 조준 머티리얼 3개(M_TeleportNoise·M_TeleportCylinder·DefaultRibbonMaterial_NoGradient)에 EyeAdaptationInverse
   - (2026-12-13 확인 후 사용자 지시로 커밋) `BP_VRCharacter` = 손가락 추적 변수 FingerBonesL/R 반영 재저장, `L_XRTemplate` = 템플릿 맵 GameMode가 VRBody_GameMode로 바뀜, `L_Store` = BP_MHC_Seo 배치

1. **[진행 중] 손님 1** MetaHuman 만들기 (Handoff 3-2, Guide 6) — `MHC_Customer1` = Fab 무료 Seo 복사본, 후드티+청바지, Rig·Assembly 완료 → **`/Game/MetaHumans/MHC_Seo/BP_MHC_Seo`**. 리타기팅(Guide 7)·Convai 연결(Guide 8, ko-KR) 완료. Idle 자세 정상(사용자). 액션(Guide 9): Pawn Movement·애니 복제·액션 2개·핸들러·그래프·몽타주(AM_Upset/AM_Clap) 지정까지 **완료(2026-12-13)**. 레벨(Guide 10): Seo 입구 배치·ConvaiPlayer·Spot 4개 완료. Spot 8개·Objects 8개 입력 완료(사용자). 말하기 버튼 = 왼손 Y(Guide 11): IA_PushToTalk·매핑·Start/Stop Talking 노드 완료, 사용자가 IA_PushToTalk 이벤트 노드 연결 완료(확인함). VR 대화 됨(2026-12-13 사용자 확인).
  - 물건 집기 1단계(Guide 12) 다시 함: Snack·Drink·Dairy는 원래 상품을 위치 그대로 BP_ShopItem으로 교체, FrozenFood는 서 있는 냉동고의 Berry Ice Pops(메시에 붙은 상품이라 같은 상자를 겹쳐 놓음), Butcher는 정육 진열대 뒤 스테이크, 손(양손 중 가까운 쪽)이 1.5m 안에 오면 빛(M_ItemGlow, EyeAdaptationInverse 필요), 진열품·손 모두 원래 크기·무제한, 바닥(안 쥔 물건) **5개** 초과 시 오래된 것 삭제 + **30초**. **확인 필요: VR에서 빛·잡기·축소·바닥 삭제. Butcher는 카운터 안쪽 작업대에 스테이크(Item_Butcher) — 손님이 부탁하면 플레이어가 안쪽에 들어가 건네주는 방식. Spot_Butcher 설명 수정·정육 진열대 앞으로 이동 완료(사용자). 빛 1.5m·Berry Ice Pops·스테이크 위치 사용자 확인 OK. 카운터 안쪽 내비메시를 위해 RecastNavMesh Agent Radius 35→30, Cell Size 19→10 — 통로에 깔린 것 확인됨(사용자). 지금 Agent Radius 35 + Cell Size 10 — 통로 일부만 깔리고 진열대·바구니 위에도 조금 있지만 **사용자 결정: 이대로 둔다**. 진열품 축소·횟수 제한은 사용자 정정으로 뺌(무제한·원래 크기), 바닥 한도 3→5
  - **(2026-12-13) 손님 흐름 만듦(Guide 13), 저장 완료, VR 테스트 전.** 스포너가 입구에서 Seo 스폰 → 목록 1~2개(5종 독립 랜덤) → Pick Up 액션/고기는 플레이어가 건넴 → 다 모으면 계산대에 내려놓음 → 플레이어가 단말기(BP_PayTerminal) 손 터치 → 3초 뒤 결제 완료 → 플레이어가 물건을 손님 80cm 안에서 놓아 건넴 → Exit에서 소멸 → 5초 뒤 다음 손님. 레벨의 BP_MHC_Seo_C_1·계산대 위 상품 2개·시네 카메라 7개 삭제
    - (2026-12-13 VR 1차) 손님이 냉동 코너로 가다 **천장 뚫고 올라감** → FloatingPawnMovement에 Constrain to Plane(Z) 켬(Guide 13-5). 같은 때 로그에 Frozen Food까지 내비 경로 없음 경고 — 다시 테스트해서 손님이 Frozen Food 앞까지 못 가면 Spot_FrozenFood 위치(1030,-1240)를 내비메시 있는 곳으로 옮겨야 함
    - (2026-12-13) 사용자 지시: 손님은 무조건 중력 → BC_Customer 틱에서 아래로 라인 트레이스(WorldStatic)해 발을 바닥에 붙임(Guide 13-4 11번). 평면 제한(Z)도 그대로 둠
    - (2026-12-13 사용자 요청 반영) 결제 후 손님이 계산대 물건을 다시 집어 나감 / 고기는 플레이어가 계산대 위에 놓고 결제 → 손님이 같이 들고 나감(정육 앞 건네받기 없앰, 계산대 위 물건은 30초 삭제 제외) / 물건 중심을 손바닥 중심에 맞춤 / Thank 박수는 제자리 / Exit 80cm 안이면 손님+든 물건 Destroy / 단말기 READY ↔ TAP TO CHARGE, 터치 20cm
    - **다음: 사용자 VR 테스트(Guide 13-8 순서)**. 의심 지점: ① 손 소켓 hand_r/hand_l 위치·물건 방향 ② 계산대 내려놓기 좌표(1190/1250, -212, 108) ③ 건네기 거리 80cm ④ 단말기 15cm ⑤ Pick Up을 AI가 실제로 부르는지
  - (이전 메모) 손님 Pick Up 규칙(사용자 결정 2026-12-13):
    - Snack·Drink·FrozenFood·Dairy·Butcher 5곳(Counter·Entrance·Exit 제외)에 집을 수 있는 진열 물건 하나씩. 플레이어나 손님이 잡으면 **복제본**이 손에 들림(원본은 그대로)
    - 물건은 항상 손에 들고 다님 → 한 사람이 동시에 최대 2개
    - 손님이 나가면 손님과 손에 든 물건 모두 삭제
    - 바닥에 떨어진(손에 안 쥔) 물건: **5개** 넘으면 오래된 것부터 삭제, 남은 것도 떨어진 뒤 **30초**(2026-12-13 15초→30초) 안에 아무도 다시 안 잡으면 삭제
    - 손님이 집는 건 Convai 액션(Pick Up)으로 — 대화로 시킴/AI가 판단
  - 그다음: VR 테스트(Guide 13) → 출력 루트 `/Game/Assignment3/MetaHumans` — Creator 편집·Rig 생성(Epic 로그인)은 사용자 화면 작업
3. 손님 1로 Convai 연결 (3-3) → 리타기팅 (3-4) → 액션 (3-5) → 레벨 (3-6) → VR 테스트 (3-7) — **여기까지 완성이 1차 목표**
4. **(2026-12-14) 손님 2 = Frey 완료**: `/Game/MetaHumans/MHC_Frey/BP_MHC_Frey`, 스켈레톤 손님 1과 같음(리타기팅 불필요), Convai·액션·BC_Customer·그래프 손님 1과 동일(Guide 15-1b), 스포너 Seo/Frey 랜덤(15-1c). 손님 2 Convai = **Jun Ho(`218413d8-…`, 까칠·건방, 반말)**, Seo Yeon은 친절·스몰토크로 성격 변경(Guide 15-1d). **남은 것**: Jun Ho ElevenLabs 한국 남자 목소리(내일 교수님께 요청), 교수님 API 키로 내 계정 캐릭터가 열리는지 PIE 확인, 얼굴이 회색으로 안 구워졌는지 사용자 확인(6-A), Convai API 키는 사용자가 교수님 키로 바꿈(Guide 14-4, ini에 들어감)
   **(2026-12-14) 손님 3 완료**: `BP_MHC_Customer3`(흑인 건장한 남성, Jameson `3c1291d0-…`), 설정 손님 1과 동일, 스포너 3명 랜덤(Guide 15-3) → **손님 3명 = 제출 기준 충족(테스트 전)**. 다음: PIE/VR로 세 손님 대화·흐름 확인(교수님 Convai 키로 내 계정 캐릭터가 열리는지 포함), 얼굴 회색 여부 확인, Jameson 성격 조정 여부
   (이전 메모) 손님 2·3 추가 (각자 Convai 캐릭터) → 제출 기준 **최소 3명**. 손님 2 = Fab 무료 TOKYO Metahuman Frey(동양인 남성) 다운로드 시작(Guide 15-1) → Creator(옷·Rig, 사용자) → 6-A Forward Shading 끄고 Assemble → 7 리타기팅(체형 다르면 새 스켈레톤) → 8 Convai(새 한국인 남성 캐릭터) → 13-5. **손님 3 = Creator 기본 프리셋 흑인 건장한 외국인 남성(`MHC_Customer3`), Convai는 기존 Jameson(`3c1291d0-…`) 그대로**(Guide 15-2, 사용자 결정)
5. 시간 남으면 손님 더 추가
6. **(마감 후) 포트폴리오용 공개 저장소** — 사용자 결정 2026-12-14: 지금 저장소는 private 유지(옛 커밋 00b0fbd·0647261에 Convai 키). 공개는 **새 저장소·첫 커밋 하나**로. 재배포 불가 에셋 제외(Content/VuenaStore, Content/MetaHumans, Content/Fab, MimicPro는 확인) → Assignment3 BP·맵 설정·Docs·README·플레이 영상/스크린샷 위주. 올리기 전 키 패턴 grep·ini 키 칸 빈 값 확인

## 손님 수 계획 (사용자 결정)
1명으로 끝까지 완성 → 최소 3명으로 늘려 제출 → 시간 남으면 더. (Handoff 1장)

## 막힌 것 / 사용자에게 필요한 것
- (2026-12-13 해결) Seo 얼굴 회색 = Forward Shading에서 굽기 실패 → Forward 끄고 _Rebake로 재어셈블, MI LOD0 Basecolor Baked 교체(Guide 6-A). 머리카락은 항상 카드(Guide 6-B). `_Rebake`는 정리 완료(새 T_Head_BC를 MHC_Seo/Face/Baked로 옮기고 폴더 삭제)
- (2026-12-13 해결) VR에서 말해도 손님 반응 없음 → 로그상 Convai 연결은 정상인데 음성 인식 0개·서버 idle 경고 = 마이크 무음. 사용자가 PC 마이크(Link 헤드셋 마이크) 쪽을 고쳐 **대화 됨**. 같은 증상이면 먼저 윈도우 소리 설정 → 입력 → Headset Microphone (Oculus Virtual Audio Device) 막대가 움직이는지 볼 것. 이 플러그인 버전은 접속 순간부터 마이크 상시 전송
- MCP는 에디터가 떠 있어야 연결됨
- ⚠ PowerShell 5.1 `Get-Content`/`Set-Content`로 Docs를 고치면 UTF-8 한글이 깨진다 → Edit 도구로만 고친다
