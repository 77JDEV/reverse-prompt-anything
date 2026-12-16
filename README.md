# reverse-prompt-anything

**Reverse-engineer any reference image into rich, production-ready AI image prompts.**

Drop any image — a portrait, 3D glass typography, product photo, isometric diorama, designer toy, or poster — and `reverse-prompt-anything` deconstructs it across **7 optical & material layers** (plus optional local HEX/aspect/luminance measurement) to produce:

1. **7-Layer Optical & Material Diagnosis** (aspect ratio, dominant HEX palette, key tone, lens & lighting breakdown)
2. **Clone Prompt** (65–130 words, production-grade detail reproducing mood, lighting, and micro-texture)
3. **Parameterized Template** (`[SUBJECT]`, `[TEXT]`, `[COLOR]`, `[MATERIAL]` slots for unlimited remixing)
4. **Tool-Specific Settings** (NanoBanana / Gemini Image, ChatGPT Image, Midjourney, Flux / ComfyUI)
5. **Drift-Prevention Guardrail** (5-point exit check: no unwanted skin pores, no missing signature anchors, no UI/text artifacts)

### What's new in v1.1

- **4-stage pipeline**: local measurement → **Essence & Signature Anchor Lock** (declares a medium mix ratio such as `2.5D anime-doll (7) : CG lighting (3)` and locks 3 must-keep visual traits) → 7-layer deconstruction → synthesis.
- **2.5D photorealism brake**: stylized or 2.5D references with strong sunlight or skin/fabric micro-detail get an explicit "not a photograph" lead, so NanoBanana / GPT Image stop drifting into live-action.
- **UI contamination guard**: screenshots with app/web overlays (search buttons, edit tags, zoom icons) get `no UI buttons, no search icon, no text, no watermark` in both the prompt and the negatives, plus advice to generate from text instead of Img2Img.
- **5-block output**: Diagnosis & Essence Lock / Clone / Template / Tool Notes / Guardrail.

> 한국어 안내: [README.ko.md](README.ko.md) | Companion project: [brief-anything](https://github.com/77JDEV/brief-anything)

---

## Quick Start

### Option A — Use in Claude Code, Codex, Antigravity, or Gemini Skills
Step-by-step per agent (or one paste-to-your-AI prompt): **[INSTALL_FOR_AI.md](INSTALL_FOR_AI.md)**

Copy or link this folder into your agent's skills directory (or upload the folder directly in **Gemini → Skills → Upload**):
```
reverse-prompt-anything/
├── SKILL.md
├── references/
│   └── 7-layer-rubric.md
└── scripts/
    └── analyze_image.py
```

### Option B — Optional Local Quantitative Pre-Scan
Run from the `reverse-prompt-anything/` skill root folder:
```bash
pip install pillow
python scripts/analyze_image.py path/to/reference.png
```
Returns JSON with EXIF-corrected resolution, nearest standard aspect ratio, top 5 HEX colors (transparent pixels excluded), brightness key, contrast, and heuristic warm/neutral/cool color bias.

---

## 7-Layer Deconstruction Architecture

| Layer | What It Extracts |
|---|---|
| 1. Subject & Medium | Photo vs 3D render vs product vs illustration, proportions & silhouette |
| 2. Material & Micro-Detail | Skin pores/peach fuzz/fabric weave OR glass bevels/bubbles/refraction/clay |
| 3. Pose & Scale Contrast | Gaze, micro-expression, frozen action, real-world scale hooks |
| 4. Camera & Depth | Framing, camera height, lens look (`85mm f/1.8`, ultra-wide, macro, isometric) |
| 5. Lighting & Shadows | 3-point light direction, softbox vs hard spot, color gels, Kelvin, contact shadows |
| 6. Environment & Palette | Seamless backdrop HEX, 2–3 tone palette discipline, grading mood |
| 7. Inferred Negatives | Purposeful exclusions keeping the image clean |

---

## License

MIT License — see [LICENSE](LICENSE).
