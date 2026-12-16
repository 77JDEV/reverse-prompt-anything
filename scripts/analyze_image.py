#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
reverse-prompt-anything — Local Quantitative Image Analyzer
Extracts EXIF-corrected resolution, aspect ratio, top 5 dominant HEX colors (excluding
transparent pixels), brightness/contrast tone, and heuristic warm/neutral/cool color bias.
"""
import sys
import json
from pathlib import Path
from PIL import Image, ImageOps, ImageStat

STANDARD_RATIOS = [
    ("1:1", 1.0),
    ("4:5", 4 / 5),
    ("3:4", 3 / 4),
    ("2:3", 2 / 3),
    ("9:16", 9 / 16),
    ("5:4", 5 / 4),
    ("4:3", 4 / 3),
    ("3:2", 3 / 2),
    ("16:9", 16 / 9),
    ("21:9", 21 / 9),
]


def nearest_aspect(w: int, h: int) -> str:
    r = w / h
    best = min(STANDARD_RATIOS, key=lambda item: abs(item[1] - r))
    return best[0]


def analyze(image_path: str) -> dict:
    p = Path(image_path)
    if not p.is_file():
        raise FileNotFoundError(f"Image not found: {image_path}")

    with Image.open(p) as raw_im:
        fmt = raw_im.format or p.suffix.lstrip(".").upper()
        im = ImageOps.exif_transpose(raw_im)
        orig_w, orig_h = im.size

        small = im.convert("RGBA")
        small.thumbnail((200, 200))

        # Filter out transparent pixels (alpha < 128) so cutout PNGs do not bias metrics
        opaque_pixels = [(r, g, b) for (r, g, b, a) in small.getdata() if a >= 128]
        total_px = len(opaque_pixels)
        has_transparency = total_px < (small.width * small.height)
        if not opaque_pixels:
            opaque_pixels = [(r, g, b) for (r, g, b, _) in small.getdata()]
            total_px = len(opaque_pixels) or 1

        # Build an opaque RGB image from valid pixels for palette & stats
        side = max(1, int(total_px ** 0.5))
        sample_im = Image.new("RGB", (side, max(1, (total_px + side - 1) // side)))
        padded = opaque_pixels + [opaque_pixels[-1]] * (sample_im.width * sample_im.height - total_px)
        sample_im.putdata(padded)

        # 1. Dominant 5 HEX colors via adaptive quantization
        pal_im = sample_im.quantize(colors=8, method=Image.Quantize.MEDIANCUT)
        palette = pal_im.getpalette()
        counts = sorted(pal_im.getcolors() or [], reverse=True)
        pal_total = sum(c for c, _ in counts) or 1
        top_colors = []
        for cnt, idx in counts[:5]:
            r, g, b = palette[idx * 3 : idx * 3 + 3]
            top_colors.append({
                "hex": f"#{r:02X}{g:02X}{b:02X}",
                "rgb": [r, g, b],
                "ratio_pct": round(cnt * 100.0 / pal_total, 1),
            })

        # 2. Brightness & contrast (opaque pixels only)
        gray = sample_im.convert("L")
        gstat = ImageStat.Stat(gray)
        mean_luma = gstat.mean[0]
        std_luma = gstat.stddev[0]

        if mean_luma >= 180:
            key_tone = "High-key (bright / airy studio)"
        elif mean_luma <= 75:
            key_tone = "Low-key (dark / moody / dramatic)"
        else:
            key_tone = "Mid-key (balanced natural exposure)"

        if std_luma >= 68:
            contrast_label = "High contrast"
        elif std_luma <= 38:
            contrast_label = "Low / soft muted contrast"
        else:
            contrast_label = "Medium natural contrast"

        # 3. Heuristic color-temperature bias (not calibrated Kelvin measurement)
        cstat = ImageStat.Stat(sample_im)
        mr, mg, mb = cstat.mean[:3]
        rb_diff = mr - mb
        if rb_diff >= 18:
            temp_label = "Warm-leaning (golden / amber bias, heuristic)"
        elif rb_diff <= -12:
            temp_label = "Cool-leaning (icy / blue bias, heuristic)"
        else:
            temp_label = "Neutral daylight-leaning (heuristic)"

    return {
        "file": str(p),
        "format": fmt,
        "resolution": f"{orig_w}x{orig_h}",
        "aspect_ratio": nearest_aspect(orig_w, orig_h),
        "orientation": "vertical" if orig_h > orig_w else ("horizontal" if orig_w > orig_h else "square"),
        "transparent_pixels_excluded": has_transparency,
        "luma_mean": round(mean_luma, 1),
        "luma_stddev": round(std_luma, 1),
        "key_tone": key_tone,
        "contrast": contrast_label,
        "color_bias_heuristic": temp_label,
        "dominant_colors": top_colors,
    }


def main():
    if len(sys.argv) < 2:
        print("Usage: python -X utf8 analyze_image.py <image_path>", file=sys.stderr)
        sys.exit(2)
    result = analyze(sys.argv[1])
    print(json.dumps(result, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
