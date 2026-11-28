# Việc cần làm còn lại

Tổng hợp 16/09/2026, cập nhật 21/09/2026 từ `PLAN.md` §6/§8.2/§8.3/§10/§11, `data/eval/calibration_results.md`,
và trạng thái mã nguồn thật (**299 test xanh**). Xếp theo **thứ tự chặn**: mỗi nhóm dưới là điều
kiện để làm được nhóm sau, không phải theo mức độ khó. Bản đồ toàn dự án: `TOM_TAT.md`.

Trạng thái kiểm chứng được ngay: thư mục `runs/` **tồn tại nhưng rỗng** → chưa có lần chạy pipeline
thật nào. Mọi nhận định về chất lượng prompt bước 1/3/6 hiện là suy đoán.

Đã xong sau ngày 19/09, ngoài danh sách dưới (ngoài đề cương, không chặn Chương 4): lớp CSDL
`src/vi_research_agent/db/` + 31 bảng + `scripts/init_db.py`, `import_run.py`, `kiem_tra_db.py`;
nhật ký gọi mô hình `runs/<run_id>.llm.jsonl`.

---

## P0 — Chặn toàn bộ số liệu Chương 4

**1. Chạy pipeline thật đầu-cuối lần đầu.**
Cần `TAVILY_API_KEY` + một trong `ANTHROPIC_API_KEY`/`OPENAI_API_KEY`, và `OPENALEX_API_KEY`
cho nhánh học thuật. Chạy 3 câu hỏi của ba lĩnh vực trong `data/eval/bo_cau_hoi_3_linh_vuc.json`.
*Vì sao trước tiên*: prompt bước 1 (lập kế hoạch), bước 3 (bóc tách + grounding) và bước 6
(viết báo cáo song ngữ) chưa bao giờ thấy output LLM thật. Chỉnh prompt sau khi có số liệu sẽ
làm mọi số đo trước đó phải chạy lại — nên phải là việc đầu tiên, không phải việc cuối.
*Sản phẩm*: `runs/<run_id>.json` đầu tiên + danh sách lỗi prompt quan sát được.

**2. Tập âm cho precision của tín hiệu phụ thuộc.** *(công cụ đã xong — còn phần gán nhãn)*
Khung đã sinh được: `python scripts/tao_mau_tap_am.py --ghi` tạo ô trống `cap_doc_lap` theo từng
lĩnh vực; `scripts/do_tin_hieu.py` tự đọc tập âm khi có. Máy không quyết được hai bài có độc lập
hay không nên **phần gán nhãn vẫn là việc của bạn**.
Hiện `cap_trung_lap_tieng_viet.json` chỉ có **tập dương** (16 cụm, 52 URL, 4 cặp tự khai báo).
Không có cặp **độc lập thật** (hai phóng viên, hai nguồn gốc khác nhau, cùng chủ đề) thì không
kết luận được precision của bất kỳ tín hiệu nào.
*Chặn*: §8.3 mục 5 (hạ riêng trọng số `common_source` nếu precision thấp) và thí nghiệm cắt bỏ §5.4.
*Gợi ý quy mô*: ~20–30 cặp âm, chọn từ cùng ba lĩnh vực để không lệch miền.

---

## P1 — Chất lượng đầu vào của EEC/IR

**3. Xác minh nhãn bộ trùng lặp bằng toàn văn.**
`meta.canh_bao_quan_trong` tự ghi: ước lượng **70–75% nhãn đúng**, sai số tập trung ở ranh giới
`verbatim`/`paraphrase`. Script `scripts/tai_toan_van.py` và `scripts/kiem_tra_link.py` đã có;
bộ nhãn thu 12/09 nên link rot là rủi ro thật.
*Chặn*: mọi số precision/recall tính trên bộ này.

**4. Hiệu chỉnh `same_language_similarity_threshold`.**
Đang để **0.90 chưa qua kiểm chứng** (`calibration_results.md` tự ghi). Ngưỡng xuyên ngữ 0.70 đã
hiệu chỉnh nhưng chỉ trên n=40 PhoMT — cần chạy lại trên toàn split test (19.151 cặp) và MTet.

**5. Bổ sung trường `doan_dau_hieu` cho bộ nhãn.** *(lược đồ + đường đo đã xong — còn phần điền)*
Hai trường `doan_dau_hieu` (phía bản sao) và `doan_dau_hieu_goc` (phía bài gốc) đã được khai trong
`meta.chu_giai_truong_moi` và `evaluation/do_tin_hieu.py` đã đọc được chúng. Còn lại là điền nội dung
cho 56 cặp — việc đọc bài, không tự động được.
§8.2: muốn đo recall của `common_source` mà không phải tải lại toàn văn thì nhãn phải ghi đoạn
chứa dấu hiệu ở **cả hai phía**, không chỉ một câu mô tả quan hệ. Hiện 4/9 cạnh sinh được khoá,
và con số đó không được báo cáo như recall.

---

## P2 — Phần nguồn học thuật vừa thêm (§11)

**6. Bước 6 in tên tạp chí/DOI trong phần trích dẫn.** *(XONG 19/09)*
`Source.venue` và `Source.doi` đã có dữ liệu nhưng `export/markdown.py` chưa dùng → báo cáo dẫn
một paper như dẫn một trang web, tức nguồn học thuật *trông* yếu hơn thực tế ngay trong sản phẩm cuối.

**7. Đo tỷ lệ PDF không có lớp text.**
Chưa có OCR; PDF scan cho văn bản rỗng và nguồn đi tiếp như thiếu toàn văn (`so_nguon_thieu_toan_van`
đã đếm). Với tạp chí Việt số cũ tỷ lệ này có thể không nhỏ — **đo trước**, rồi mới quyết định có
cần OCR hay không.

**8. Chạy thật một lượt tải PDF đầu-cuối.**
Nhánh PDF hiện chỉ được pin bằng test (`tests/test_browser_provider.py`) vì allowlist mạng của
môi trường phát triển chặn domain nhà xuất bản (`ProxyError` trên `js.ktpt.edu.vn`, `osf.io`).
Trên máy bạn không bị chặn.

---

## P3 — Thực nghiệm Chương 4

**9. Thí nghiệm cắt bỏ 6 tín hiệu (§5.4).** *(công cụ đã xong — chờ `runs/`)*
`evaluation/ablation.py` + `scripts/chay_ablation.py` chạy đủ ba chế độ (đầy đủ / bỏ từng cái /
chỉ một cái) và xuất CSV; xem PLAN §12.1 để biết cách đọc. Chỉ còn thiếu đầu vào: cần ít nhất một
lần chạy thật trong `runs/`. `citation_metadata` là tín hiệu duy nhất có ground truth nên
dùng làm mốc đọc precision của năm tín hiệu heuristic còn lại.
*Phụ thuộc*: việc 2 (tập âm).

**10. Mở rộng mẫu đánh giá.**
ViFactCheck đang dùng 40/723 dòng dev; PhoMT 40/19.151 dòng test. Cỡ mẫu hiện tại đủ để gỡ lỗi
pipeline, không đủ để báo cáo.

---

**11. Preflight trước lần chạy thật.** *(XONG 19/09)*
`python scripts/preflight.py` — báo một lượt mọi vấn đề (khoá API, gói thiếu, cache BGE-M3, quyền
ghi `runs/`), phân hai mức CHẶN/CẢNH BÁO. Chạy nó trước việc 1.

---

## P4 — Lớp web (§10), làm sau khi Chương 4 xong

- **Huỷ lần chạy đang chạy** — đóng tab chỉ ngắt SSE, pipeline vẫn chạy hết và vẫn tiêu token.
- **Xác thực + giới hạn tốc độ** — hiện ai gọi được `POST /api/runs` là tiêu token của bạn;
  chỉ bind `127.0.0.1` cho tới khi có hai thứ này.
- **Ngưỡng cảnh báo EEC < 2 lặp ở hai chỗ** (`export/markdown.py`, `DetailPanel.tsx`).
- **`ui/src/types.ts` sửa tay** khi `models/schemas.py` đổi — cân nhắc sinh từ OpenAPI schema.
- **Frontend chưa build/test lần nào** (máy phát triển không có Node); lỗi biên dịch TS và lỗi
  runtime React chưa loại trừ được.
- **Hội thoại nhiều lượt** — cố ý để ngoài phạm vi: đó là thay đổi phương pháp ở bước 1 (viết
  lại truy vấn theo ngữ cảnh), và nó làm số liệu Chương 4 khó so sánh.

---

## Cố ý KHÔNG làm (§6 — ghi lại để khỏi bị hỏi lại)

Đa tác tử, học tăng cường trực tuyến, đa phương thức, tinh chỉnh mô hình dịch riêng, xuất PDF/HTML.
Thuộc "hướng phát triển sau đề án" hoặc là việc trình bày, không phải câu hỏi nghiên cứu.
