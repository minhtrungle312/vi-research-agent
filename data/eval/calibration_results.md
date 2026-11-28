# Kết quả hiệu chỉnh ngưỡng (log thực nghiệm)

Ghi lại các lần chạy `scripts/verify_calibration.py` — dùng để tham khảo khi
viết Chương 4/5 (thí nghiệm, hiệu chỉnh ngưỡng). Không phải kết quả cuối cùng
cho luận văn — mẫu còn nhỏ (n=40), cần chạy lại trên tập PhoMT/MTet đầy đủ
hơn trước khi chốt số liệu chính thức.

## 2026-09-06 — Hiệu chỉnh `cross_lingual_similarity_threshold`

- **Model**: `BAAI/bge-m3` (qua `sentence-transformers`, CPU)
- **Dữ liệu**: `data/eval/phomt_sample.json` — 40 cặp câu Việt-Anh từ split
  `test` của PhoMT (xem `NOTICE.md`)
- **Phương pháp**: `evaluation/calibration.py::calibrate_cross_lingual_threshold`
  — cặp dương = (en, vi) thật của cùng 1 dòng; cặp âm = ghép lệch chỉ số 1 vị
  trí (không random, tái lập được)

| Chỉ số | Giá trị |
|---|---|
| Similarity trung bình — cặp DƯƠNG (bản dịch thật) | 0.8431 |
| Similarity trung bình — cặp ÂM (không liên quan) | 0.4440 |
| Min/Max cặp dương | 0.7454 / 0.9222 |
| Min/Max cặp âm | 0.2868 / 0.6354 |
| Ngưỡng đề xuất (Youden's J) | 0.6372 |
| Ngưỡng mặc định TRƯỚC khi hiệu chỉnh | 0.85 |
| Số cặp dương bị bỏ sót ở ngưỡng 0.85 | 23/40 (57.5%) |
| Số cặp âm bị nhận nhầm ở ngưỡng 0.85 | 0/40 |

**Kết luận**: hai phân phối tách biệt hoàn toàn trong khoảng `(0.6354, 0.7454)`.
Ngưỡng mặc định cũ (0.85, chọn theo trực giác khi thiết kế) nằm trên toàn bộ
khoảng dương thấp — làm bỏ sót phần lớn cặp trùng lặp xuyên ngôn ngữ thật, chứ
không phải rủi ro "gộp nhầm" như lo ngại ban đầu ở Bảng 1 proposal. Điều này
cho thấy similarity tuyệt đối của BGE-M3 giữa hai ngôn ngữ khác nhau vốn thấp
hơn trực giác, ngay cả khi hai câu là bản dịch chính xác của nhau — một nhận
xét đáng đưa vào phần thảo luận của Chương 4 (đồng thời củng cố đúng lý do
proposal đưa ra cho việc tách 2 ngưỡng riêng thay vì dùng chung 1 ngưỡng).

Đã cập nhật `config/default.yaml`: `cross_lingual_similarity_threshold: 0.70`
(nằm giữa khoảng an toàn, có biên độ về cả hai phía — không chọn sát biên
0.6372 để tránh overfit vào mẫu nhỏ n=40).

**Việc cần làm tiếp**: chạy lại hiệu chỉnh này trên toàn bộ split `test` của
PhoMT (19.151 cặp, qua `evaluation/datasets.py::load_phomt_full`) và trên
MTet (qua `load_mtet`, cần `trust_remote_code=True`) để có ước lượng ổn định
hơn; đồng thời cần một bộ dữ liệu trùng lặp CÙNG ngôn ngữ có nhãn (hiện chưa
có) để hiệu chỉnh `same_language_similarity_threshold` (đang là 0.90, chưa
qua kiểm chứng).
