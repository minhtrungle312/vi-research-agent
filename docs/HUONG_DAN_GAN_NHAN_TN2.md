# Hướng dẫn gán nhãn cặp nguồn — TN2

Mỗi dòng trong `cap_gan_nhan.csv` là **một cặp nguồn** (A, B) lấy từ một lần chạy.
Câu hỏi duy nhất: *B có phải là xác nhận độc lập với A không?* Điền mức phụ thuộc
D0–D4 theo thang của đề cương (mục 5.4) vào cột `nhan`.

| Nhãn | Nghĩa | Dấu hiệu thường gặp |
|---|---|---|
| **D4** | Đăng lại nguyên văn, hoặc dịch nguyên văn | Cùng câu chữ (hoặc bản dịch sát), chỉ khác trang/khung; bản PDF và trang DOI của cùng một bài |
| **D3** | Dẫn lại, trích lại **có ghi nguồn** | "Theo VnExpress…", "Reuters cho biết…", có liên kết sang bài kia |
| **D2** | Cùng **nguồn sơ cấp** | Cùng thông cáo, cùng văn bản pháp quy, cùng báo cáo, cùng người phát ngôn — dù hai bài viết khác nhau |
| **D1** | Cùng sự kiện gốc nhưng **tường thuật độc lập** | Cùng sự kiện, cùng mốc thời gian, nhưng chi tiết và góc nhìn khác, không dựa trên cùng một tài liệu |
| **D0** | Độc lập | Hai nguồn đi đến cùng nhận định bằng con đường riêng |

Mặc định trong đánh giá, **D2–D4 = phụ thuộc**, D0–D1 = độc lập (đổi bằng
`--nguong-nhan`). Vì vậy ranh giới quan trọng nhất là **D1 ↔ D2**: hỏi "hai bài
có cùng dựa trên một tài liệu cụ thể nào không?". Có → D2. **Đã thống nhất với GVHD (14/11/2026): hai bài khác nhau cùng tóm tắt hoặc trích một điều luật, văn bản pháp quy hay thông cáo cũng là D2 (phụ thuộc).** Không xác định được → D1
và ghi lý do vào `ghi_chu`.

## Cách làm

1. Đọc `trich_a`, `trich_b` (đoạn trích agent đã dùng) và `nhan_dinh_chung` (nếu có).
2. Mở hai URL khi đoạn trích chưa đủ để quyết. `dau_a`/`dau_b` là 600 ký tự đầu trang.
3. Chọn **mức cao nhất** đúng với cặp: chép nguyên văn từ một thông cáo là D4, không phải D2.
4. Nhóm `cung_chu_de` (cột `nhan_dinh_chung` trống) là hai nguồn ủng hộ hai nhận định
   khác nhau nhưng nội dung gần nhau. Vẫn gán như thường: câu hỏi là quan hệ giữa hai
   **nguồn**, không phải giữa hai nhận định.
5. Trang hỏng, trang lạc đề, không mở được: để trống `nhan` và ghi `ghi_chu`. Cặp
   trống nhãn bị bỏ khỏi đánh giá.
6. Dòng có `gan_doi = 1`: **người thứ hai** gán độc lập vào `nhan_2`, không xem
   `nhan`. Hai người không trao đổi với nhau cho tới khi tính xong κ.
7. **Không mở tệp `.dac_trung.json`** khi đang gán: tệp đó chứa điểm của các phương
   pháp, nhìn vào thì nhãn không còn mù.

## Quy trình đề xuất

1. Gán thử 100 cặp (`--so-cap 100`). Hai người cùng gán khoảng 30 cặp gán đôi, tính κ,
   rồi thống nhất các ca vênh và **sửa hướng dẫn này** trước khi gán tiếp.
2. Gán đợt chính khoảng 300 cặp, `--bo-qua` tệp đợt 1 để không trùng cặp.
3. Đánh giá: `python scripts/tn2_danh_gia.py dot1.csv dot2.csv`.

Chia dev/test theo **truy vấn**, nên cần nhiều truy vấn: 2–3 truy vấn chỉ cho một
truy vấn ở mỗi tập, và kết quả test khi đó không khái quát được.
