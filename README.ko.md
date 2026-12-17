# reverse-prompt-anything (한국어)

**어떤 레퍼런스 이미지든 7층 광학·재질 역공학으로 고밀도 프롬프트를 역산 추출하는 공용 AI 스킬.**

실사 인물, 3D 유리 타이포, 제품 사진, 아이소메트릭 디오라마, 3D 피규어/아바타 등 이미지 1장만 던지면:
1. **정량 실측 (로컬 선택)**: 해상도·표준 비율(`3:4`/`4:5`/`9:16`/`1:1`)·상위 HEX 5색·하이키/로우키·색온도(`K`) 자동 추출
2. **7층 광학·조형 역추정**: 피사체 → 재질/미세결함 → 포즈/스케일 대비 → 카메라/렌즈/심도 → 3점 조명/그림자 → 배경/팔레트 → 제외 요소(Negative)
3. **고밀도 3종 출력**: 재현본(Clone) · 가변 템플릿(`[SUBJECT]`/`[TEXT]`/`[COLOR]`) · 툴별 최적화(NanoBanana / ChatGPT / Midjourney / ComfyUI·Flux)
4. **이탈 방지 가드레일**: 원치 않는 피부 모공·빠진 시그니처 앵커·UI/글자 잔재가 없는지 5항목으로 마지막 점검

### v1.1 변경사항

- **4단계 파이프라인**: 로컬 실측 → **본질·시그니처 앵커 고정**(매체 혼합 비율 선언, 예: `2.5D 인형 비율(7) : CG 조명(3)` / 꼭 지킬 시각 특징 3개 고정) → 7층 해부 → 합성.
- **2.5D 실사 브레이크**: 햇빛이 강하거나 피부·천 질감이 섬세한 2.5D·일러스트 레퍼런스엔 "사진이 아님"을 앞에 박아 NanoBanana·GPT 이미지가 실사로 새는 걸 막습니다.
- **UI 오염 차단**: 검색 버튼·편집 태그·확대 아이콘이 찍힌 스크린샷이면 본문과 Negative 양쪽에 `no UI buttons, no search icon, no text, no watermark`를 넣고, Img2Img 대신 텍스트 생성을 권합니다.
- **5블록 출력**: 진단·본질 고정 / 재현본 / 템플릿 / 툴별 노트 / 가드레일.

> 영문 문서: [README.md](README.md) | 자매 프로젝트: [brief-anything](https://github.com/77JDEV/brief-anything)

---

## 쇼케이스 (이미지 첨부 0%, 순수 텍스트 프롬프트 결과)

아래 이미지는 모두 `reverse-prompt-anything`으로 역산한 **순수 텍스트 프롬프트만**을 사용해 생성한 결과입니다 (Gemini NanoBanana 3, **레퍼런스 이미지 미첨부**).

### 1. 재질·광학 고정 — `[SUBJECT]` 슬롯 치환 (`고양이 → 올빼미`)
초미세 등고선 리브 프로스트 유리 질감, 쿨 블루-그레이 배경, 우측 엣지에 집중된 프리즘 분산은 그대로 고정한 채 피사체 슬롯만 교체한 비교입니다:

| 기준 추출 프롬프트 (`고양이 흉상`) | 동일 템플릿, 피사체만 치환 (`올빼미 흉상`) |
| :---: | :---: |
| ![프로스트 리브 고양이 흉상](assets/showcase-cat-ribbed.jpg) | ![프로스트 리브 올빼미 흉상](assets/showcase-owl-ribbed.jpg) |

<details>
<summary>실제 사용된 프롬프트 전문 보기 (고양이 → 올빼미)</summary>

**고양이 흉상 (기준)**
```text
Create a vertical 3:4 studio 3D render of a stylized cat bust in a three-quarter view facing left against a smooth, matte cool blue-gray studio background. The entire sculpture is formed from ultra-fine, densely packed concentric topographic ribs and micro-grooved translucent frosted glass layers that flow continuously along the anatomical curvature of the head, cheeks, neck, and chest. The cat has narrow, gently closed pupil-less frosted white eyes, delicate thin translucent white whiskers extending to the left, and a subtle touch of translucent hot-pink tint on the nose tip. The front and center of the face remain luminous matte frosted white, while intense holographic prismatic chromatic dispersion—neon magenta, cyan, lime green, fiery orange-red, and deep glossy black specular bands—concentrates along the inner right ear, right cheek, and the curving contour ridges down the back of the neck and right shoulder. Soft diffused studio lighting, razor-sharp micro-ridge fidelity, uninterrupted ribbed surface, no text, no letters, no watermark.
```

**올빼미 흉상 (피사체 슬롯 치환)**
```text
Create a vertical 3:4 studio 3D render of a stylized owl bust in a three-quarter view facing left against a smooth, matte cool blue-gray studio background. The entire sculpture is formed from ultra-fine, densely packed concentric topographic ribs and micro-grooved translucent frosted glass layers that flow continuously along the anatomical curvature of the head, facial disc, feathered ear tufts, neck, and chest. The owl has narrow, gently closed pupil-less frosted white eyes, finely sculpted layered frosted brow ridges, and a subtle touch of translucent hot-pink tint on the small curved beak tip. The front and center of the face remain luminous matte frosted white, while intense holographic prismatic chromatic dispersion—neon magenta, cyan, lime green, fiery orange-red, and deep glossy black specular bands—concentrates along the inner right ear tuft, right cheek, and the curving contour ridges down the back of the neck and right wing shoulder. Soft diffused studio lighting, razor-sharp micro-ridge fidelity, uninterrupted ribbed surface, no text, no letters, no watermark.
```
</details>

### 2. 고난도 광학 — 다이크로익 블로운 글라스 & 바닥 커스틱스
내부 이중 굴절, 얇은 림 하이라이트, 대각선 건축 자연광과 바닥 색수차 커스틱스를 순수 텍스트 프롬프트로 재현한 사례입니다:

<p align="center">
  <img src="assets/showcase-dichroic-spiral.jpg" alt="다이크로익 유리 나선 조각" width="420" />
</p>

<details>
<summary>실제 사용된 프롬프트 전문 보기 (다이크로익 유리 나선)</summary>

```text
Create a vertical 3:4 studio architectural photograph of a translucent blown dichroic glass sculpture standing on a glossy white surface in a bright minimalist white architectural corner with a clean vertical wall seam behind it. The abstract sculpture rises from a thick, rounded teardrop-shaped glass base resting directly on the floor, spiraling upward into wide, thin, overlapping flared glass ribbon planes that twist and layer over one another to a delicate curved peak. The clear iridescent glass shifts color smoothly with viewing angle and internal double refraction: vibrant magenta transitioning into electric cyan-blue at the bulbous base, glowing amber-gold, violet, and peach-coral along the middle overlapping folds, and cool translucent aqua-cyan at the top crest, with crisp thin rim highlights along every glass edge. Strong diagonal natural sunlight enters from the upper right toward the lower left, casting clean soft architectural shadows across the white corner walls and projecting vivid magenta, cyan, and amber chromatic caustics and crisp reflections onto the glossy white floor. Shot on a 70mm studio product lens, high-key clean daylight exposure, physically accurate refraction and dispersion, sharp focus from base to peak, no text, no watermark.
```
</details>

---

## 설치 및 사용법
- **AI에게 맡기기**: 에이전트별 설치법과 붙여넣기 한 줄 프롬프트는 [INSTALL_FOR_AI.md](INSTALL_FOR_AI.md)에 있습니다.
- **AI 코딩/에이전트 도구**: 이 폴더를 스킬 디렉토리에 복사하거나 정션으로 연결하면 즉시 인식됩니다.
- **Gemini 웹/데스크톱 앱**: `스킬 → 만들기 → 업로드하기 → 폴더`에서 이 폴더를 그대로 올리면 `@reverse-prompt-anything`으로 바로 사용할 수 있습니다.
- **로컬 정량 분석 스크립트(선택)** — 스킬 폴더(`reverse-prompt-anything/`) 루트에서 실행:
  ```bash
  pip install pillow
  python scripts/analyze_image.py "이미지경로.png"
  ```

---

## 라이선스
MIT License — [LICENSE](LICENSE) 참조.
