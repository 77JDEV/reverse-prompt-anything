---
name: reverse-prompt-anything
description: Reverse-engineer any reference image (portrait, 3D typography, 3D object, product, figurine, poster, UI) across 7 optical and material layers into production-grade Clone prompts, parameterized Template prompts, and tool-specific settings (NanoBanana, Midjourney, ChatGPT Image, Flux/ComfyUI).
---

# Reverse Prompt Anything

> Deconstruct any reference image into quantitative visual metrics (optional local script) + 7 optical/material layers, and synthesize rich, production-ready prompts (Clone, Parameterized Template, and tool-specific settings).
> See `references/7-layer-rubric.md` for visual cue mappings.

---

## 0. Core Principles
1. **Measured First, Estimated Explicitly**: Distinguish directly observed traits from optical estimates (e.g., describe lens look as `85mm f/1.8 shallow depth of field look` rather than guessing an unverified camera body).
2. **Anti-Slop Richness Gate**: Never output vague 1-line summaries or generic buzzwords (`masterpiece, best quality`). Every Clone and Template prompt must span **65–130 words** covering all 6 structural layers (Subject, Material/Micro-detail, Pose/Interaction, Environment/Palette, Lighting/Color Temp, Camera/Spec).
3. **Clean Negative Discipline**: Infer only purposeful exclusions that preserve the reference aesthetic (`no watermark, no extra props, no plastic skin, no faceted distortion`).

---

## 1. 4-Stage Reverse Engineering Pipeline

### Stage 1. Local Quantitative Analysis (Optional — auto-skipped in cloud/web chat)
When running locally with Python + Pillow available, run from the skill root directory (`reverse-prompt-anything/`):
```bash
python scripts/analyze_image.py "<path/to/image>"
```
Outputs EXIF-corrected resolution, nearest standard aspect ratio (`1:1`, `2:3`, `4:5`, `3:4`, `9:16`, `16:9`), top 5 dominant HEX colors (transparent pixels excluded), luminance key (`High-key` / `Mid-key` / `Low-key`), contrast, and heuristic warm/neutral/cool color bias.

### Stage 2. Essence & Signature Anchor Lock
Before deconstructing details, strip away surface traps:
1. **Ignore Caption/Surface Traps**: Do not default to `photorealistic` or `flat 2D` based on mood alone.
2. **Declare Medium Mix Ratio**: Explicitly state the blend ratio (e.g., `2.5D anime-doll proportions (7) : CG optical lighting (3)`, `live-action editorial (10)`, or `3D matte figurine (8) : studio optics (2)`).
3. **Lock 3 Signature Anchors**: Extract the 3 non-negotiable visual traits that define the reference (e.g., heart-shaped ahoge, diagonal sunbeams + halation bloom, two tiny cheek beauty marks) and enforce them across all generated prompts.

### Stage 3. 7-Layer Visual Deconstruction
Inspect the image across all 7 layers using `references/7-layer-rubric.md`:
1. **Subject & Medium**: Live photo vs 3D render (designer toy, figurine, isometric diorama, clay, glass typography) vs commercial product vs 2.5D/2D illustration.
2. **Material & Micro-Detail**: Skin pores, peach fuzz, stray hairs, fabric weave; OR poreless porcelain doll skin; OR glass bevels, air bubbles, internal fractures, prismatic dispersion, glossy plastic vs matte vinyl.
3. **Pose, Expression & Scale Contrast**: Gaze direction, facial micro-expression, frozen motion, prop interaction, real-world scale contrast (open palm, desk, egg carton).
4. **Camera, Angle & Depth**: Framing, camera height (knee/waist low-angle, eye-level, 90° flat-lay, isometric), estimated focal length & depth of field.
5. **Lighting & Shadows**: Key/fill/rim direction, softbox vs hard spotlight, color gels, contact shadows, caustics, dappled leaf/window shadows, halation bloom, Kelvin temperature.
6. **Environment & Color Palette**: Seamless backdrop (with measured HEX if available) vs natural framing, 2–3 dominant tones, grading mood.
7. **Inferred Negatives**: Visual clutter or UI artifacts intentionally absent from the reference.

### Stage 4. Synthesis, Photorealism Brake & 5-Block Guardrail
If a companion prompt-engineering skill (such as `visual-prompt-master`) is installed, automatically pull its material/portrait vocabulary to enrich micro-texture and optical phrasing.

- **2.5D / Illustration Photorealism Brake & Skin Rule Separation**: Apply `natural pores, peach fuzz` only to live-action portraits. When a 2.5D or stylized illustration features strong sunlight or micro-detail, prepend `"This is NOT a photograph. Render strictly as a ..."` to NanoBanana/GPT Image prompts and enforce `poreless porcelain skin` / `no photographic skin pores` (for subject-replacement mode, keep `Keep exact face/identity unchanged` first and place the style brake immediately after).
- **Screenshot UI Overlay Guard (Conditional)**: Only when the input is an image overlaid with app/web viewer UI (search buttons, edit tags, zoom icons)—not a UI design target itself—inject `no UI buttons, no search icon, no text, no watermark` into both positive constraints and Negatives, and advise text-only generation over Img2Img reference.
- **Stage 1 Skip Estimation Rule**: If Stage 1 is skipped (e.g., cloud/web chat), mark optical values such as color temperature as estimates (e.g., `estimated ~5200K daylight`).

Output in this exact **5-Block** structure:
1. **Reverse Diagnosis & Essence Lock** — medium mix ratio, 3 signature anchors (in subject-replacement mode, lock lighting/composition/backdrop anchors instead of original subject traits), compact 7-layer table + measured HEX/aspect ratio.
2. **Clone Prompt (English)** — 65–130 words faithfully reproducing the reference lighting, composition, material, and mood.
3. **Parameterized Template** — reusable version with `[SUBJECT]`, `[TEXT]`, `[COLOR]`, `[MATERIAL]` slots.
4. **Tool-Specific Notes** — NanoBanana/ChatGPT natural language note (with `Keep exact face/identity unchanged` first in subject-replacement mode), Midjourney/Niji flags (`--ar`, `--style raw`, or `--niji 6 --style raw` for 2.5D), and ComfyUI/Flux Negative block.
5. **Drift-Prevention Guardrail (5-Point Exit Check)** — `What` / `Input` / `Don't` / `Output` / `Exit 3-Check` (aligned with the target medium and active anchors—verify skin/material fidelity, locked anchors, and zero unwanted UI/text artifacts).
