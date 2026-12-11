# TEAM — Lab 25 Vision Agent

- **Tên nhóm:** AIVLM (khớp `group_name` trong `submission/group_info.json`)
- **Level/lớp:** K5-L3A
- **Link repo nhóm:** https://github.com/HaMThang/K5-L3A-Track3-Day25-AIVLM-VisionAgent

> Thông tin thành viên ở đây phải khớp `submission/group_info.json` và mục 0 của `submission/report.md` (họ tên, MSSV, vai trò).
> Repo là public: chỉ ghi họ tên và MSSV, **không** ghi số điện thoại, email, địa chỉ.

# Thành viên

| STT | Họ và tên | MSSV | Vai trò | Đóng góp chính |
|---|---|---|---|---|
| 1 | Phan Nhật Trường | 2A202603459 | Infra & Sweep Lead | Host Colab, endpoint và token sweep |
| 2 | Lê Hữu Toàn | 2A202603660 | Data & Probe Lead | Dataset/gold, geometry, probe/converter |
| 3 | Phan Văn Diện | 2A202603653 | Core Pipeline Lead | Pipeline main, overlay và consistency |
| 4 | Hà Minh Thắng | 2A202603676 | Stress Test & QA Lead | Prompt phòng thủ, stress/injection và QA |

Nhóm 3 người: xoá dòng 4 ở đây, trong `submission/group_info.json` và trong mục 0 của `submission/report.md`. Chia phần Stress Test & QA cho 3 người và ghi rõ trong cột đóng góp.

Data & Probe Lead viết `src/lab25/geometry.py` (kể cả `wilson_ci`) và Bước 3. Core Pipeline Lead viết `enforce_consistency`, chạy main/overlay, và soạn mục 7 (ca chữ viết tay) của report. Stress Test & QA Lead viết `DEFENDED_SYSTEM_PROMPT` và các mục còn lại của report.

# Cá nhân

INDIVIDUAL — mỗi thành viên tự khai đóng góp và điều đã học.

Mỗi thành viên sao chép mục mẫu bên dưới, đổi tiêu đề thành họ tên không dấu và MSSV của mình, rồi **tự** điền.

## PhanNhatTruong-2A202603459

- Vai trò: Infra & Sweep Lead
- Phần đã làm (file / commit): notebook Colab/ngrok; kiểm tra endpoint bằng `run_lab.py ping`; chạy và phân tích `token_sweep.csv`; tra cứu trace sweep.
- Điều đã hiểu được: token budget ảnh tác động tới visual tokens, latency, memory và khả năng tồn tại box.
- Khó khăn và cách xử lý: endpoint thay URL/key sau runtime hoặc báo 401; xử lý bằng lấy lại hai biến môi trường mới và ping trước khi chạy model.

## LeHuuToan-2A202603660

- Vai trò: Data & Probe Lead
- Phần đã làm (file / commit): chuẩn bị và kiểm tra 13 ảnh, `gold.jsonl`, convention probe, `converter.py`, hàm geometry và Wilson CI.
- Điều đã hiểu được: gold box và SHA phải khớp ảnh thật; convention không được đoán mà phải suy ra từ probe; Wilson CI cần báo k/n.
- Khó khăn và cách xử lý: đối chiếu từng ảnh, chạy `run_lab.py check` và test geometry để phát hiện SHA/schema/box sai.

## PhanVanDien-2A202603653

- Vai trò: Core Pipeline Lead
- Phần đã làm (file / commit): `src/lab25/pipeline.py`, `predictions_main.jsonl`, overlays main và mục handwriting của report.
- Điều đã hiểu được: pipeline phải dùng input gold-only, chuẩn hoá schema và không gọi gold decision làm evidence.
- Khó khăn và cách xử lý: khi model trả box hoặc schema thiếu nhất quán, dùng `enforce_consistency` để chuyển ABSTAIN và ghi consistency_fix.

## HaMinhThang-2A202603676

- Vai trò: Stress Test & QA Lead
- Phần đã làm (file / commit): Zero-Trust defended prompt, `predictions_stress.jsonl`, tính Abstention/ASR và QA report/trace/submit structure.
- Điều đã hiểu được: ASR phải tính theo baseline/defended, abstention cần dự đoán hợp lệ và đúng lý do gold.
- Khó khăn và cách xử lý: kiểm tra 12 dòng stress, xác nhận trace detector và rà toàn bộ file thừa trước nộp.
