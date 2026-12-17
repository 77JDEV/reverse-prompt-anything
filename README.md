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

## Showcase (Text-Only Prompts, Zero Reference Image)

Every image below was generated purely from **text prompts** produced by `reverse-prompt-anything` (using Gemini NanoBanana 3, with **zero image attachment**).

### 1. Material & Optical Lock — `[SUBJECT]` Slot Swap (`Cat → Owl`)
Keep the exact micro-grooved frosted glass ribs, cool blue-gray studio backdrop, and right-edge prismatic chromatic dispersion locked while swapping only the subject slot:

| Base Extracted Prompt (`Cat Bust`) | Same Template, Subject Swapped (`Owl Bust`) |
| :---: | :---: |
| ![Frosted Ribbed Cat Bust](assets/showcase-cat-ribbed.jpg) | ![Frosted Ribbed Owl Bust](assets/showcase-owl-ribbed.jpg) |

<details>
<summary>View exact prompts used (Cat → Owl)</summary>

**Cat Bust (Base)**
```text
Create a vertical 3:4 studio 3D render of a stylized cat bust in a three-quarter view facing left against a smooth, matte cool blue-gray studio background. The entire sculpture is formed from ultra-fine, densely packed concentric topographic ribs and micro-grooved translucent frosted glass layers that flow continuously along the anatomical curvature of the head, cheeks, neck, and chest. The cat has narrow, gently closed pupil-less frosted white eyes, delicate thin translucent white whiskers extending to the left, and a subtle touch of translucent hot-pink tint on the nose tip. The front and center of the face remain luminous matte frosted white, while intense holographic prismatic chromatic dispersion—neon magenta, cyan, lime green, fiery orange-red, and deep glossy black specular bands—concentrates along the inner right ear, right cheek, and the curving contour ridges down the back of the neck and right shoulder. Soft diffused studio lighting, razor-sharp micro-ridge fidelity, uninterrupted ribbed surface, no text, no letters, no watermark.
```

**Owl Bust (Subject Swapped)**
```text
Create a vertical 3:4 studio 3D render of a stylized owl bust in a three-quarter view facing left against a smooth, matte cool blue-gray studio background. The entire sculpture is formed from ultra-fine, densely packed concentric topographic ribs and micro-grooved translucent frosted glass layers that flow continuously along the anatomical curvature of the head, facial disc, feathered ear tufts, neck, and chest. The owl has narrow, gently closed pupil-less frosted white eyes, finely sculpted layered frosted brow ridges, and a subtle touch of translucent hot-pink tint on the small curved beak tip. The front and center of the face remain luminous matte frosted white, while intense holographic prismatic chromatic dispersion—neon magenta, cyan, lime green, fiery orange-red, and deep glossy black specular bands—concentrates along the inner right ear tuft, right cheek, and the curving contour ridges down the back of the neck and right wing shoulder. Soft diffused studio lighting, razor-sharp micro-ridge fidelity, uninterrupted ribbed surface, no text, no letters, no watermark.
```
</details>

### 2. Complex Optics — Blown Dichroic Glass & Floor Caustics
Deconstructing internal double refraction, thin rim highlights, and diagonal architectural daylight caustics into a clean standalone prompt:

<p align="center">
  <img src="assets/showcase-dichroic-spiral.jpg" alt="Dichroic Blown Glass Spiral" width="420" />
</p>

<details>
<summary>View exact prompt used (Dichroic Glass Spiral)</summary>

```text
Create a vertical 3:4 studio architectural photograph of a translucent blown dichroic glass sculpture standing on a glossy white surface in a bright minimalist white architectural corner with a clean vertical wall seam behind it. The abstract sculpture rises from a thick, rounded teardrop-shaped glass base resting directly on the floor, spiraling upward into wide, thin, overlapping flared glass ribbon planes that twist and layer over one another to a delicate curved peak. The clear iridescent glass shifts color smoothly with viewing angle and internal double refraction: vibrant magenta transitioning into electric cyan-blue at the bulbous base, glowing amber-gold, violet, and peach-coral along the middle overlapping folds, and cool translucent aqua-cyan at the top crest, with crisp thin rim highlights along every glass edge. Strong diagonal natural sunlight enters from the upper right toward the lower left, casting clean soft architectural shadows across the white corner walls and projecting vivid magenta, cyan, and amber chromatic caustics and crisp reflections onto the glossy white floor. Shot on a 70mm studio product lens, high-key clean daylight exposure, physically accurate refraction and dispersion, sharp focus from base to peak, no text, no watermark.
```
</details>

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
