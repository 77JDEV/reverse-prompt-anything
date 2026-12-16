# 7층 광학 · 조형 역산 판별 가이드 (`reverse-prompt-anything`)

이미지에서 프롬프트를 역산할 때 감으로 찍지 않고 **시각적 단서 → 정확한 프롬프트 용어**로 매핑하는 기준표.

---

## 1. 렌즈 & 원근 판별 단서
| 이미지 속 시각 단서 | 역산 키워드 |
|---|---|
| 배경이 크리미하게 날아가고 얼굴 왜곡 없음, 귀가 살짝 작게 보임 | `85mm f/1.8 portrait lens, shallow depth of field` |
| 카메라 쪽 발·신발·손이 과장되게 크고 배경 선이 강하게 모임 | `ultra wide angle lens, low angle from knee/floor level` |
| 유리 기포·피부 모공·직물 실올·물방울이 화면을 꽉 채움 | `macro lens, extreme close-up, razor-sharp micro-texture` |
| 모든 면이 평행하고 소실점이 거의 없는 45도 미니어처 뷰 | `3D square isometric view, subtle tilt-shift depth of field` |
| 위에서 수직 90도로 내려다본 정갈한 배열 | `top-down flat-lay studio photograph, 90-degree overhead` |
| 피사체 전체(모자 챙~어깨)가 또렷하고 배경만 단색 | `85mm f/4-f/5.6 studio lens, crisp edge-to-edge focus` |

---

## 2. 조명 & 그림자 경계 판별 단서
| 그림자 · 하이라이트 단서 | 역산 키워드 |
|---|---|
| 그림자 경계가 흐릿하고 부드럽게 사라짐 | `soft diffused studio softbox lighting, clean falloff` |
| 그림자 경계가 칼같이 선명하고 대비가 강함 | `hard directional studio spotlight, high-contrast shadows` |
| 인물 윤곽선(어깨·볼·머리카락)에 얇은 빛 테두리가 빛남 | `subtle rim lighting from rear-side softbox for separation` |
| 얼굴/배경에 붉은빛·주황빛·파란빛 원색 광원이 물듦 | `dramatic color-gel studio lighting, warm amber/crimson spotlight` |
| 피부나 바닥에 나뭇잎·창틀 무늬 그림자가 드리움 | `dappled natural leaf shadows / window-frame sunlight shadows` |
| 바닥과 오브젝트 맞닿는 틈에만 짙고 좁은 그림자 | `soft ambient occlusion and grounded contact shadows` |
| 투명 물체 뒤나 바닥에 물결치듯 밝은 빛 무늬가 맺힘 | `caustic light patterns, prismatic rainbow light dispersion` |

---

## 3. 재질 & 표면 마감 판별 단서
- **⚠️ 매체 경계 절대 규칙 (2D 선화 vs 3D CG 렌더 혼동 금지)**:
  - 원본에 잉크/연필 외곽선(lineart)과 붓터치가 없다면 **절대 `digital painting`, `painted`, `illustration`을 쓰지 않는다** (쓰는 순간 2D 애니메이션 선화로 뭉개짐).
  - 대신 `3D CG studio render, matte porcelain-smooth figurine / stylized 3D sculpt, Octane Render / Unreal Engine 5, deep smooth ambient occlusion, zero 2D lineart, zero brush strokes`로 명시한다.
- **⚠️ 좌우 방향 고정 규칙**: 비대칭 요소(귀·헤어핀·매력점·소품·광원)는 모호한 `left/right` 대신 반드시 **`viewer's left` / `viewer's right`** 로 적는다.
- **실사 피부**: 모공·솜털·잔머리·자연 유분기 → `natural skin pores, subtle peach fuzz, stray hairs, natural skin sheen, micro imperfections`
- **3D 디자이너 토이/바이닐**: 모공 없이 매끄럽고 은은한 반광 → `smooth matte vinyl-like stylized skin, subtle micro-texture, no pores, soft rounded edges`
- **3D 매트 클레이**: 빛 반사 거의 없고 부드러운 점토 질감 → `matte clay material, plump rounded geometry, soft ambient occlusion`
- **유리/얼음/크리스탈**: 두께감 있는 테두리 굴절 + 내부 기포/균열 → `thick crystal-clear beveled glass/ice, internal air bubbles, subtle fractures, specular highlights`
- **글로시 인플레이트 플라스틱**: 풍선처럼 부풀고 선명한 흰 하이라이트 → `inflated glossy plastic, plump rounded edges, high specular reflection`
- **직물/패션**: 실올·재봉선·자연 주름 → `visible fabric weave, crisp stitching, natural folds and draping`

---

## 4. 색온도(Kelvin) 추정 기준
- **따뜻한 황금빛/노을/촛불 (`3200K~4200K`)**: `warm golden hour light`, `amber glow`
- **자연 중립 스튜디오 (`5000K~5200K`)**: `neutral studio daylight at 5000K`
- **선명하고 차가운 주광/피트니스/얼음 (`5600K~6500K`)**: `crisp cool daylight around 5600K`, `icy cool color palette`

---

## 5. 해부학적 미세 표정 역산 가이드 (Anatomical Micro-Expression Bridge)
인물 이미지의 표정을 단순 감정 형용사(`happy`, `sad`, `angry`)로 뭉개지 않고 **눈썹·눈꺼풀·광대·입매 근육 단위**로 역산해 프롬프트 품질을 높인다:

| 감정 무드 | 해부학적 역산 키워드 (근육 단위) |
|---|---|
| **절제된 미소 / 자신감** | `subtle upward curve at mouth corners, relaxed lower eyelids, soft catchlight in eyes, level chin` |
| **장난기 / 도발 / 뾰로통** | `playful pursed lips, slight sideways eye glance, softly squinted lower lids, subtle asymmetry` |
| **진지함 / 비저너리** | `neutral relaxed brows, steady focused gaze slightly off-camera, closed calm lips, composed jawline` |
| **권태 / 시크 / 데드팬** | `half-lidded relaxed eyelids, flat neutral mouth, slightly tilted chin, unimpressed calm stare` |
| **놀람 / 긴장 / 감동** | `gently raised inner eyebrows, widened upper eyelids, slightly parted lips, subtle tension around nostrils` |
| **분노 / 결의 / 강렬함** | `knitted lowered inner brows, narrowed intense eyes, subtly tensed jaw, firm closed lips` |
