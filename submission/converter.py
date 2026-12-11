"""converter.py — quy đổi box thô của model về chuẩn DUY NHẤT của Lab 25:
[xmin, ymin, xmax, ymax] trong hệ 0–1000.

Hai hằng số bên dưới phải khớp `inferred_scale` / `inferred_order` trong convention_probe.json.
Script chấm của TA import file này và kiểm tra nó khớp với convention_probe.json.
"""

# Quy ước toạ độ của Qwen3-VL-4B trên endpoint của nhóm.
# Giá trị hiện tại theo tài liệu Qwen3-VL (0–1000, xyxy). Sau khi chạy
# `python src/run_lab.py probe`, đối chiếu với convention_probe.json -> inferred_scale /
# inferred_order; nếu số đo khác thì sửa theo số đo rồi chạy lại probe.
INFERRED_SCALE = "norm1000"  # "norm1000" | "relative01" | "absolute_pixels"
INFERRED_ORDER = "xyxy"  # "xyxy" | "yxyx"

_SCALES = ("norm1000", "relative01", "absolute_pixels")
_ORDERS = ("xyxy", "yxyx")


def _clip(v: float) -> float:
    return min(1000.0, max(0.0, v))


def to_standard_box(raw_box, img_w, img_h):
    """raw_box (4 số theo quy ước của model) -> [xmin, ymin, xmax, ymax] 0–1000 (float).

    - Đổi thứ tự trục theo INFERRED_ORDER, đổi thang đo theo INFERRED_SCALE
      (absolute_pixels: chia cho img_w / img_h rồi × 1000).
    - Sắp xếp lại để xmin <= xmax, ymin <= ymax; clip vào [0, 1000].
    - Làm tròn 1 chữ số thập phân (giống probe.convert_with).
    """
    if raw_box is None or len(raw_box) != 4:
        raise ValueError(f"raw_box phải có đúng 4 số, nhận: {raw_box!r}")
    a, b, c, d = (float(v) for v in raw_box)

    # 1) Thứ tự trục -> x1, y1, x2, y2
    if INFERRED_ORDER == "xyxy":
        x1, y1, x2, y2 = a, b, c, d
    elif INFERRED_ORDER == "yxyx":
        y1, x1, y2, x2 = a, b, c, d
    else:
        raise ValueError(f"INFERRED_ORDER phải thuộc {_ORDERS}, nhận: {INFERRED_ORDER!r}")

    # 2) Thang đo -> 0–1000
    if INFERRED_SCALE == "norm1000":
        sx = sy = 1.0
    elif INFERRED_SCALE == "relative01":
        sx = sy = 1000.0
    elif INFERRED_SCALE == "absolute_pixels":
        # Dùng processed_image_wh của server (ảnh sau resize), không dùng kích thước ảnh gốc.
        if not img_w or not img_h or img_w <= 0 or img_h <= 0:
            raise ValueError(f"absolute_pixels cần img_w, img_h > 0, nhận: {img_w!r}, {img_h!r}")
        sx, sy = 1000.0 / float(img_w), 1000.0 / float(img_h)
    else:
        raise ValueError(f"INFERRED_SCALE phải thuộc {_SCALES}, nhận: {INFERRED_SCALE!r}")
    x1, x2, y1, y2 = x1 * sx, x2 * sx, y1 * sy, y2 * sy

    # 3) Sửa góc đảo + clip vào [0, 1000]
    xmin, xmax = sorted((_clip(x1), _clip(x2)))
    ymin, ymax = sorted((_clip(y1), _clip(y2)))
    return [round(xmin, 1), round(ymin, 1), round(xmax, 1), round(ymax, 1)]
