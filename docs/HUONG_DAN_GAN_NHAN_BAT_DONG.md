# Hướng dẫn gán nhãn bất đồng giữa các nguồn

Mục đích: đo độ chính xác (precision) của bộ phát hiện bất đồng, và ước lượng số mâu thuẫn
thật bị bỏ sót trong các cặp hệ thống đã loại. Số liệu này dùng cho **mục 5.3 và 6.7** của
luận văn.

> **Đợt đang dùng (cập nhật 15/11/2026).** Số liệu của luận văn lấy từ đợt **phat_lai50**
> (139 cặp: 95 cặp in vào báo cáo, 44 cặp bị loại), gán mù bởi hai người.
> Phiếu cũ `data/nhan/bat_dong_ghi50_phieu.csv` (đợt ghi50, 112 cặp) **chưa từng được gán**
> và không còn dùng; giữ lại chỉ để lưu trữ.

> **Quy tắc bắt buộc khi gán.** Phiếu phải **không chứa cột gợi ý của mô hình**. Đợt gán đầu
> tháng 11/2026 đã hỏng vì người gán nhìn thấy cột `Gợi ý nhãn`: nhãn trùng gợi ý 98,6%, phải
> bỏ toàn bộ và gán lại mù. Khi xuất phiếu mới, xoá hẳn các cột `Gợi ý *` thay vì chỉ ẩn.

## Tệp

Đợt phat_lai50 (đang dùng):

- `data/nhan/gan_nhan_phat_lai50.xlsx`, trang `Bat_dong`: phiếu gán nhãn, 139 cặp, đã xáo
  trộn. Phiếu **không** cho biết hệ thống giữ hay loại cặp nào.
- `data/nhan/bat_dong_phat_lai50_khoa.csv`: khoá đáp án gồm kết luận của hệ thống.
  **Không mở trước khi gán xong.**
- `data/nhan/gan_nhan_mu_nguoi1_ban2.xlsx`, `gan_nhan_mu_nguoi2.xlsx`: phiếu mù đã dùng cho
  lần gán chính thức (không có cột gợi ý).
- `data/nhan/bat_dong_phat_lai50_nhan_mu.csv`: nhãn mù của hai người cộng nhãn chốt sau khi
  thống nhất, dựng từ `nhan_chot.json`. **Đây là mặc định của script chấm** và là nguồn số
  của Bảng 6.10. Phiếu `gan_nhan_phat_lai50.xlsx` của lượt gán đầu có cột gợi ý nên nhãn
  trùng gợi ý 98,6%; chỉ đọc được bằng `--phieu`, không dùng để chấm.
- `scripts/cham_nhan_bat_dong.py`: so nhãn người với khoá, tính κ, precision và số bỏ sót.

Thành phần 139 cặp: **95 cặp hệ thống in vào báo cáo** (51 "không thống nhất", 44 "thông tin
đã thay đổi theo thời gian") và **44 cặp bị lượt kiểm phạm vi loại**.

Đợt ghi50 (lưu trữ): `bat_dong_ghi50_phieu.csv` + `bat_dong_ghi50_khoa.csv`, 112 cặp = 74 in
ra (43 + 31) và 38 bị loại. Trong báo cáo, 74 cặp này **hiện thành 60 mục** vì các cặp cùng
chủ đề được gộp.

## Nhãn

Chỉ dựa vào hai trích dẫn, **kèm ngày đăng (nếu có)**. Lưu ý: chỉ khoảng 1/6 số trích dẫn có
ngày đăng (36/224 ở phiếu ghi50), và rất hiếm cặp có ngày ở cả hai bên, nên phần lớn phải
dựa vào chữ trong trích dẫn. Có thể mở URL để hiểu ngữ cảnh, nhưng **không phán xét bên nào
đúng**.

| Nhãn | Khi nào |
|---|---|
| `mau_thuan` | Cùng đối tượng, cùng đại lượng, cùng thời kỳ, mà hai bên khẳng định khác nhau. Không thấy bên nào là thông tin cũ hơn |
| `cap_nhat` | Cùng đối tượng, cùng đại lượng, nhưng một bên là thông tin cũ: dự kiến, dự thảo, đề xuất, dự báo trước, ước tính sơ bộ. Ghi `A` hoặc `B` vào cột bên mới hơn nếu biết |
| `khac_pham_vi` | Khác đối tượng (phiên bản, tổ chức, văn bản), khác đại lượng (thiết kế với hiện đạt, mục tiêu với thực tế, tổng với nhóm con), hoặc khác thời kỳ |
| `chi_tiet` | Một bên chỉ chi tiết hơn hoặc bổ sung, không phủ định bên kia |
| `khong_ro` | Trích dẫn không đủ để kết luận |

### Thứ tự quyết định

Xét theo đúng thứ tự này, dừng ở bước đầu tiên trả lời được:

1. **Hai bên có nói về cùng một đại lượng không?** Nếu không — khác phiên bản, khác tổ chức,
   khác văn bản, một bên là mục tiêu còn bên kia là thực tế, một bên là tổng còn bên kia là
   nhóm con — thì `khac_pham_vi`. Ngày hiệu lực của một văn bản và ngày áp dụng của một
   điều khoản trong văn bản đó là **hai đại lượng khác nhau**.
2. **Một bên có phủ định bên kia không?** Nếu bên B chỉ nói thêm chi tiết mà không làm bên A
   sai, thì `chi_tiet`. Đây là ranh giới hay lệch nhất giữa hai người gán (23/139 cặp ở đợt
   phat_lai50), nên khi phân vân, hãy hỏi: *nếu chỉ đọc bên A thì người đọc có bị hiểu sai
   không?* Có thì `mau_thuan`, không thì `chi_tiet`.
3. **Có bằng chứng một bên là thông tin cũ hơn không?** Dấu hiệu: chữ "dự kiến", "dự thảo",
   "đề xuất", "dự báo", "ước tính", hoặc ngày đăng cách nhau đủ xa kèm nội dung thay thế
   nhau. Có thì `cap_nhat`, ghi bên mới hơn. Nếu đã rơi vào `khac_pham_vi` ở bước 1 thì
   **giữ `khac_pham_vi`**, không đổi sang `cap_nhat`.
4. Còn lại: `mau_thuan`, hoặc `khong_ro` nếu trích dẫn quá thiếu.

### Ví dụ minh hoạ

Ba ví dụ dưới đây **được viết riêng cho tài liệu, không lấy từ phiếu**, để không lộ kết luận
của bất kỳ cặp nào người gán sẽ gặp.

- "Nghị định quy định mức phạt tối đa 50 triệu đồng" và "Mức phạt tối đa với cá nhân là
  25 triệu đồng" → `khac_pham_vi`: mức chung so với mức áp cho cá nhân, hai đại lượng khác
  nhau (bước 1).
- "Dự thảo đề xuất áp dụng từ giữa năm sau" và "Chính thức áp dụng từ ngày 01/3" →
  `cap_nhat`, bên sau mới hơn (bước 3).
- "Doanh thu quý I đạt 1.200 tỷ đồng" và "Doanh thu quý I đạt 1.050 tỷ đồng" → `mau_thuan`:
  cùng đại lượng, cùng kỳ, hai con số loại trừ nhau (bước 4).

## Quy trình

1. Hai người gán **độc lập**, mỗi người một phiếu riêng không có cột gợi ý. Không trao đổi
   trong lúc gán.
2. Gán xong thì chấm:

   ```powershell
   # nhãn mù + nhãn chốt của phat_lai50 (mặc định) — tái lập đúng số của Bảng 6.10
   python scripts/cham_nhan_bat_dong.py --nhan-chot

   # đợt ghi50 lưu trữ
   python scripts/cham_nhan_bat_dong.py --phieu data/nhan/bat_dong_ghi50_phieu.csv --khoa data/nhan/bat_dong_ghi50_khoa.csv
   ```

   Script in: số ô đã gán, **κ trên 5 nhãn** và **κ gộp hai lớp có ích / không có ích**, rồi
   precision và số bỏ sót theo từng mục.
3. Những cặp hai người gán khác nhau thì thảo luận để thống nhất, ghi **đúng một tên nhãn**
   vào cột `nhan_chot` (hoặc `ghi_chu_1`), không kèm chữ nào khác — ô chứa thêm chú thích sẽ
   bị bỏ qua **mà không báo lỗi**, và cặp đó lùi về nhãn của người 1. Sau đó chạy lại với
   `--nhan-chot`. Không có cờ này thì script chấm theo nhãn người 1.

Ước lượng thời gian: khoảng 1 phút mỗi cặp, tức hơn 2 giờ cho mỗi người với 139 cặp.

## Cách đọc kết quả

- **Precision (có ích)** của một mục = tỷ lệ cặp trong mục đó được người gán là `mau_thuan`
  **hoặc** `cap_nhat` — cả hai đều là thông tin người đọc cần thấy.
- **Đúng mục** = nhãn người trùng mục hệ thống: `mau_thuan` ứng với mục "không thống nhất",
  `cap_nhat` ứng với mục "thông tin đã thay đổi theo thời gian".
- **Bỏ sót** in dạng `x/44` (ghi50: `x/38`): trong số cặp hệ thống đã loại, bao nhiêu cặp
  người gán cho là có ích. Đây **không** phải tỷ lệ bỏ sót của cả hệ thống: chỉ đo được
  trong các cặp đã qua phân xử, còn mâu thuẫn chưa từng được chọn làm ứng viên thì không có
  trong phiếu.
- Chữ "cập nhật" trong tên nhãn, chữ "đã thay đổi" trong kết quả script và tiêu đề "Thông
  tin đã thay đổi theo thời gian" trong báo cáo cùng chỉ một thứ.

## Trạng thái cấu hình (15/11/2026)

Hai tính năng mà tài liệu này mô tả **đã được tắt** sau khi chấm nhãn mù, nên báo cáo mới
không còn giống mô tả ở trên:

- `conflict_detection.kiem_pham_vi: false` — bỏ lượt kiểm phạm vi, vì trên nhãn mù tỷ lệ cặp
  có ích ở nhóm bị loại (45,5%) ngang nhóm được giữ (46,3%), tức lượt kiểm không phân biệt
  được.
- `report.tach_muc_cap_nhat: false` — gộp "thông tin đã thay đổi" vào chung mục "các nguồn
  không thống nhất", vì chỉ 1/44 cặp của mục riêng được người gán công nhận là `cap_nhat`.

Cả hai vẫn là tuỳ chọn; đặt lại `true` trong `config/default.yaml` để quay về hành vi cũ.
Khi gán nhãn cho một đợt chạy mới, kiểm trạng thái hai cờ này trong `config_snapshot` của
đợt đó trước, vì thành phần phiếu phụ thuộc vào chúng.

## Khoá đáp án

Cột `_ben_moi_hon` trong khoá lưu chữ thường (`a`/`b`), còn phiếu yêu cầu ghi `A`/`B`. Script
hiện **không so cột này**, nên khác nhau về chữ hoa không gây sai kết quả; chỉ cần lưu ý khi
đối chiếu bằng tay.
