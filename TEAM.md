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

## Le-Huu-Toan-2A202603660

- Vai trò: Data & Probe Lead
- Phần đã làm (file / commit): `src/lab25/geometry.py`, `src/lab25/probe.py`, `submission/converter.py`, `submission/convention_probe.json`, `submission/gold.jsonl`, mục 1–2 của `submission/report.md`.
- Điều đã hiểu được: Cách kiểm tra box, tính IoU/Wilson CI, đổi thang đo/thứ tự trục và suy ra quy ước model bằng mean IoU.
- Khó khăn và cách xử lý: Ban đầu chưa có ảnh/gold và `probe.py` chưa triển khai; đã chuẩn bị 13 ảnh, gán gold, dùng test đỏ-xanh để hoàn thiện hàm, rồi chạy probe thật để lấy quy ước.
