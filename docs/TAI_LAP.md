# Tái lập số liệu của luận văn

*Cập nhật 21/11/2026. Mỗi bảng và hình có số liệu trong luận văn được liệt kê kèm **nguồn dữ liệu**
và **lệnh chạy lại**. Bảng nào chỉ là mô tả thiết kế (không có số đo) thì ghi “không có số liệu”.*

Chuẩn bị một lần:

```powershell
cd D:\master\Theise\agent
.\.venv\Scripts\Activate.ps1
```

Phần lớn lệnh dưới đây chạy **offline** trên dữ liệu đã lưu trong `runs/`, `ket_qua/` và `data/`.
Ba lệnh có gọi mô hình được đánh dấu **(API)**.

## 1. Bảng và hình có số liệu

| Mục | Bảng / Hình | Nguồn dữ liệu | Lệnh tái lập |
|---|---|---|---|
| 2.7 | Bảng 2.1. EEC theo số nguồn thô | `runs/*.json` của đợt `phat_lai50` | ⚠ chưa có script riêng — xem mục 3 |
| 3.1 | Bảng 3.2. TN1 bốn phiên bản văn bản | `ket_qua/tn1/tn1_tai_lai/` | `python scripts/tn1_danh_gia.py --ten tn1_tai_lai` |
| 4.8 | Bảng 4.3 + Hình 4.1. Mô phỏng EEC | sinh tại chỗ từ phân bố số nguồn của `phat_lai50` | `python scripts/mo_phong_eec.py` (~2 phút; `--nhanh --lap 10` để xem nhanh) |
| 6.1 | Bảng 6.1. Các đợt chạy | `ket_qua/hang_loat/*/tien_do.jsonl` | ⚠ chưa có script riêng — xem mục 3 |
| 6.2 | Bảng 6.2. Chỉ số vận hành | `ket_qua/giu_rieng25_chot/tong_hop_phat_lai50_v2.csv` | ⚠ chưa có script riêng — xem mục 3 |
| 6.2 | Bảng 6.3. Theo lĩnh vực | như trên | ⚠ chưa có script riêng |
| 6.3 | Bảng 6.4. Kết quả TN2 (F1/MCC các baseline) | `data/nhan/nhan_chot.json`, `data/nhan/tn2_phat_lai50.dac_trung.json` | `python scripts/tn2_danh_gia.py data/nhan/tn2_nhan_chot.xlsx` |
| 6.3.1 | Bảng 6.5 + Bảng 6.6. Độ phủ, độ chính xác theo tín hiệu | `runs/*.json`, `nhan_chot.json` | `python scripts/tn2_do_phu.py` → `ket_qua/tn2/do_phu.json` |
| 6.3.2 | Bảng 6.7. Ba tín hiệu nguồn gốc | `data/toan_van/` (kho tải lại), `nhan_chot.json` | `python scripts/do_tin_hieu_provenance.py` → `ket_qua/tn2/tin_hieu_provenance.json`<br>Đo lại ở nhát cắt D3+: thêm `--nguong-nhan D3`<br>Tải lại toàn văn trước nếu kho trống: `python scripts/tai_lai_toan_van.py --dot phat_lai50 --chi-nhan` |
| 6.3.3 | Bảng 6.8. Ngưỡng nhãn D3+ (các hàng MAE và tỷ lệ cặp) | `data/nhan/tn2_nhan_chot.xlsx`, `runs/` | `python scripts/tn2_danh_gia.py data/nhan/tn2_nhan_chot.xlsx --nguong-nhan D3 --chi-test`<br>Hai hàng κ và AUC vẫn tính bằng mã rời; các hàng MAE và bootstrap ra đúng số trong bảng |
| 6.3.3 | Lượt gán bằng mô hình (Gemini 53/59 cặp D2; mô hình ngoài 51/59) | `ket_qua/tn2/nhan_mo_hinh_gemini.json`, `ket_qua/tn2/nhan_mo_hinh_59cap.json` | **(API)** `python scripts/tn2_gan_mo_hinh.py --ra ket_qua/tn2/nhan_mo_hinh_gemini.json` · xem prompt: `--kiem-tra` |
| 6.4.1 | Bảng 6.9. Sai số so với EEC theo nhãn người | `data/nhan/tn2_nhan_chot.xlsx`, `runs/` | `python scripts/tn2_danh_gia.py data/nhan/tn2_nhan_chot.xlsx --chi-test` — in MAE và khoảng tin cậy từng phương pháp, hạt giống cố định nên **ra đúng số in trong luận văn** |
| 6.4.2 | Bảng 6.10. Độ nhạy EEC với ngưỡng | như trên | `python scripts/verify_calibration.py` — **cần `sentence-transformers`** (nạp BGE-M3); nếu chưa cài thì số lấy từ `ket_qua/tn2/tn2_nhan_chot.json` |
| 6.5 | Bảng 6.11. Ba lần chạy thử TN3 | `ket_qua/tn3/ba_lan_chay_thu.csv` | `python scripts/tn3_danh_gia.py --ten tn3_chinh` |
| 6.5.3 | Bảng 6.12 + Hình 6.1. Mức thổi phồng của số nguồn thô | `ket_qua/tn3/tn3_thoi_phong_nguon.csv` | ⚠ hình dựng lại trong phiên — xem mục 3 |
| 6.6 | Bảng 6.13, Bảng 6.14 + Hình 6.2. TN4 | `ket_qua/tn4/*.csv` | `python scripts/tn4_mo_phong.py --ten phat_lai50` |
| 6.7 | Bảng 6.15. Bất đồng theo nhãn người | `data/nhan/bat_dong_phat_lai50_nhan_mu.csv` | `python scripts/cham_nhan_bat_dong.py --nhan-chot` |
| 6.8 | Bảng 6.16. Phân loại cờ số liệu | `runs/*.json` (`bao_cao_kiem_tra`) | ⚠ phân loại có phần đọc tay — xem mục 3 |
| 6.9 | Bảng 6.17. Nhất quán song ngữ | `ket_qua/song_ngu/*.csv` | ⚠ chưa có script riêng |
| 6.9 | Bảng 6.18. Điểm mô hình chấm dịch so với người | `ket_qua/cham_dich/doi_chieu.json` | `python scripts/cham_dich_doi_chieu.py` · chấm lại bằng mô hình: **(API)** `python scripts/cham_dich_mo_hinh.py` |
| 6.10 | Bảng 6.19. Tập giữ riêng so với tập dev | `ket_qua/giu_rieng25_chot/tong_hop_giu_rieng25_chot_v2.csv` | ⚠ chưa có script riêng |
| 6.11 | Bảng 6.20. Lỗi theo bước | tổng hợp từ các mục trên | không có số đo mới |
| A | Bảng A.1. Cấu hình | `config/default.yaml` | đọc trực tiếp |

Bảng chỉ mô tả thiết kế, không có số liệu: 1.1, 3.1, 3.3, 3.4, 4.1, 4.2, 5.1, 5.2, 5.3, B.1.

## 2. Chạy lại toàn bộ thực nghiệm từ đầu

Chỉ cần khi muốn dựng lại dữ liệu thô. Tốn API và nhiều giờ; các lệnh và trần chi phí nằm trong
`docs/LENH_CHAY_DOT_CHINH.md`. Thứ tự: `chay_hang_loat.py` (đợt chạy) → `ap_dung_lai.py` (áp các
chính sách hậu kỳ) → các script đánh giá ở mục 1.

Đợt dùng cho luận văn: `phat_lai50` (50 câu tập phát triển), `phat_lai50_du_vong` (8 câu chạy bù đủ
3 vòng), `giu_rieng25_chot` (25 câu giữ riêng, cấu hình đã khoá).

## 3. Chỗ chưa tái lập được bằng một lệnh

Sáu bảng trong mục 1 được tính bằng mã viết trong phiên làm việc chứ chưa đóng thành script:
Bảng 2.1, 6.1, 6.2, 6.3, 6.17, 6.19, cùng Hình 6.1, hai hàng κ/AUC của Bảng 6.8 và phần phân loại cờ của Bảng 6.16. Dữ liệu
gốc đều còn (`runs/`, `ket_qua/`), nhưng người đọc phải tự viết lại phép tổng hợp.

Việc cần làm nếu muốn khép kín lời hứa ở Đóng góp 4: gom các phép tổng hợp đó vào một script
`scripts/tong_hop_dot.py` nhận tên đợt và in đúng các bảng trên. Ước tính nửa ngày.

## 4. Các lệnh đã được chạy thử

Ngày 21/11/2026 tôi chạy thử từng lệnh ở mục 1 trên máy này. Kết quả: `tn2_do_phu.py`,
`tn2_danh_gia.py`, `tn4_mo_phong.py`, `cham_nhan_bat_dong.py`, `cham_dich_doi_chieu.py`,
`tn1_danh_gia.py`, `tn3_danh_gia.py`, `mo_phong_eec.py`, `do_tin_hieu_provenance.py` đều chạy
xong và in đúng số của luận văn. Riêng `verify_calibration.py` cần gói `sentence-transformers`.

## 5. Kiểm nhanh rằng mọi thứ còn chạy

```powershell
python -m pytest tests -q          # 699 test, khoảng 1 phút
python scripts/tn2_do_phu.py       # in lại Bảng 6.5 và 6.6
python scripts/mo_phong_eec.py --nhanh --lap 10
```
