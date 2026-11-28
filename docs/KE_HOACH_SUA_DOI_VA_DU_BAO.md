# Kế hoạch sửa đổi + dự báo khả năng chứng minh EEC (15/11/2026)

## A. Dự báo: nếu gán nhãn tốt hơn thì có chứng minh được EEC không?

**Không, nếu chỉ sửa nhãn.** Lý do nằm ở số đo của chính bộ phát hiện, tính trên 180 cặp
nhãn mù hiện có:

| | Giá trị | KTC 95% |
|---|---|---|
| Độ nhạy (bắt được cặp phụ thuộc) | 95/154 = 61,7% | [53,8; 69,0] |
| Độ đặc hiệu (không báo nhầm cặp độc lập) | 11/26 = 42,3% | [25,5; 61,1] |
| **Youden J = nhạy + đặc hiệu − 1** | **0,04** | chứa 0 |

J ≈ 0 nghĩa là **bộ phát hiện hiện gần như không phân biệt được**. Nhãn sạch hơn chỉ làm số
đo chính xác hơn, không làm J tăng.

### Mô phỏng: xác suất kết luận dương (power)

Mô phỏng 600 lần mỗi ô; "thắng" = khoảng tin cậy 95% của chỉ số loại trừ 0.

**Mức từng cặp (MCC):**

| Bộ phát hiện | 300 cặp, 86% phụ thuộc | 300 cặp, 60% phụ thuộc |
|---|---|---|
| Hiện tại (0,62 / 0,42) | MCC ≈ 0,03 · **power 8%** | MCC ≈ 0,04 · **power 10%** |
| Thêm tín hiệu dẫn nguồn (0,80 / 0,70) | MCC ≈ 0,39 · power 100% | MCC ≈ 0,50 · power 100% |
| Mạnh (0,85 / 0,85) | MCC ≈ 0,57 · power 100% | MCC ≈ 0,69 · power 100% |

**Mức nhận định (EEC so với baseline hằng), mô phỏng theo phân bố số nguồn thật
(541 nhận định 2 nguồn, 171 ba nguồn, 83 bốn nguồn…) và quá trình gom cụm hiệu chỉnh sao cho
79% nhận định hai nguồn có EEC = 1:**

| Bộ phát hiện | 100 nhận định ≥2 nguồn (~555 cặp phải gán) | 100 nhận định ≥3 nguồn (~1.200 cặp) |
|---|---|---|
| Hiện tại | power 0% | power 0% |
| Thêm tín hiệu dẫn nguồn | power 12% | power 44% |
| Mạnh (0,85 / 0,85) | power 58% | **power 95%** |

**Kết luận dự báo.** Gán lại nhãn là **điều kiện cần nhưng không đủ**. Muốn có kết luận dương:

1. Phải nâng bộ phát hiện lên khoảng **0,80 / 0,70** — đủ để chứng minh ở **mức từng cặp**.
2. Muốn chứng minh ở **mức nhận định** (EEC thắng baseline hằng) thì cần khoảng **0,85 / 0,85**
   *và* mẫu gồm nhận định nhiều nguồn — tức khoảng 1.200 nhãn cặp. Việc này không vừa với
   10 ngày; nên **bỏ mục tiêu này** và giữ bảng 33 nhận định cũ kèm giới hạn đã ghi.

### Nâng bộ phát hiện bằng gì — chỗ mất điểm đã xác định

Recall theo mức: D4 77%, D2 61%, **D3 54%**. Hai tín hiệu còn thiếu đều **tất định, không gọi
mô hình**:

- **Khớp văn bản gốc** (cho D2): số hiệu Nghị định / Thông tư / Quyết định, tên báo cáo, tên
  người phát ngôn xuất hiện ở cả hai bài.
- **Phát hiện dẫn nguồn** (cho D3): tên miền hoặc tên toà soạn bên kia xuất hiện trong bài,
  mẫu "Theo …", liên kết ngoài trong HTML gốc.

Hai tín hiệu này cũng kéo **độ đặc hiệu** lên, vì chúng thay cho việc suy từ cosine — nguyên
nhân chính của 15 cặp báo nhầm hiện nay.

## B. Kế hoạch 10 ngày, sửa theo dự báo trên

| Ngày | Việc | Cần người khác |
|---|---|---|
| 1 | Viết mục 6.3.x: recall 61,7%, precision theo tín hiệu, recall theo mức và theo nhóm — **số đã tính xong**, chỉ viết | Không |
| 2–3 | **Cài hai tín hiệu tất định** (khớp văn bản gốc, phát hiện dẫn nguồn) và đo ngay trên 180 nhãn sẵn có. Đây là việc quyết định cả kết quả lẫn kế hoạch còn lại | Không |
| 3 | Mô phỏng công thức EEC (bỏ sót, báo nhầm, kích thước cụm) → một bảng, một hình, đặt ở Chương 4 | Không |
| 4 | Thang nhãn **ba mức** (cùng văn bản gốc / cùng nguồn sơ cấp / độc lập); phiếu mới có sẵn tỷ lệ trùng 8-gram, đoạn trùng dài nhất, câu nhắc tên bên kia; gán thử **40 cặp**, đo đồng thuận trên đúng ranh giới | Có |
| 5–7 | Gán **300 cặp**: 90 cặp theo tín hiệu (30 dẫn nguồn, 30 đăng lại, 30 xuyên ngữ), 60 cặp không có cạnh, **150 cặp rút để giàu lớp độc lập** (khác miền, khác nhóm nguồn, cosine thấp) → đưa tỷ lệ phụ thuộc về khoảng 60% | Có |
| 8 | Đo lại nhạy/đặc hiệu/MCC trên nhãn mới; nếu đạt ≈0,80/0,70 thì viết kết quả dương ở mức cặp | Không |
| 9 | Viết lại Đóng góp 3, mục 6.3, 7.1, 7.2, Phụ lục B theo kết quả thật (dương hay âm) | Không |
| 10 | Rà số liệu toàn văn, dựng bản mới, cập nhật mục lục, gửi thầy | Không |

**Khác biệt chính so với bản gửi thầy:**

1. **Ngày 2–3 đổi từ mô phỏng sang cài tín hiệu.** Mô phỏng lùi xuống ngày 3. Lý do: mô phỏng
   không làm đổi kết quả, còn tín hiệu mới thì có — và đo được **miễn phí** trên nhãn cũ.
2. **Thang năm mức rút còn ba.** Nhãn đợt 1 cho thấy D3/D4 không tách được bằng dữ liệu mà
   người gán nhìn thấy, và luận văn rốt cuộc chỉ dùng trục nhị phân.
3. **300 cặp thay vì 100**, và rút để **giàu lớp độc lập**. Với 86% phụ thuộc thì κ và MCC
   đều bị trần, bao nhiêu cặp cũng vậy.
4. **Bỏ mục tiêu làm mới bảng EEC mức nhận định** — theo mô phỏng cần ~1.200 nhãn cặp.

**Điểm quyết định ở cuối ngày 3:** nếu hai tín hiệu mới không đưa độ nhạy lên khoảng 0,80
trên chính 154 cặp phụ thuộc đã có nhãn, thì **dừng, không tổ chức đợt gán 300 cặp** — vì
power sẽ vẫn dưới 15%. Khi đó luận văn giữ kết luận âm, và phần ngày 4–8 chuyển thành viết
chương thảo luận cho tử tế.
