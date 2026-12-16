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
