# Đánh giá lượt gán nhãn đợt 1 (TN2, 180 cặp test) — 15/11/2026

## 1. Độ đồng thuận

| | Giá trị |
|---|---|
| Người 1 gán | 180/180 cặp |
| Người 2 gán | 30 cặp trong phiếu mù bản 2 (+29 cặp từ lượt mù đầu = 59 cặp chung như ghi ở mục 6.3) |
| Đồng ý tuyệt đối 5 mức (30 cặp cùng phiếu) | 14/30 = 47% |
| Đồng ý trục phụ thuộc/độc lập | 22/30 = 73% |
| κ nhị phân (59 cặp, đã ghi trong luận văn) | 0,07 |

Cặp vênh nhiều nhất: D1↔D3 (4), D1↔D2 (4), D2↔D3 (3), D2↔D4 (2), D3↔D4 (2). Nghĩa là
**vênh trải đều khắp thang**, không dồn vào một ranh giới — dấu hiệu của thang nhãn chưa đủ
rõ chứ không phải một ranh giới khó.

## 2. Kiểm máy: nhãn có khớp với văn bản không

Với cặp **cùng ngôn ngữ**, D4 ("đăng lại / dịch nguyên văn") bắt buộc phải có chữ trùng nhau.
Đo bằng tỷ lệ trùng 8-gram (containment) trên toàn văn nguồn:

| Nhãn | n | Trung vị containment |
|---|---|---|
| D4 | 25 | 0,080 |
| D3 | 20 | 0,016 |
| D2 | 20 | 0,021 |
| D1 | 7 | 0,006 |

**D4 gần như không tách khỏi D2/D3 về mức trùng chữ** — trong khi theo định nghĩa thì phải
tách hẳn. Trong 7 cặp D4 có đủ văn bản hai phía để kiểm, **5 cặp có containment < 0,15**.

Đọc tay vài cặp bị cờ cho thấy nhãn D4 đang bị dùng theo nghĩa "cùng nội dung" chứ không
phải "cùng câu chữ":

- `a0fa4ab4` (GD-02): hai bài khác nhau cùng đưa tin một bộ sách giáo khoa thống nhất, không
  trùng câu chữ nào — đúng ra là D2 (cùng chủ trương gốc).
- `a9014359` (CS-03): hai bài báo khác nhau về cùng một luật — D2.
- `fb965fdb`: gán **D1 (độc lập)** nhưng cả hai trang đều là *Quyết định 1671/QĐ-TTg*, một
  trang công báo và một trang cơ sở dữ liệu luật — rõ ràng phụ thuộc.

## 3. Vì sao lệch — chẩn đoán

**Phiếu không cho người gán đủ thông tin để phân biệt D3/D4.** Phiếu chỉ có trích dẫn và
**600 ký tự đầu trang** của mỗi bên. Với chừng đó không thể biết bài B có ghi nguồn bài A hay
không (D3), cũng không thể biết hai bài có trùng câu chữ không (D4). Người gán buộc phải suy
đoán từ nội dung — và suy đoán đó hội tụ về "hai bên nói cùng một chuyện".

**Một phần nguồn không có văn bản để kiểm.** 109/360 lượt nguồn có dưới 50 shingle (gần như
không có chữ): nhiều nhất là `thuvienphapluat.vn` (16), `laodong.vn` (5), `congbao.chinhphu.vn` (4).
Với các nguồn này thì cả người lẫn máy đều không kiểm được nguyên văn.

**Lệch lớp.** 85,6% số cặp là phụ thuộc; chỉ 3 cặp D0. κ phạt rất nặng trong tình huống này,
nên κ thấp vừa phản ánh nhãn kém vừa phản ánh cách rút mẫu.

## 4. Kết luận và đề xuất thiết kế lượt gán lại

Nhãn đợt 1 **dùng được ở mức nhị phân thô** (phụ thuộc / độc lập, đồng ý 73%) nhưng
**không dùng được ở mức năm bậc** — nhất là D4, hiện không phản ánh định nghĩa. Gán lại là
hợp lý, và nên đổi bốn thứ:

1. **Rút gọn thang còn ba mức**: *cùng văn bản gốc* (D4+D3 cũ: chép, dịch, dẫn lại) — *cùng
   nguồn sơ cấp* (D2) — *độc lập* (D0+D1). Thang năm bậc không đạt đồng thuận và luận văn
   cũng chỉ dùng trục nhị phân.
2. **Đưa bằng chứng vào phiếu, không bắt người suy đoán**: kèm sẵn tỷ lệ trùng 8-gram, các
   đoạn trùng dài nhất, và câu có tên miền/tên toà soạn bên kia xuất hiện trong bài. Ba thứ
   này tính bằng mã, không tốn API.
3. **Rút mẫu theo tín hiệu** (xem `KE_HOACH_10_NGAY_RA_SOAT.md`), và cố ý lấy thêm cặp có
   khả năng độc lập để tỷ lệ lớp bớt lệch — nếu không κ sẽ lại gần 0.
4. **Bỏ các cặp không có văn bản** ở cả hai phía ra khỏi mẫu, hoặc tải lại trang trước khi
   gán; nếu không, nhãn cho những cặp đó không kiểm chứng được bằng bất kỳ cách nào.

Dữ liệu chi tiết từng cặp: `audit_nhan_dot1.json` (cid, nhãn, loại cặp, containment, độ dài
văn bản hai phía).
