# Rà soát kế hoạch 10 ngày — tính khả thi (15/11/2026)

Mọi con số dưới đây tính lại từ dữ liệu hiện có: 180 cặp nhãn mù của tập test
(`data/nhan/nhan_chot.json`), 220 cặp dev (nhãn có hỗ trợ gợi ý), và đồ thị phụ thuộc
của 50 lần chạy `phat_lai50`.

## 1. Phần đã làm được NGAY, không cần gán thêm

Ghép 180 cặp đã gán mù với cạnh phụ thuộc của chính các lần chạy (khớp theo cặp URL):

| | Giá trị | KTC 95% |
|---|---|---|
| Precision (cặp có cạnh thực sự phụ thuộc) | 95/110 = 86,4% | [78,7; 91,6] |
| **Recall** (cặp phụ thuộc được phát hiện) | 95/154 = **61,7%** | [53,8; 69,0] |
| Tỷ lệ nền phụ thuộc | 154/180 = 85,6% | — |

Precision gần đúng bằng tỷ lệ nền (86,4% so với 85,6%) — đã ghi trong mục 4.1. **Recall là
số mới**: hệ thống bỏ sót khoảng 2/5 quan hệ phụ thuộc.

### Theo mức nhãn

| Mức | Recall | KTC 95% |
|---|---|---|
| D4 (đăng lại / dịch nguyên văn) | 23/30 = 77% | [59,1; 88,2] |
| D2 (cùng nguồn sơ cấp) | 41/67 = 61% | [49,2; 72,0] |
| D3 (dẫn lại có ghi nguồn) | 31/57 = 54% | [41,6; 66,6] |

### Theo tín hiệu (precision)

| Tín hiệu | Đúng / tổng | KTC 95% | Ghi chú |
|---|---|---|---|
| common_source | 31/33 = 94% | [80,4; 98,3] | |
| near_duplicate_same_language | 25/28 = 89% | [72,8; 96,3] | |
| **cross_lingual_equivalence** | 54/65 = **83%** | [72,2; 90,3] | **dưới tỷ lệ nền** |
| citation_or_quote | 2/2 | [34,2; 100] | không ước lượng được |
| republish_or_syndication | 1/1 | [20,7; 100] | không ước lượng được |

### Theo nhóm cặp

| Nhóm | Số cặp | Phụ thuộc | Recall |
|---|---|---|---|
| cùng ngôn ngữ · cùng nhận định | 59 | 53 | 70% |
| xuyên ngữ · cùng nhận định | 107 | 89 | 64% |
| cùng ngôn ngữ · cùng chủ đề | 14 | 12 | 8% |

## 2. Nhận xét từng ngày

**Ngày 1–2 (phân tích theo mức).** Làm được, vài giờ, không gọi API — phần lớn số đã có ở
trên. Hai giới hạn phải ghi rõ: tập test chỉ có **3 cặp D0 và 23 cặp D1**, nên **không ước
lượng được tỷ lệ báo nhầm** (specificity) ngoài khoảng rất rộng; tách theo ngôn ngữ chỉ có
nghĩa cho D2 và D3 (D4 xuyên ngữ n = 5).

**Ngày 2–3 (mô phỏng công thức).** Làm được, offline. Đây cũng là chỗ lấp lại câu đã bị
gỡ khỏi mục 4.4 ("kiểm chứng bằng mô phỏng"). Nên cho biến thiên đúng ba thứ: tỷ lệ bỏ sót
(hiện đo được ≈ 38%), tỷ lệ báo nhầm, và kích thước cụm.

**Ngày 3 (tiêu chí D3/D4, 100 cặp).** Làm được, nhưng **nhắm chưa đúng chỗ đau**. Bất đồng
giữa hai người gán nằm ở ranh giới D1/D2, không phải D3/D4; và κ nhị phân 0,07 phần lớn do
**lệch lớp**: chỉ 14% số cặp là độc lập. Nếu rút 100 cặp theo cùng cách cũ thì tỷ lệ phụ
thuộc lại ≈ 85% và κ sẽ lại gần 0 dù tiêu chí có tốt đến đâu.

Cosine **không** giúp rút cặp độc lập: trung vị cosine của D0 là 0,72, D1 0,75, D2 0,77,
D3 0,78 — chỉ D4 tách ra (0,90).

**Đề xuất thay cách rút mẫu:** rút 100 cặp theo **tín hiệu đã kích hoạt**, không rút ngẫu
nhiên từ kho 21.653 cặp ứng viên: 30 cặp `citation_or_quote`, 30 cặp
`republish_or_syndication` (hai tín hiệu hiện không có số), 20 cặp `cross_lingual_equivalence`
(tín hiệu yếu nhất), 20 cặp **không có cạnh nào** (để đo bỏ sót). Cách này gộp luôn việc của
ngày 5–7 ("kiểm tay 30 cạnh mỗi tín hiệu") vào cùng một phiếu, tiết kiệm khoảng một nửa công
gán, và cho đúng bảng precision theo tín hiệu mà ngày 8–9 cần.

**Ngày 4 (gán thử, κ ≥ 0,60).** Làm được, nhưng trên 20–30 cặp thì KTC của κ rộng khoảng
±0,30 — ngưỡng 0,60 sẽ quyết định theo nhiễu. Nên gán thử 40 cặp, và dùng thêm tỷ lệ đồng
thuận trên đúng ranh giới đang sửa thay vì chỉ κ tổng.

**Ngày 5–7 (gán 100 cặp + kiểm cạnh).** Làm được nếu gộp như trên: 100 cặp × 2 người,
khoảng 1,5–2 giờ mỗi người. Giữ nguyên hai việc tách rời thì thành 250 đơn vị cần đọc.

**Ngày 8–9 (chạy lại bảng).** Hai lưu ý:
- Số bảng đã đổi hôm nay: **Bảng 6.4** là bảng phương pháp phát hiện, **Bảng 6.5** là bảng
  sai số EEC, **Bảng 6.6** là bảng độ nhạy. Nên nhắn thầy theo tên bảng, không theo số cũ.
- **Bảng 6.5 cần nhãn ở mức nhận định**, tức phải gán *tất cả* các cặp của một nhận định.
  100 cặp rút theo tín hiệu sẽ **không** tạo thêm nhận định đủ nhãn, nên bảng này giữ nguyên
  33 nhận định cũ. Muốn làm mới thì phải rút theo nhận định (chọn ~25 nhận định, gán hết cặp
  của chúng) — việc khác hẳn, nên chọn một trong hai chứ đừng hứa cả hai.

**Ngày 10 (rà lại và dựng bản mới).** Làm được; script dựng đã sẵn.

## 3. Kết luận

Kế hoạch khả thi về thời gian, nhưng nên đổi hai chỗ: **rút mẫu theo tín hiệu thay vì ngẫu
nhiên**, và **chốt trước là làm mới bảng theo cặp hay theo nhận định**. Phần giá trị nhất —
recall 61,7% và precision theo tín hiệu — **đã tính được hôm nay** từ nhãn sẵn có, nên ngày
1–2 có thể viết thẳng vào mục 6.3 mà không chờ đợt gán mới.
