# Lệnh cho hai lần chạy dài

Duyệt xong 25 câu và bảng domain, rồi chạy theo thứ tự:

```powershell
cd D:\master\Theise\agent
.\.venv\Scripts\Activate.ps1
python scripts/ap_phan_loai_domain.py --ghi        # ghi bảng domain đã duyệt vào config
python -m pytest tests -q                          # phải xanh hết
```

## Khung 2 (khoảng 7 giờ): ghi snapshot 25 câu giữ riêng

```powershell
$env:VIRA_SNAPSHOT_THU_MUC = "data/snapshots/giu_rieng"
python scripts/chay_hang_loat.py data/eval/bo_cau_hoi_giu_rieng_25.json --ten giu_rieng25 --kiem-tra
python scripts/chay_hang_loat.py data/eval/bo_cau_hoi_giu_rieng_25.json --ten giu_rieng25 --snapshot ghi --tran-claude 8
```

- Snapshot của 25 câu này nằm ở thư mục **riêng** (`giu_rieng`), không trộn với `mac_dinh` của 50 câu.
- Nếu lần chạy bị dừng, chạy lại đúng lệnh trên; các câu đã xong sẽ được bỏ qua.
- **Không đọc báo cáo** của 25 câu này. Chỉ báo tôi là đã chạy xong.

## Khung 4 (khoảng 10 giờ): phát lại đầy đủ 50 câu

```powershell
$env:VIRA_SNAPSHOT_THU_MUC = "data/snapshots/mac_dinh"
python scripts/chay_hang_loat.py data/eval/bo_cau_hoi_50.json --ten phat_lai50 --kiem-tra
python scripts/chay_hang_loat.py data/eval/bo_cau_hoi_50.json --ten phat_lai50 --snapshot phat_lai --tran-claude 14
```

- Lần này dùng tên đợt **mới** (`phat_lai50`), nên đợt `ghi50` cũ được giữ nguyên để so sánh.
- Phát lại từ snapshot nên không tốn credit Tavily. Kế hoạch cũng được lấy từ snapshot (`snapshot_ke_hoach`).
- `--tran-claude` là trần chi phí Claude cho cả đợt. Số dự kiến khoảng $6 cho 25 câu và $12 cho 50 câu; trần 8 và 14 chừa chỗ cho câu lỗi phải chạy lại.
- Hạn mức cần có (đo từ ghi50): Tavily khoảng 486 truy vấn, tệ nhất khoảng 600; Claude khoảng $18 cho cả hai đợt.

Hết hạn mức của bất kỳ mô hình nào thì đợt dừng; bổ sung hạn mức rồi chạy lại đúng lệnh.
