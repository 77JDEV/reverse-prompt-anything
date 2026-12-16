# reverse-prompt-anything

**Reverse-engineer any reference image into rich, production-ready AI image prompts.**

Drop any image — a portrait, 3D glass typography, product photo, isometric diorama, designer toy, or poster — and `reverse-prompt-anything` deconstructs it across **7 optical & material layers** (plus optional local HEX/aspect/luminance measurement) to produce:

1. **7-Layer Optical & Material Diagnosis** (aspect ratio, dominant HEX palette, key tone, lens & lighting breakdown)
2. **Clone Prompt** (65–130 words, production-grade detail reproducing mood, lighting, and micro-texture)
3. **Parameterized Template** (`[SUBJECT]`, `[TEXT]`, `[COLOR]`, `[MATERIAL]` slots for unlimited remixing)
4. **Tool-Specific Settings** (NanoBanana / Gemini Image, ChatGPT Image, Midjourney, Flux / ComfyUI)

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
