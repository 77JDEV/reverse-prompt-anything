# reverse-prompt-anything (한국어)

**어떤 레퍼런스 이미지든 7층 광학·재질 역공학으로 고밀도 프롬프트를 역산 추출하는 공용 AI 스킬.**

실사 인물, 3D 유리 타이포, 제품 사진, 아이소메트릭 디오라마, 3D 피규어/아바타 등 이미지 1장만 던지면:
1. **정량 실측 (로컬 선택)**: 해상도·표준 비율(`3:4`/`4:5`/`9:16`/`1:1`)·상위 HEX 5색·하이키/로우키·색온도(`K`) 자동 추출
2. **7층 광학·조형 역추정**: 피사체 → 재질/미세결함 → 포즈/스케일 대비 → 카메라/렌즈/심도 → 3점 조명/그림자 → 배경/팔레트 → 제외 요소(Negative)
3. **고밀도 3종 출력**: 재현본(Clone) · 가변 템플릿(`[SUBJECT]`/`[TEXT]`/`[COLOR]`) · 툴별 최적화(NanoBanana / ChatGPT / Midjourney / ComfyUI·Flux)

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
