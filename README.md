# 편의점 VR — AI 손님(MetaHuman + Convai)과 대화하는 알바생 게임

Unreal Engine 5.8로 만든 PC VR(Meta Quest, Link) 게임입니다. 대학 확장현실(XR) 수업 과제 3과 최종 과제(2026-12)로 만들었습니다.

플레이어는 편의점 계산대 뒤의 알바생입니다. 입구로 들어오는 **MetaHuman 손님**과 **한국어 음성으로 대화**합니다(Convai). 물건 위치를 알려 주면 손님이 그 선반으로 걸어가 물건을 집습니다. 계산대에 물건이 올라오면 카드 단말기에 손을 대 결제하고, 손님은 물건을 들고 나갑니다.

## 주요 기능
- **AI 손님 3명**. 각자 성격과 목소리가 다르고 랜덤으로 등장하며, 바로 전 손님은 연달아 나오지 않습니다.
  - Seo Yeon: 친절하고 스몰토크를 좋아함. 목소리는 ElevenLabs 한국 여성
  - Jun Ho: 까칠하고 반말을 씀
  - Jameson: 아주 친근한 동네 이웃
- **Convai 액션**
  - `Complain`: 손님이 다가와 화내는 몸짓
  - `Thank`: 제자리에서 박수
  - `Pick Up`: 선반의 물건 집기
  - `Move To`: 레벨 Objects로 이동(과제 공지 슬라이드 절차 그대로)
- **손님 흐름 (BC_Customer 액터 컴포넌트)**
  1. 스포너가 손님을 내보내고, 손님이 1~2개짜리 랜덤 장보기 목록을 만듭니다.
  2. 플레이어가 인사해야 손님이 움직이기 시작합니다.
  3. 손님이 선반으로 가서 물건을 집고 계산대에 내려놓습니다.
  4. 단말기로 결제합니다.
  5. 손님이 직접 모션 캡처한 픽업 동작으로 물건을 다시 집고 출구로 나간 뒤 사라집니다.
  - 고기는 플레이어가 정육 진열대 뒤에서 가져와 계산대에 올려야 합니다.
  - 손님마다 서비스 평가 기준이 다르고, 말하는 동안에는 걷기를 멈춥니다.
- **VR 플레이어**
  - 전신 아바타: MimicPro IK. 이 저장소에는 없음
  - 핸드 트래킹: 손가락 마디 15개×2를 OpenXR 관절로 회전
  - 컨트롤러와 손 자동 전환
  - 왼손 Y로 말하기(Push to Talk), 왼손 X로 메뉴(Restart/Exit)
- **직접 만든 모션**: 스톡 영상 한 편을 엔진의 MetaHuman Animator 몸 추적(MetaHuman Body Tracker)으로 바꾼 픽업 애니메이션 `A_PickUp`
- **집을 수 있는 상품 (BP_ShopItem)**: 손이 1.5m 안에 오면 빛나고, 잡으면 복제본이 손에 들립니다. 바닥에 떨어진 물건은 5개가 넘거나 30초가 지나면 정리됩니다.

## 만든 방식 — Claude Code + Unreal MCP
에디터에 내장된 **Unreal MCP**(`ModelContextProtocol` 플러그인)를 켜고 Claude Code와 연결해, 블루프린트 노드 생성과 연결, 속성 설정, 컴파일과 저장을 대화로 진행했습니다(`.mcp.json`, `CLAUDE.md`).
MCP로 한 작업도 모두 **에디터에서 손으로 따라 할 수 있게** [`Docs/Guide.md`](Docs/Guide.md)에 적었습니다. 메뉴 경로, 입력값, 체크박스까지 포함합니다.

| 문서 | 내용 |
|---|---|
| [`Docs/Guide.md`](Docs/Guide.md) | 처음부터 끝까지 재현 가이드 (프로젝트 생성 → 맵 → 플레이어 → MetaHuman → Convai → 액션 → 손님 흐름 → 패키징) |
| [`Docs/DevLog.md`](Docs/DevLog.md) | 날짜별 작업, 문제와 해결 |
| [`Docs/RESUME.md`](Docs/RESUME.md) | 마지막 상태, 남은 일 |
| [`Docs/Assignment3_Handoff.md`](Docs/Assignment3_Handoff.md) | 과제 요구사항과 초기 설계 |
| [`PROJECT_SUMMARY_FOR_CLAUDE.txt`](PROJECT_SUMMARY_FOR_CLAUDE.txt) | AI 어시스턴트에게 프로젝트를 한 번에 설명하는 요약 |

## 이 저장소에 있는 것 / 없는 것
**있는 것**: 처음부터 직접 만든 에셋만 올렸습니다 (`Content/Assignment3/`)
- 블루프린트: BC_Customer(손님 흐름), BP_CustomerSpawner, BP_PayTerminal, BP_ShopItem
- 몽타주: AM_Clap, AM_Upset, AM_PickUp (참조만 담고 있고, 원본 애니메이션은 없음)
- 머티리얼: M_ItemGlow, M_TerminalText
- 입력 액션: IA_PushToTalk

그 밖에 `Config/`, `.uproject`, 문서, 측정 스크립트 `Tools/pie_sampler.py`가 있습니다.

**없는 것** (라이선스상 재배포할 수 없어서 뺐습니다. 그래서 이 저장소만 받아서는 게임이 실행되지 않습니다. 블루프린트 로직과 문서를 보는 용도입니다)
- 레벨 `L_Store`: Vuena Store Kit 데모 맵을 고친 것이라 뺌. Vuena 소품 자체도 없음
- MetaHuman 캐릭터와 Fab 의상 (`Content/MetaHumans`, `Content/Fab`, `MHC_*`)
- Convai 플러그인 애니메이션을 복제한 것 (`Anim_F_Clap`, `Anim_F_Looser01`)
- VR 템플릿 메뉴를 복제한 것 (`BP_StoreMenu`, `WBP_StoreMenu`)
- 픽업 모션: 스톡 영상에서 만든 것이라 결과 애니메이션 `A_PickUp`과 MetaHuman Animator 추적 데이터(`MHP`, `FCD`, `IMS_PickUp`)를 모두 뺌. 만드는 절차는 [`Docs/Guide.md`](Docs/Guide.md) 16-4에 있음
- MimicPro(VR 전신 IK 플레이어), UE VR 템플릿 콘텐츠, 원본 영상, 수업 슬라이드, 패키징 빌드
- **API 키**: `Config/DefaultEngine.ini`의 `API_Key=`는 비어 있습니다. 실행하려면 본인의 Convai 키와 Character ID가 필요합니다.

## 환경
- Unreal Engine 5.8 (VR 템플릿), Windows
- Meta Quest + Quest Link
- 플러그인: OpenXR, OpenXRHandTracking, ConvAI(4.0.0-beta), MetaHumanCharacter, MetaHumanBodyTracker, MetaHumanLiveLink, ModelContextProtocol
