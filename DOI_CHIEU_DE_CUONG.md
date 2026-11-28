# Đối chiếu đề cương ↔ mã nguồn (19/09/2026)

Đối chiếu từng cam kết trong `research_proposal_LeMinhTrung.pdf` với trạng thái
thật của repo. Cột "Bằng chứng" trỏ tới chỗ kiểm được, không phải mô tả ý định.

## 1. Mục tiêu cụ thể (mục 3.2)

| Cam kết | Trạng thái | Bằng chứng |
|---|---|---|
| Phân tích không gian thiết kế theo Huang và cộng sự (2025) | Đạt | `config/default.yaml` chú thích từng lựa chọn theo trục Bảng 1 |
| EEC + IR | Đạt | `evidence/metrics.py`, `evidence/dependency_graph.py` |
| Gộp nguồn + phát hiện phụ thuộc, gồm xuyên ngôn ngữ | Đạt | 6 tín hiệu phụ thuộc; hai ngưỡng tách riêng cùng/khác ngôn ngữ |
| Bộ đánh giá 4 chiều | Đạt | `evaluation/harness.py`: `coverage`, `mean_independence_ratio`, `citation_accuracy`, `ReportQualityScores` |
| Báo cáo song ngữ, thuật ngữ nhất quán | Đạt | `step6_report_synthesis.py`, `terminology/glossary.py` |

## 2. Năm trục thiết kế (Bảng 1)

| Trục | Cam kết | Trạng thái |
|---|---|---|
| Động cơ tìm kiếm | API + trình duyệt trực tiếp + đầu nối nguồn đặc thù | **Một phần** — Tavily và OpenAlex xong; `direct_access_domains: []` còn rỗng |
| Tiền xử lý | Tách từ bắt buộc + chuẩn hoá dấu | Đạt (`preprocessing/vietnamese_text.py`) |
| Luồng công việc | Động nhưng có trần bước và sàn truy vấn | Đạt (21/09) — vòng nghiên cứu trong `orchestrator.run()`: bước 2→3 lặp, điều kiện chạy tiếp là số nguồn phân biệt theo từng nhánh (`min_sources_per_sub_query`), truy vấn vòng sau do model viết lại (`pipeline/vong_nghien_cuu.py`); bốn điều kiện dừng; `max_search_rounds: 1` là chế độ luồng tĩnh để chạy đối chứng |
| Gộp bằng chứng | Hai ngưỡng tương đồng | Đạt |
| Kiến trúc tác tử | Một tác tử mô-đun, không đa tác tử | Đạt |

## 3. Thực nghiệm (mục 5.4–5.5)

| Cam kết | Trạng thái |
|---|---|
| Ablation ba nhóm tín hiệu + so với đếm nguồn thường | Đạt, và rộng hơn: 6 tín hiệu, mốc `khong_tin_hieu` |
| PhoMT + MTet kiểm chứng tương đương xuyên ngữ | **Một phần** — PhoMT mẫu n=40 (`calibration_results.md`); MTet chưa dùng |
| ViFactCheck làm nguồn nhận định đầu vào | Đạt (`data/eval/vifactcheck_sample.json`) |
| Model chấm điểm tách khỏi model viết báo cáo | Đạt (`llm.report` ≠ `llm.scoring`) |
| Cố định phiên bản model suốt thử nghiệm | **Chưa** — `llm.scoring.model` còn là chỗ giữ chỗ; nay preflight CHẶN |
| Model nhỏ cục bộ cho đọc/tóm tắt để giảm chi phí | **Chưa** — `get_local_reader_llm()` tồn tại nhưng không bước nào gọi |

## 4. Ngoài phạm vi — có giữ đúng không

Đề cương loại trừ: đa phương thức, học tăng cường trực tuyến, đa tác tử, bảng
thuật ngữ động. Repo không có bất kỳ thứ nào. Bảng thuật ngữ trong repo là
**tĩnh** (nạp từ `data/glossary/vi_en_academic_terms.json`), thuộc phần "sử
dụng thuật ngữ nhất quán" của mục tiêu 5, không phải bảng động bị loại trừ.

## 5. Phần vượt ngoài đề cương

Đầu nối OpenAlex + bóc tách toàn văn PDF không được nêu tên trong đề cương.
Nó nằm đúng trục "đầu nối cho nguồn đặc thù" của Bảng 1 và phục vụ trực tiếp
động cơ ở mục 2 (tài liệu khoa học mới phần lớn bằng tiếng Anh), nên là *diễn
giải* của trục chứ không phải mở rộng phạm vi — nhưng **phải viết vào Chương 3
dưới dạng lựa chọn trên trục đó**, nếu không người đọc sẽ thấy nó như phần
phình ra ngoài kế hoạch.

## 6. Đối chiếu với Huang và cộng sự (2025)

Khảo sát này phân loại tác tử theo truy hồi, dùng công cụ, kiến trúc/luồng
công việc và tối ưu hoá; mục 5 xét chuẩn đánh giá QA và thực thi tác vụ, và
kết luận rằng còn thiếu chuẩn chuyên biệt cho quy trình nghiên cứu sâu.

Đếm trên toàn văn 31 trang: `cross-lingual` 0 lần, `multilingual` 0 lần,
`non-English` 0 lần, `duplicate` 0 lần, `citation accuracy` 0 lần;
`independen*` 3 lần và `redundan*` 3 lần, không lần nào ở nghĩa độc lập giữa
các nguồn. Đây là căn cứ định lượng cho khoảng trống nêu ở mục 4.4 — nên trích
trực tiếp vào Chương 2 thay vì chỉ nói "chưa có nghiên cứu nào".

## 7. Tiến độ so với kế hoạch 13 tuần (mục 8.2), chốt ngày 20/09/2026

Mốc quy chiếu: **dự án bắt đầu 01/09/2026** (không phải lúc nộp đề cương
15/08). Hôm nay là ngày thứ 20, tức **đang trong tuần 3**; tuần 13 kết thúc
**30/11/2026**.

| # | Hạng mục | Kế hoạch | Lịch dương | Thực tế 20/09 |
|---|---|---|---|---|
| 1 | Khảo sát, chốt yêu cầu, thiết kế dữ liệu bằng chứng | T1 | 01–07/09 | Xong |
| 2 | Nguyên mẫu + pipeline tìm kiếm, đọc nguồn | T2–4 | 08–28/09 | Xong (sớm ~1 tuần) |
| 3 | Gộp bằng chứng + phát hiện phụ thuộc | T5–6 | 29/09–12/10 | Mã xong (kèm vòng nghiên cứu 21/09); **hiệu chỉnh ngưỡng chưa xong** |
| 4 | EEC, IR + kiểm thử trùng lặp | T7–8 | 13–26/10 | Mã xong, 226 test |
| 5 | Đầu ra song ngữ + quản lý thuật ngữ | T9 | 27/10–02/11 | Xong |
| 6 | Bộ đánh giá + **chạy thực nghiệm** | T10–11 | 03–16/11 | Bộ đo xong; **chưa chạy lần nào** (`runs/` rỗng) |
| 7 | Tuần dự phòng | T12 | 17–23/11 | Còn nguyên |
| 8 | Phân tích, viết đề án | T13 | 24–30/11 | Chưa bắt đầu |

Đang ở tuần 3 nhưng đã có sản phẩm mã của tuần 9–10: **sớm khoảng sáu tuần
trên phần lập trình**. Đây là lợi thế thật, và nó đến từ chỗ phần lập trình là
phần nén được nhiều nhất.

Phần không nén được thì chưa động tới: chưa có số liệu thực nghiệm nào; bộ nhãn
`cap_trung_lap_tieng_viet.json` có 16 cụm/56 bản sao đã gán `relation_type`
nhưng hai trường đoạn dấu hiệu còn trống 56/56; tập âm `cap_doc_lap` chưa tồn
tại trong tệp; ngưỡng cùng ngôn ngữ 0,90 chưa kiểm chứng và ngưỡng xuyên ngữ
0,85 mới thử trên mẫu PhoMT n=40 (bỏ sót 23/40 cặp dương).

Hệ quả cho việc xếp lịch: hạng mục 3 theo lịch còn chưa tới hạn (29/09), nên
việc gán nhãn và hiệu chỉnh ngưỡng **đang đúng hạn chứ không trễ**. Nhưng nó là
đầu vào của EEC/IR và của mọi số liệu Chương 4, nên làm sớm trong khoảng trống
tuần 3–4 sẽ đổi sáu tuần lợi thế mã thành sáu tuần đệm cho phần rủi ro thật:
lần chạy thật đầu tiên hỏng giữa chừng, và thời gian viết.
