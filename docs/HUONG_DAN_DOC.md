# Hướng dẫn đọc luận văn

*Tệp này KHÔNG thuộc luận văn. Nó dành cho người đọc muốn vào nhanh, hoặc muốn tái lập số liệu.
Bản nháp giữ nguyên dạng thuần luận văn, không chứa câu hướng dẫn nào.*

## Lộ trình 20 phút — nắm ý chính

| Thứ tự | Đọc gì | Lấy được gì |
|---|---|---|
| 1 | Tóm tắt | Vấn đề, thứ đã xây, kết quả, ngưỡng cho công trình sau |
| 2 | Mục 1.1 và Bảng 1.1 | Vì sao đếm số nguồn là sai, và bốn giả thuyết H1–H4 |
| 3 | **Hình 4.1** | EEC làm gì, trên một ví dụ thật: 4 nguồn → 2 cụm → EEC 2,12 |
| 4 | Mục 6.3.1 và Bảng 6.5 | Kết quả đo bằng nhãn người: 85,6% cặp phụ thuộc, hệ thống bắt 61,0% |
| 5 | **Bảng 7.1** | Kết luận cho cả bốn giả thuyết, kèm chỗ trỏ về bằng chứng |

## Lộ trình tái lập số liệu

| Thứ tự | Đọc gì |
|---|---|
| 1 | Mục 4.4 — công thức EEC và các tính chất biên |
| 2 | Mục 4.3 — ngưỡng θ và cách dựng đồ thị phụ thuộc |
| 3 | Mục 6.1 và Bảng 6.1 — các đợt chạy, chi phí, cấu hình |
| 4 | `docs/TAI_LAP.md` — mỗi bảng và hình có số liệu ánh xạ sang lệnh chạy lại |
| 5 | `python -m pytest tests -q` rồi `python scripts/tn2_do_phu.py` để kiểm nhanh môi trường |

## Lộ trình cho người phản biện

| Câu hỏi | Đọc gì |
|---|---|
| EEC có tốt hơn cách đếm hiện nay không? | Bảng 6.9 (MAE 0,42 so với 0,79 và so với hằng số 0,21) |
| Nhãn có tin được không? | Mục 6.3.3 và mục 7.2 (độ bền theo nhát cắt: 98,3% / 85,6% / 48,3% / 16,7%) |
| Vì sao không gán nhãn lại? | Mục 6.3.2 (chặn trên 0,54 của tín hiệu nguồn gốc) và mục 4.8 (ngưỡng cần đạt) |
| Đóng góp nằm ở đâu khi kết quả âm? | Mục 1.5, mục 7.1 và `docs/CAU_HOI_PHAN_BIEN.md` |

## Ghi chú về cách đặt tên trong bài

- `ghi50`, `phat_lai50`: hai lần chạy trên 50 câu hỏi phát triển (tập dev).
- `giu_rieng25`: 25 câu giữ riêng, chạy một lần với cấu hình đã khoá.
- 180 cặp nguồn tách riêng làm tập test cho các phép đo ở mức cặp.
- D0–D4: thang nhãn quan hệ giữa hai nguồn, từ độc lập tới đăng lại nguyên văn.

Các tên này cũng được giải thích trong chính luận văn ở mục 1.4 và Bảng 6.1.
