# Bước 0–2 của kế hoạch sửa đổi — đã cài, chờ tải lại toàn văn (15/11/2026)

## Đã thêm vào repo

| Tệp | Việc |
|---|---|
| `src/vi_research_agent/evidence/toan_van.py` | Kho toàn văn tải lại (`data/toan_van/`, băm URL, HTML nén gzip). **Không sửa `runs/*.json`**; chỉ ghi đè bản của lần chạy khi bản mới DÀI HƠN |
| `src/vi_research_agent/evidence/tin_hieu_provenance.py` | Ba tín hiệu nguồn gốc: `trung_nguyen_van` (containment cụm 8 từ), `dan_nguon` (liên kết `<a href>` sang miền bên kia, hoặc tên toà soạn **trong ngữ cảnh dẫn nguồn**), `cung_van_ban_goc` (số hiệu văn bản pháp quy, tên tài liệu trong ngoặc kép) |
| `scripts/tai_lai_toan_van.py` | Tải lại toàn văn + HTML; tôn trọng robots.txt qua `CongTruyCap`; `--chi-nhan` giới hạn vào URL có trong phiếu nhãn |
| `scripts/do_tin_hieu_provenance.py` | Hiệu chỉnh ngưỡng trên **dev**, đánh giá trên **test** gán mù, cộng đối chứng âm dựng tự động |
| `tests/test_tin_hieu_provenance.py` | 8 test. Toàn bộ: 699 test xanh với hai hash seed |

## Kết quả HIỆN TẠI — đo trước khi tải lại toàn văn

Ngưỡng containment chọn trên dev: **0,08**.

| Tín hiệu | Độ nhạy | Độ đặc hiệu | J | MCC |
|---|---|---|---|---|
| Hiện tại (cosine/cụm) | 0,617 | 0,423 | +0,040 | +0,029 |
| Trùng nguyên văn | 0,188 | 0,885 | **+0,073** | +0,067 |
| Dẫn nguồn | 0,006 | 1,000 | +0,006 | +0,031 |
| Cùng văn bản gốc | 0,097 | 0,923 | +0,020 | +0,025 |
| Ba tín hiệu nguồn gốc | 0,227 | 0,808 | +0,035 | +0,030 |

Đối chứng âm dựng tự động (400 cặp ghép từ hai câu hỏi khác nhau — độc lập theo cấu trúc):
ba tín hiệu chỉ gắn cờ **2/400 = 0,5%**. Nghĩa là chúng **sạch**, chỉ **thưa**.

Ghi chú: bản đầu của `dan_nguon` khớp tên toà soạn suông, gắn cờ 4,2% số cặp đối chứng âm
(báo điện tử nhắc tên nhau ở box tin liên quan). Nay bắt buộc tên phải nằm trong ngữ cảnh
"Theo X", "X cho biết", "dẫn nguồn X"… — tỷ lệ báo nhầm về 0%.

## Vì sao phải tải lại toàn văn trước khi kết luận

Ba tín hiệu trên **không có gì để khớp** nếu không có chữ. Trong 180 cặp test, 109/360 lượt
nguồn có dưới 50 cụm 8 từ. `dan_nguon` còn cần HTML để đọc liên kết — các lần chạy chỉ lưu
`raw_text`, không lưu HTML, nên hiện gần như không có liên kết nào để đọc.

**Lệnh cần chạy trên máy bạn** (chỉ dùng mạng, không gọi API, không tốn tiền):

```powershell
cd D:\master\Theise\agent
.\.venv\Scripts\Activate.ps1
python scripts/tai_lai_toan_van.py --dot phat_lai50 --chi-nhan --kiem-tra   # xem trước
python scripts/tai_lai_toan_van.py --dot phat_lai50 --chi-nhan              # tải thật
```

- **201 URL** cần tải (nguồn có dưới 3.000 ký tự trong các cặp đã gán nhãn), nhiều nhất là
  `thuvienphapluat.vn` (27), `laodong.vn` (7), `luatvietnam.vn` (6), `nhandan.vn` (6).
- Có giãn cách giữa các lượt theo robots.txt nên mất khoảng 10–20 phút.
- Chạy lại lệnh thì URL đã tải được bỏ qua; dừng giữa chừng không mất gì.

Tải xong, chạy lại phép đo:

```powershell
python scripts/do_tin_hieu_provenance.py
```

## Điểm quyết định (không đổi)

Nếu sau khi có toàn văn mà **độ nhạy vẫn dưới ≈0,80 với độ đặc hiệu ≈0,70** thì **không tổ
chức đợt gán 300 cặp** — power để MCC loại trừ 0 vẫn dưới 15% (mô phỏng ở
`docs/KE_HOACH_SUA_DOI_VA_DU_BAO.md`). Khi đó giữ kết luận âm và viết phần chẩn đoán này vào
chương thảo luận: *tín hiệu bề mặt không mang thông tin vì các cặp vốn được chọn theo cùng
một nhận định; tín hiệu nguồn gốc thì sạch nhưng quá thưa trong dữ liệu báo chí tiếng Việt*.
