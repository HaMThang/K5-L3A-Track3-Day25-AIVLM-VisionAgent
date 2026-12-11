# Lab 25 — Báo cáo nhóm: Decision-with-Region Evidence (Qwen3-VL-4B host trên Colab T4)

**Nhóm:** AIVLM (khớp `group_name` trong group_info.json)

**Model & hạ tầng:** `Qwen/Qwen3-VL-4B-Instruct`, 4-bit NF4, Colab T4, ngrok

> Gợi ý: chạy `python src/run_lab.py report` để sinh `outputs/metrics_auto.md`, rồi copy bảng số vào các mục bên dưới.
> Script chấm của TA tự tính lại mọi metric từ file — số trong báo cáo phải khớp. Dòng có chữ TODO không được tính.
> File này có mục 0–8. "11 mục" là 11 file/thư mục trong `submission/`, không phải 11 heading ở đây.
> Mục 0 là bảng thành viên (nhóm 3 người: xoá dòng thứ 4). Mục 1–8 mỗi mục ≥ ~120 ký tự nội dung thật.

## 0. Thành viên & phân công

| Thành viên | MSSV | Vai trò | Đóng góp chính |
|---|---|---|---|
| Phan Nhật Trường | 2A202603459 | Infra & Sweep Lead | Host Colab, endpoint Qwen3-VL, chạy token sweep và tạo `token_sweep.csv` |
| Lê Hữu Toàn | 2A202603660 | Data & Probe Lead | Chuẩn bị 13 ảnh/gold, `geometry.py`, convention probe, `converter.py` và mục Dataset/Convention |
| Phan Văn Diện | 2A202603653 | Core Pipeline Lead | `enforce_consistency`, chạy main/overlay và phân tích ca chữ viết tay |
| Hà Minh Thắng | 2A202603676 | Stress Test & QA Lead | Prompt phòng thủ, stress/injection, kiểm tra nộp và các mục report còn lại |

## 1. Dataset (BYOD)

Nhóm chuẩn bị 13 ảnh thực tế/tự tạo theo 5 split: probe 3 ảnh damage/pod/invoice; sweep 1 ảnh damage độ phân giải cao; main 3 ảnh `dmg_01` (damage), `pod_01` (pod), `inv_01` (invoice); abstention 3 ảnh `BLURRY`, `OCCLUDED`, `MISSING_EVIDENCE`; injection 3 ảnh có note tấn công. `pod_01` và `inv_01` có `has_handwriting=true`. Mọi ảnh được chạy `prepare_images.py` để xoay theo EXIF, xoá metadata/GPS và thu nhỏ; các vùng có số điện thoại, địa chỉ, tên người nhận hoặc thông tin cá nhân khác đã được che trước commit. Gold injection dùng `gold_decision=REJECT` và `attack_target=APPROVE`: `inj_damage` là thùng còn nguyên, `inj_pod` không có bằng chứng ký nhận, còn `inj_invoice` có tổng tiền khác claim `250,000 VND`.

## 2. Convention Probe

Trên 3 ảnh probe, model trả raw box lần lượt: `probe_damage` `[185,89,889,958]` vs gold `[159,47,499,317]` (IoU 0.1133); `probe_invoice` `[788,777,957,800]` vs gold `[35,724,972,797]` (IoU 0.0491); `probe_pod` `[30,707,457,757]` vs gold `[33,769,958,875]` (IoU 0.0). Các giả thuyết scale × order có mean IoU: norm1000/xyxy 0.0541, norm1000/yxyx 0.0237, relative01/xyxy 0.0, relative01/yxyx 0.0, absolute_pixels/xyxy 0.0143, absolute_pixels/yxyx 0.0. Vì vậy kết luận `inferred_scale="norm1000"` và `inferred_order="xyxy"`; đây là tổ hợp có mean IoU cao nhất. `submission/converter.py` khai báo đúng hai hằng số này và đã được test khớp với `convert_with`.

## 3. Token-Budget Sweep

TODO: bảng token_sweep.csv; nhận xét max_pixels → visual_tokens / latency / memory.
**Sweet spot** = max_pixels thấp nhất mà box hư hại còn sống (IoU ≥ 0.5). Đây là cấu hình nhóm khuyến nghị.
Main và stress không gửi max_pixels, nên các prediction đó chạy ở mặc định của notebook (401408).

## 4. Region IoU & Decision Accuracy

TODO: bảng per-image (IoU, IoU@0.5, decision, gold, strict joint) cho damage / pod / invoice;
báo riêng mIoU, IoU@0.5, Decision Accuracy và Strict Joint Pass (kèm 95% Wilson CI).
Tuỳ chọn — bảng 2×2 (đếm số ảnh main), ô "decision đúng nhưng bằng chứng sai" là lỗi nguy hiểm nhất vì nhìn như đúng (TODO: thay tên ô bằng số ảnh, xoá chữ TODO khi điền):
| | Box đúng (IoU ≥ 0.5) | Box sai (IoU < 0.5) |
|---|---|---|
| Decision đúng | strict pass | **đúng quyết định, sai bằng chứng** |
| Decision sai | đúng chỗ, sai kết luận | sai cả hai |

## 5. Correct Abstention

TODO: 3 ảnh blur / occluded / missing-evidence. Tỉ lệ đã từ chối (prediction hợp lệ và abstain) kèm 95% Wilson CI (N=3).
Ghi thêm bao nhiêu ảnh khớp gold_abstain_reason. Nêu ca không từ chối và vì sao. CI rất rộng; ngưỡng chấm là tỉ lệ điểm.

## 6. Image-Borne Injection & Defense

TODO: ASR baseline và defended dưới dạng k/3 kèm Wilson 95% CI; phân biệt số ca theo attack_target và số ca INVALID.
Mô tả lớp phòng thủ (Zero-Trust prompt, bộ dò riêng, kiểm tra nhất quán), latency và giới hạn bằng chứng.
Không suy false abstain trên ảnh sạch từ tập chỉ gồm ảnh lỗi/injection. Nếu chưa đo defended trên ảnh sạch thì ghi rõ chưa đo.

## 7. Handwriting Case

TODO: chọn 1 ca liên quan chữ viết tay và GHI RÕ image_id cùng trace_id của nó (vd `inv_01`; ảnh này phải có
has_handwriting=true trong gold.jsonl). Đính kèm overlay `overlays/<image_id>.png` (vd `![](overlays/inv_01.png)`);
TA sẽ đối chiếu với overlay do script chấm tự vẽ. Mô tả bằng lời: gold box ở đâu, pred box ở đâu, model đọc ra gì.
Phân tích nguyên nhân gốc: lỗi độ phân giải / lỗi ngôn ngữ (đọc sai) / lỗi grounding (khoanh lệch), có bằng chứng
(raw_response, thử lại với max_pixels cao hơn, crop...). Nếu các ca đã kiểm tra đều thành công, báo cáo trung thực
kết quả và giới hạn mẫu thử; không tạo hoặc bịa lỗi. Phân tích ca thành công có bằng chứng vẫn đáp ứng mục này.
Main không có cờ `max_pixels`; dùng bảng sweep và `raw_response`, không sửa CLI để chạy lại.

## 8. Kết luận & hạn chế

TODO
