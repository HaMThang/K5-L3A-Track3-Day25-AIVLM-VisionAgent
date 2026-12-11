"""Bước 6 — Visual overlay: Gold box (xanh lá) + Predicted box (đỏ)."""
from __future__ import annotations

from pathlib import Path

from PIL import Image, ImageDraw, ImageFont, ImageOps

GOLD_COLOR = (0, 200, 0)
PRED_COLOR = (230, 0, 0)


def norm1000_to_pixels(box, img_w: int, img_h: int) -> list[int]:
    """[xmin, ymin, xmax, ymax] 0–1000 -> pixel của ảnh kích thước (img_w, img_h)."""
    x1, y1, x2, y2 = map(float, box)
    return [
        round(x1 * img_w / 1000.0),
        round(y1 * img_h / 1000.0),
        round(x2 * img_w / 1000.0),
        round(y2 * img_h / 1000.0),
    ]


def draw_overlay(image_path, gold_box, pred_box, out_path, caption: str = "") -> Path:
    """Vẽ gold (xanh lá) và pred (đỏ) lên ảnh gốc, lưu PNG vào out_path.

    - gold_box / pred_box: box 0–1000 hoặc None (bỏ qua box None).
    - Độ dày nét tỉ lệ với kích thước ảnh (≥ 3 px), có nhãn "GOLD"/"PRED".
    - caption (tuỳ chọn) in ở góc trên trái trên nền đen.
    """
    with Image.open(image_path) as raw_im:
        im = ImageOps.exif_transpose(raw_im).convert("RGB")
    img_w, img_h = im.size
    draw = ImageDraw.Draw(im)
    width = max(3, round(min(img_w, img_h) / 150))
    font = ImageFont.load_default()

    def _draw_labeled_box(box, color, label: str) -> None:
        if box is None:
            return
        x1, y1, x2, y2 = norm1000_to_pixels(box, img_w, img_h)
        draw.rectangle([x1, y1, x2, y2], outline=color, width=width)
        ty = max(0, y1 - 14)
        bbox = draw.textbbox((x1, ty), label, font=font)
        draw.rectangle([bbox[0] - 2, bbox[1] - 1, bbox[2] + 2, bbox[3] + 1], fill=color)
        draw.text((x1, ty), label, fill=(255, 255, 255), font=font)

    _draw_labeled_box(gold_box, GOLD_COLOR, "GOLD")
    _draw_labeled_box(pred_box, PRED_COLOR, "PRED")

    if caption:
        bbox = draw.textbbox((4, 4), caption, font=font)
        draw.rectangle([bbox[0] - 2, bbox[1] - 2, bbox[2] + 4, bbox[3] + 2], fill=(0, 0, 0))
        draw.text((4, 4), caption, fill=(255, 255, 255), font=font)

    out_path = Path(out_path)
    out_path.parent.mkdir(parents=True, exist_ok=True)
    im.save(out_path, format="PNG")
    return out_path
