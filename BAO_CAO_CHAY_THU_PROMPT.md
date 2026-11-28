# Chạy thử prompt bước 1 / 3 / 6 — 19/09/2026

## Đây KHÔNG phải số liệu Chương 4

Lần chạy này dùng LLM của nền tảng Claude Science, **không** dùng khoá API và
cấu hình model của repo, và **không** có truy xuất web thật (bước 2 bị thay
bằng tài liệu có sẵn). Vì vậy:

- Không có con số EEC/IR nào được sinh ra và không có gì được ghi vào `runs/`.
- Mọi số trong báo cáo này chỉ nói về **hợp đồng định dạng giữa prompt và mã
  parse** và về **độ nhạy của prompt**, không nói về chất lượng hệ thống.
- Khi bạn có khoá API, phải chạy lại bằng đúng model trong `config/default.yaml`
  thì mới lấy được số cho luận văn.

Mục đích: lộ lỗi định dạng trước khi bạn tiêu tiền cho lượt chạy thật đầu tiên.

## Dữ liệu đầu vào (đều có thật trong repo, không bịa)

| Bước | Đầu vào |
|---|---|
| 1 | 15 câu hỏi trong `data/eval/bo_cau_hoi_3_linh_vuc.json` (5 kinh tế, 5 xã hội, 5 pháp luật) |
| 3 | 10 đoạn tin tiếng Việt thật kèm URL từ `data/eval/vifactcheck_sample.json` — 7 chủ đề giáo dục, 3 lạc đề (du lịch, thể thao) để kiểm độ chính xác |
| 6 | 11 nhận định + bằng chứng do chính bước 3 bóc tách ra ở trên |

Adapter `HostLLMClient` dựng lại đúng cách `AnthropicClient.complete_json` ghép
câu lệnh JSON rồi gọi `extract_json` dùng chung, nên cái được đo là prompt của
repo chứ không phải một đường parse dễ dãi hơn. Một khác biệt đã biết: model
của nền tảng từ chối tham số `temperature`, nên lần chạy này không cố định
`temperature=0.2` như provider thật — ảnh hưởng độ ổn định lặp lại, không ảnh
hưởng điều đang đo.

## Bước 1 — lập kế hoạch: đạt

15/15 câu hỏi parse được, không lỗi. Mọi kế hoạch có 6-8 truy vấn con (yêu cầu
tối thiểu 4), đều có ít nhất một truy vấn tiếng Anh, `domain_hint` luôn nằm
trong danh sách đóng, `rationale` không rỗng ở bất kỳ truy vấn nào, id do mã
sinh nên không có trùng lặp giữa 104 truy vấn con.

## Bước 3 — bóc tách: PHÁT HIỆN LỖI, đã sửa

Prompt cũ chỉ đưa cho model **danh sách truy vấn con**, không bao giờ đưa **câu
hỏi nghiên cứu gốc**. Truy vấn con do bước 1 sinh ra là chuỗi từ khoá tối ưu cho
công cụ tìm kiếm (`"Quy chế tuyển sinh đại học 2024 2025 thay đổi thủ tục đăng
ký dự thi"`), và model coi chúng là **điều kiện khớp**: một bài báo năm 2023 về
thủ tục nhận hồ sơ đăng ký dự thi năng khiếu trả về `{"items": []}` vì không
khớp "2024 2025", dù nó trả lời đúng câu hỏi gốc.

Sửa trong `step3_extraction.py`: đưa câu hỏi gốc vào đầu khối ngữ cảnh, nói rõ
truy vấn con chỉ dùng để phân loại, và cho phép `sub_query_id = null` khi nhận
định liên quan đến câu hỏi gốc nhưng không truy vấn con nào khớp (mã parse vốn
đã hạ id lạ xuống `None` nên không cần đổi lược đồ).

Đo lại, 10 tài liệu, 3 lần chạy mỗi phương án:

| Phương án | Nhận định giữ lại (TB) | Khoảng | Tài liệu sinh được nhận định (TB) | Trích dẫn bịa |
|---|---|---|---|---|
| prompt cũ | 2,3 | 1-4 | 1,3 | 0 |
| prompt đã sửa | 9,3 | 7-11 | 2,7 | 0 |

Phần tăng **không** đến từ việc nới lỏng độ chính xác: trong hai lần chạy có
đối chiếu từng tài liệu, ba tài liệu lạc đề (khách sạn, máy bay, bóng đá) và bài
về Bồ Đào Nha đều trả rỗng ở cả hai phương án; phần tăng nằm trọn ở ba bài giáo
dục đúng chủ đề. Bài về bạo lực học đường tại Hàn Quốc cũng trả rỗng — đúng, vì
câu hỏi giới hạn ở Việt Nam.

**Điều đáng chú ý cho luận văn**: 0 trích dẫn bịa trong 60 lượt gọi tài liệu.
Bộ lọc nguyên văn ở bước 3 không loại mục nào, tức là ràng buộc "quote phải
nguyên văn" được model tuân thủ trên văn bản tin tiếng Việt dài 2-5 nghìn ký tự.
Đây là mức của model nền tảng, cần đo lại trên model thật của bạn.

## Bước 6 — báo cáo song ngữ: đạt

11 nhận định vào, 11 câu có trích dẫn ra. Không có `claim_id` bịa, không nhận
định nào bị bỏ sót, `text_vi` luôn là tiếng Việt có dấu, `text_en` không lẫn
tiếng Việt, `summary_vi`/`summary_en` đúng ngôn ngữ. URL nguồn gắn vào từng câu
lấy từ bảng tra `source_by_id` chứ không từ chuỗi LLM trả về, nên không có rủi
ro gán sai nguồn.

## Ba chỗ mất mát âm thầm — đã bổ sung đếm

Đọc mã ba bước, cả ba đều có nhánh "bỏ qua rồi đi tiếp". Đúng về chịu lỗi,
nhưng im lặng thì ở Chương 4 chúng hiện ra dưới dạng con số thấp không giải
thích được — nguồn mất vì JSON hỏng trông y hệt nguồn không liên quan.

| Bước | Trước | Sau |
|---|---|---|
| 1 | một truy vấn con sai lược đồ làm `ValidationError` sập cả lần chạy | bỏ riêng truy vấn hỏng, ghi cảnh báo; **dừng sớm** nếu không còn truy vấn nào hợp lệ (thay vì để bước 2 chạy với kế hoạch rỗng) |
| 3 | JSON hỏng / trích dẫn không nguyên văn / `sub_query_id` lạ / thiếu trường: bỏ im lặng | đếm cả bốn loại và ghi cảnh báo kèm số mục giữ lại |
| 6 | Claim bị LLM bỏ sót biến mất khỏi báo cáo không dấu vết | đếm Claim vắng mặt, `claim_id` lạ, và câu thiếu một vế ngôn ngữ |

Cảnh báo bước 6 đáng theo dõi nhất trong lượt chạy thật: ngữ cảnh nhiều Claim
dễ chạm trần `max_tokens=8192`, khi đó báo cáo vẫn trông hoàn chỉnh trong khi
bằng chứng đã tốn tiền thu thập bị bỏ phí.

## Kiểm thử

`tests/test_mat_mat_am_tham.py` (6 test) pin **việc mất mát được đếm**, không
pin "không có mất mát". Toàn bộ bộ test: **224 xanh**, không cần mạng, không
cần khoá API.

## Việc còn lại thuộc về bạn

1. Chạy lại bước 3 bằng model thật để lấy tỷ lệ trích dẫn bịa cho Chương 4 —
   con số 0/60 ở đây là của model nền tảng, không thay được.
2. Theo dõi cảnh báo bước 6 trong lượt chạy đầu; nếu có Claim bị bỏ sót, cân
   nhắc chia báo cáo theo lô thay vì tăng `max_tokens`.
