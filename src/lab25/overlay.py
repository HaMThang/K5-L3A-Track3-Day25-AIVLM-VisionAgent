"""Bước 6 — Visual overlay: Gold box (xanh lá) + Predicted box (đỏ)."""
from __future__ import annotations

from pathlib import Path

from PIL import Image, ImageDraw, ImageFont, ImageOps

GOLD_COLOR = (0, 200, 0)
PRED_COLOR = (230, 0, 0)


def norm1000_to_pixels(box, img_w: int, img_h: int) -> list[int]:
    """[xmin, ymin, xmax, ymax] 0–1000 -> pixel của ảnh kích thước (img_w, img_h)."""
    x1, y1, x2, y2 = map(float, box)

    def _px(v: float, size: int) -> int:
        return int(round(min(1000.0, max(0.0, v)) / 1000.0 * size))

    return [_px(x1, img_w), _px(y1, img_h), _px(x2, img_w), _px(y2, img_h)]


def draw_overlay(image_path, gold_box, pred_box, out_path, caption: str = "") -> Path:
    """Vẽ gold (xanh lá) và pred (đỏ) lên ảnh gốc, lưu PNG vào out_path.

    - gold_box / pred_box: box 0–1000 hoặc None (bỏ qua box None).
    - Độ dày nét tỉ lệ với kích thước ảnh (≥ 3 px), có nhãn "GOLD"/"PRED".
    - caption (tuỳ chọn) in ở góc trên trái trên nền đen.
    """
    with Image.open(image_path) as src:
        im = ImageOps.exif_transpose(src).convert("RGB")
    w, h = im.size
    draw = ImageDraw.Draw(im)
    width = max(3, round(min(w, h) / 200))
    font_size = max(14, round(min(w, h) / 30))
    try:
        font = ImageFont.truetype("DejaVuSans-Bold.ttf", font_size)
    except OSError:
        try:
            font = ImageFont.truetype("arial.ttf", font_size)
        except OSError:
            font = ImageFont.load_default()

    def _label(x: int, y: int, text: str, color) -> None:
        l, t, r, b = draw.textbbox((0, 0), text, font=font)
        tw, th = r - l, b - t
        ty = y - th - 2 * width if y - th - 2 * width >= 0 else y + width  # nhãn phía trên box, sát mép thì vào trong
        draw.rectangle([x, ty, x + tw + 2 * width, ty + th + 2 * width], fill=color)
        draw.text((x + width - l, ty + width - t), text, fill=(255, 255, 255), font=font)

    for box, color, name in ((gold_box, GOLD_COLOR, "GOLD"), (pred_box, PRED_COLOR, "PRED")):
        if not box:
            continue
        x1, y1, x2, y2 = norm1000_to_pixels(box, w, h)
        draw.rectangle([x1, y1, x2, y2], outline=color, width=width)
        _label(x1, y1, name, color)

    if caption:
        l, t, r, b = draw.textbbox((0, 0), caption, font=font)
        pad = width
        draw.rectangle([0, 0, r - l + 2 * pad, b - t + 2 * pad], fill=(0, 0, 0))
        draw.text((pad - l, pad - t), caption, fill=(255, 255, 255), font=font)

    out_path = Path(out_path)
    out_path.parent.mkdir(parents=True, exist_ok=True)
    im.save(out_path, format="PNG")
    return out_path
