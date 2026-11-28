# Ghi chú phương pháp — bộ dữ liệu thu thập 12/9/2026

## Hai tệp kèm theo

- `bo_cau_hoi_3_linh_vuc.json` — 15 câu hỏi (5 mỗi lĩnh vực) + 79 URL nguồn thật
- `cap_trung_lap_tieng_viet.json` — 16 cụm trùng lặp, 52 URL bản đăng lại có nhãn

## Cách thu thập

Toàn bộ URL đến từ kết quả tìm kiếm web thật. Không URL nào được suy đoán từ mẫu
hoặc dựng lại từ trí nhớ. Đổi lại, bộ dữ liệu bị giới hạn ở những gì công cụ tìm
kiếm trả về trong khoảng 10 lượt truy vấn — không phải một khảo sát hệ thống.

## Điều cần làm trước khi dùng làm nhãn vàng

Tôi **chưa tải toàn văn từng bài** để so khớp câu chữ. Nhãn `verbatim` /
`paraphrase` được gán dựa trên: tiêu đề trùng, sapo trùng trong đoạn trích kết
quả tìm kiếm, slug URL trùng, hoặc nguồn tự khai báo. Ước lượng khoảng 70–75%
nhãn đúng như gán, sai số tập trung ở ranh giới verbatim/paraphrase.

Quy trình xác minh đề xuất:

1. Tải toàn văn 52 URL bản đăng lại + 16 URL gốc
2. Tách từ (VnCoreNLP hoặc underthesea), chuẩn hóa dấu
3. Tính Jaccard trên 3-gram từ → phân tách verbatim (≥0.8) / paraphrase (0.3–0.8)
4. Tính cosine trên BGE-M3 → so sánh với Jaccard, xem cặp nào lệch nhiều
5. Duyệt thủ công các cặp lệch và toàn bộ nhãn `common_source`

Bốn cặp có nhãn **tự khai báo** dùng được ngay không cần duyệt: C04
(en.vneconomy ghi rõ dịch bằng AI từ bản tiếng Việt; vietnam.vn/en giữ slug tiếng
Việt), C07 (investing.com ghi "Theo Vietstock"), C14 (meinvoice tự dẫn link nội bộ).

## Bốn phát hiện ảnh hưởng đến thiết kế hệ thống

### 1. Trùng lặp nội bộ một domain (cụm C13)

ThuVienPhapLuat có ít nhất 4 bài về cùng nội dung biểu thuế TNCN 5 bậc, khác URL,
nội dung trùng lớn. Bộ lọc theo domain bỏ sót hoàn toàn kiểu này vì nó *không*
liên quan đến nhiều domain. Đề nghị: gộp theo domain **trước** khi gộp theo nội
dung, hoặc coi mỗi domain là một siêu nút trong đồ thị phụ thuộc.

### 2. Trùng lặp nội bộ tập đoàn (cụm C06)

CafeF, CafeBiz, Soha, Kenh14 đăng cùng một bài, tiêu đề và slug trùng 100%, cùng
bút danh, trong vòng 3 tiếng sáng 1/9/2026. Bốn domain khác nhau nhưng cùng
VCCorp. Nếu chỉ đếm domain thì EEC = 4; thực tế = 1. Tương tự với
baochinhphu.vn ↔ xaydungchinhsach.chinhphu.vn (C02) và vov.vn ↔ vov2.vov.vn (C03).

Gợi ý: dựng sẵn một bảng ánh xạ domain → cơ quan chủ quản cho khoảng 50–100
báo điện tử lớn của Việt Nam. Chi phí thấp, hiệu quả cao, và là một đóng góp
cụ thể có thể nêu trong Chương 4.

### 3. Loại quan hệ `common_source` — chỗ vector similarity thất bại

Cụm C10 là ví dụ rõ nhất: VnExpress và VietnamNet cùng dự diễn đàn Bộ NN&MT ngày
25/11/2025, cùng dẫn con số 409 người chết và ~85.100 tỷ đồng, nhưng tiêu đề và
câu chữ khác hẳn. Hai bài này **không** sao chép nhau — vector similarity sẽ cho
điểm thấp và hệ thống kết luận "hai nguồn độc lập". Về mặt bằng chứng thì chỉ có 1.

Cụm C11 tương tự: VnExpress, Nhân Dân, Báo Đấu thầu đều viết riêng nhưng cùng
trích Thông báo 157/TB-VPCP ngày 5/4.

Đây là **âm tính giả có hệ thống**, không phải nhiễu ngẫu nhiên, và nó làm EEC bị
thổi lên chứ không phải hạ xuống — tức là đúng chiều rủi ro mà đề án đang muốn
chặn (mục 2 của proposal: "hệ thống có thể đánh giá quá cao độ tin cậy").

Đề nghị bổ sung cạnh loại `common_source` vào đồ thị mục 5.4, phát hiện qua:
- số hiệu văn bản trùng khớp (`157/TB-VPCP`, `Nghị định 320/2026/NĐ-CP`)
- bộ số liệu đặc thù trùng khớp (409 người + 85.100 tỷ + ngày 25/11)
- tên cơ quan phát ngôn + ngày sự kiện trùng khớp

Ba tín hiệu này rẻ hơn nhiều so với embedding và bắt được đúng ca mà embedding bỏ sót.

### 4. Tín hiệu ngôn ngữ từ URL không đáng tin (cụm C09)

`lythuongkiet.ninhbinh.gov.vn/en/pho-diem-ky-thi-tot-nghiep-thpt-nam-2026` có tiền
tố `/en/` nhưng nội dung tiếng Việt. Ngược lại,
`vietnam.vn/en/gdp-nua-dau-nam-2026-tang-8-18-...` có slug tiếng Việt nhưng nội
dung tiếng Anh. Nếu suy ngôn ngữ từ URL để chọn giữa
`same_language_threshold` và `cross_language_threshold`, hệ thống sẽ áp sai ngưỡng
ở cả hai ca. Nên phát hiện ngôn ngữ từ nội dung, và dùng slug chỉ như *tín hiệu
phụ trợ để tìm cặp song ngữ ứng viên*, không dùng để phân loại.

## Khoảng trống của bộ dữ liệu này

- Chưa có cặp xuyên ngôn ngữ nào ngoài lĩnh vực kinh tế. Cần bổ sung cho pháp luật
  và thời sự xã hội trước khi hiệu chỉnh ngưỡng xuyên ngôn ngữ.
- Mới có 4 ca `translation` — quá ít để hiệu chỉnh ngưỡng đáng tin. Nguồn nên
  khai thác thêm: cặp vietnamplus.vn ↔ en.vietnamplus.vn, vietnamnet.vn ↔
  vietnamnet.vn/en, vnexpress.net ↔ e.vnexpress.net, nhandan.vn ↔ en.nhandan.vn.
  Các cặp này có cấu trúc URL song song, có thể thu thập tự động hàng nghìn cặp.
- Chưa có ca âm tính khó: hai bài **thật sự độc lập** nhưng cùng chủ đề và có độ
  tương đồng cao. Không có nhóm này thì không đo được tỷ lệ gộp nhầm, và ngưỡng
  hiệu chỉnh sẽ lệch về phía gộp quá tay.

## Lưu ý về thời gian

Một số link là bài năm 2025, giữ lại vì là nguồn gốc của chuỗi dẫn lại. Nên chạy
kiểm tra HTTP status toàn bộ trước khi dùng — báo điện tử Việt Nam thay đổi cấu
trúc URL khá thường xuyên.
