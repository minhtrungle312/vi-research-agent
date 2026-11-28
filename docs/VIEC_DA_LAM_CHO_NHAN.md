# Việc đã làm trong lúc chờ nhãn (13/11/2026)

Tất cả chạy offline, không gọi API của agent. **634 test đều qua** với hai seed. Mọi thay đổi hành vi đều có công tắc; mặc định giữ cách cũ.

## 1. Script chấm đọc thẳng tệp Excel

- `danh_gia/doc_phieu.py` đọc `gan_nhan_phat_lai50.xlsx`, đổi tiêu đề tiếng Việt về tên trường. Nếu sau thảo luận bạn thêm cột **`NHÃN CHỐT`** vào trang nào, script sẽ dùng cột đó làm nhãn cuối.
- `scripts/tn2_danh_gia.py data/nhan/gan_nhan_phat_lai50.xlsx`: tập dev/test lấy đúng theo `chia_tap.json` (220/180 cặp, 25/25 câu). κ giữa hai người tính trên **nhãn gốc của người 1** (không dùng nhãn chốt). Script in thêm κ giữa người 2 và gợi ý mô hình.
- `scripts/cham_nhan_bat_dong.py` mặc định đọc phiếu Excel mới và khoá `bat_dong_phat_lai50_khoa.csv`.
- Thử trên bản sao điền giả: cả hai script chạy hết, ra đủ bảng.

**Phát hiện quan trọng khi thử:** nếu nhãn người giống gợi ý (~85% cặp phụ thuộc), dự đoán hằng "mọi cặp đều phụ thuộc" đã đạt F1 = 0,92 — ngang B3 và B5. F1 lớp dương vì vậy không phân biệt được phương pháp. Đã thêm:
- baseline **B0′ — mọi cặp phụ thuộc**;
- cột **MCC** và **F1 lớp độc lập** (bền với mất cân bằng lớp);
- chọn tham số trên dev theo MCC (`--chon-theo mcc`, mặc định; `--chon-theo f1` là cách cũ).

Trên nhãn giả, MCC của B3/B5 xấp xỉ 0, tức là đặc trưng cosine **không** tách được D2 kiểu "cùng trích một văn bản luật" khỏi D0/D1. Nếu nhãn thật cũng như vậy thì đây là kết quả cần viết thẳng trong luận văn, và là lý do câu hỏi định nghĩa D2 gửi thầy là quan trọng nhất.

## 2. TN4 mô phỏng offline — làm được

Nguồn và bằng chứng được nối thêm theo từng vòng, và `vong_log` ghi số mới mỗi vòng (khớp tổng ở cả 50/50 câu), nên trạng thái "sau vòng r" dựng lại được. Độ phủ EEC dựng lại khớp đúng giá trị agent ghi lúc chạy (KT-01: 0,347 / 0,472 / 0,503). Module `danh_gia/tn4_mo_phong.py`, script `scripts/tn4_mo_phong.py`.

**Như vậy TN4 không cần ~$80 và ~4 ngày máy chạy như ước tính cũ.**

Kết quả sơ bộ, 42 câu đủ 3 vòng, θ chưa hiệu chuẩn:

| Điều kiện dừng | Vòng TB | Độ phủ EEC | Tỷ lệ nhận định EEC ≥ 2 | Tỷ lệ nhánh có EEC ≥ 2 | Truy vấn tìm kiếm | Lượt bóc tách | Nhận định |
|---|---|---|---|---|---|---|---|
| Cố định 1 vòng | 1.00 | 0.320 | 8.6% | 30.8% | 6.5 | 23.7 | 45.2 |
| Cố định 2 vòng | 2.00 | 0.442 | 9.1% | 51.0% | 13.0 | 35.9 | 90.2 |
| Cố định 3 vòng (trần) | 3.00 | 0.482 | 9.5% | 56.7% | 19.5 | 45.0 | 123.8 |
| Đủ nguồn mỗi nhánh | 2.29 | 0.447 | 9.2% | 49.0% | 15.0 | 37.9 | 97.5 |
| Độ liên quan giảm | 3.00 | 0.482 | 9.5% | 56.7% | 19.5 | 45.0 | 123.8 |
| Bão hoà EEC (đề xuất) | 3.00 | 0.482 | 9.5% | 56.7% | 19.5 | 45.0 | 123.8 |

Ba điểm cần biết:

1. **Với trần 3 vòng, dừng theo bão hoà EEC không tiết kiệm được gì trên 42 câu này.** Mức tăng độ phủ ở vòng 2 trung bình +0,107 (luôn trên ngưỡng 0,05), ở vòng 3 chỉ +0,040. Tiêu chí chỉ kịp dừng ở vòng 3, tức là trùng với trần.
2. **8 câu đã dừng sớm ở vòng 2 khi phát lại** (CS-05 (dev), CS-07 (test), CS-08 (test), GD-04 (test), GD-09 (dev), PL-02 (test), XH-02 (test), XH-06 (dev)) — chính là những câu mà bão hoà EEC có tác dụng. Loại chúng ra là thiên lệch chọn mẫu, và 5/8 câu nằm ở tập test. Phải chạy bù đủ vòng (mục 6).
3. **Tiêu chí "độ liên quan giảm" không bao giờ kích hoạt**: điểm liên quan của vòng luôn trên ngưỡng 0,5.

Hệ quả cho thiết kế TN4: với trần 3 vòng, các điều kiện dừng gần như không khác nhau. Có hai hướng, cần chọn (nên hỏi thầy):
- (a) Giữ trần 3 vòng, báo cáo đúng kết luận này, cộng đường cong độ phủ theo vòng: so với dừng ở vòng 2, vòng 3 tốn thêm +6,5 truy vấn (+50%) và +9 lượt bóc tách (+25%), mang về +34 nhận định, nhưng độ phủ EEC chỉ tăng +0,04.
- (b) Ghi thêm một đợt với trần 5 vòng trên tập giữ riêng để có dư địa cho điều kiện dừng. Tốn Tavily và Claude cho vòng 4–5.

Giới hạn của mô phỏng (đã ghi trong docstring): không đo chất lượng báo cáo theo từng điều kiện (bước 6 chỉ viết một lần), mỗi câu có một bản ghi nên không có phương sai giữa các lần chạy lặp, và nhận định ở vòng r là xấp xỉ.

## 3. IR/EEC gián đoạn tại ngưỡng (L2)

Thêm `evidence_merging.trong_so_nhung`: `cosine_tho` (cũ, mặc định) hoặc `co_gian` = (cos − t)/(1 − t), trọng số bắt đầu từ 0 tại ngưỡng. Đo trên 15 câu dev (2.142 nhận định), dời cả hai ngưỡng ±0,01:

| | Thay đổi EEC trung bình | Tỷ lệ nhận định có EEC đổi > 0,25 | EEC TB | Tỷ lệ EEC ≥ 2 |
|---|---|---|---|---|
| `cosine_tho` | 0,015 | 1,7% | 1,12 | 7,6% |
| `co_gian` | 0,004 | 0,6% | 1,18 | 10,1% |

Co giãn làm EEC nhạy với ngưỡng ít hơn khoảng 3–4 lần, nhưng đổi con số (EEC hơi cao hơn). **Chọn cùng lúc với θ trên tập dev khi có nhãn**, rồi khoá.

## 4. Kiểm tay 27 cờ "số không có trong trích dẫn" (L10), đợt phat_lai50

Tôi đọc cả 27 câu cùng trích dẫn của chúng:

| Loại | Số câu | Ví dụ |
|---|---|---|
| **Báo nhầm** (số viết bằng chữ trong trích dẫn tiếng Anh, chú thích dính vào số) | 6 | "nine-day" → 9 ngày; "fourth quarter" → quý 4; "20301" |
| **Thêm ngữ cảnh** (số hiệu văn bản, tháng phát hành, năm tầm nhìn — có thể đúng nhưng trích dẫn không chứa) | 10 | "Nghị định 52/2013", "báo cáo tháng 4/2026", "tầm nhìn 2045" |
| **Số liệu không có căn cứ thật** | 9 | biểu thuế "5%, 10%, 20%, 28%, 35%" (KT-05); TFR "2,016" (XH-09); "4 tội danh" (PL-07); "04 cấp độ rủi ro" (CS-03) |
| Không xác định (câu tóm tắt) | 2 | |

Tỷ lệ báo nhầm ≈ 6/27 = 22%. Đã sửa: bộ kiểm số nhận số viết bằng chữ tiếng Anh (one…twenty, first…twelfth, nine-day…). **Cả 9 câu "không có căn cứ" đều là câu thuật lại bất đồng** ("hai nguồn mâu thuẫn…"): câu chỉ trích bằng chứng của một bên, rồi lấy số của bên kia từ mô tả bất đồng. Đây là chỗ đáng sửa tiếp: bắt câu bất đồng trích đủ bằng chứng cả hai bên. Việc này cần gọi lại Claude nên chưa làm.

## 5. Số liệu cho Chương 1–2 (phat_lai50, 50 câu dev)

- 6.748 nguồn; 278 (4,1%) là URL trùng sau chuẩn hoá.
- 696 nhận định trong báo cáo có ≥ 2 nguồn: trung bình 3,28 nguồn nhưng EEC chỉ 1,97, tức **~31% số "nguồn" là không độc lập**. 35,6% số nhận định này có EEC < 1,5, nghĩa là nhiều nguồn mà gần như chỉ một nhân chứng.
- Theo số nguồn: 2 nguồn → EEC TB 1,61; 3 → 1,96; 4–5 → 2,44; 6+ → 3,16.
- Cạnh phụ thuộc theo tín hiệu: cùng nguồn gốc 1.637, trùng gần cùng ngôn ngữ 1.302, **tương đương xuyên ngữ 736**, trích dẫn 336, đăng lại 132.
- Các con số EEC này còn phụ thuộc θ chưa hiệu chuẩn, nên tính lại sau TN2.

## 6. Phiên bản mô hình (§6.7.1)

Trong 50 câu phat_lai50: Qwen `qwen3.8-max` 2.130 lượt (API trả về đúng tên này), Claude `claude-sonnet-5` 481 lượt, Gemini `gemini-3.8-flash` 147 lượt. Client Claude và Gemini **chưa ghi tên mô hình API trả về**; đã sửa để từ lần chạy sau có `model_tra_ve` cho cả hai. Với các lần đã chạy, luận văn ghi tên gọi trong config và khoảng thời gian chạy.

## Việc bạn có thể chạy (không bắt buộc ngay)

Chạy bù đủ 3 vòng cho 8 câu dừng sớm, để TN4 không thiên lệch. Phát lại từ snapshot, không tốn Tavily (trừ truy vấn vòng 3 không khớp snapshot, sẽ trả rỗng); khoảng $2 Claude, ~8% hạn mức Qwen, ~2 giờ:

```powershell
cd D:\master\Theise\agent
.\.venv\Scripts\Activate.ps1
$env:VIRA_SNAPSHOT_THU_MUC = "data/snapshots/mac_dinh"
$env:VIRA_GHI_DU_VONG_KHI_PHAT_LAI = "true"
python scripts/chay_hang_loat.py data/eval/bo_cau_hoi_50.json --ten phat_lai50_du_vong --snapshot phat_lai --tran-claude 4 --chi-id CS-05 CS-07 CS-08 GD-04 GD-09 PL-02 XH-02 XH-06
Remove-Item Env:VIRA_GHI_DU_VONG_KHI_PHAT_LAI
```

Nên chạy **sau** khi chốt hướng TN4 (a hay b) với thầy.

## Câu hỏi gửi thầy (bản nháp)

1. Hai bài báo khác nhau cùng tóm tắt/trích một điều luật: tính là phụ thuộc (D2) hay độc lập? Gợi ý mô hình xếp 82% cặp vào D2 vì lý do này; nếu giữ định nghĩa đó, EEC gần như chỉ còn đếm số văn bản gốc.
2. EEC: giữ design effect theo cụm hay đổi sang Kish theo cụm; kết hợp tín hiệu bằng noisy-OR hay max.
3. TN4: giữ trần 3 vòng và báo cáo kết luận "bão hoà EEC không tiết kiệm được với trần 3 vòng", hay ghi thêm một đợt trần 5 vòng?
4. Dùng API (Claude, Qwen, Gemini) thay cho mô hình cục bộ cộng GPU như đề cương có được không.
5. Phạm vi: 50 câu dev + 25 câu giữ riêng, 400 cặp TN2, người gán thứ hai gán 30% là đủ chưa.
