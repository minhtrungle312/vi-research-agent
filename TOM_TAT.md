# Bản đồ dự án (chốt 21/09/2026)

Tệp này là **bản đồ**, không phải tài liệu chi tiết: đọc để biết cái gì nằm ở
đâu và đang ở trạng thái nào, rồi nhảy sang tài liệu chuyên đề.

| Cần gì | Đọc tệp nào |
|---|---|
| Việc còn lại, xếp theo thứ tự chặn | `VIEC_CAN_LAM.md` |
| Đề cương cam kết gì, mã đã đạt tới đâu | `DOI_CHIEU_DE_CUONG.md` |
| Thiết kế CSDL, 31 bảng, cách chạy | `docs/LUU_TRU_DB.md` |
| Kế hoạch gốc, lý lẽ phương pháp | `PLAN.md` |
| Kết quả chạy thử prompt | `BAO_CAO_CHAY_THU_PROMPT.md` |

---

## 1. Sản phẩm là gì

Tác tử nghiên cứu sâu tiếng Việt: nhận một câu hỏi, tự tìm nguồn, đọc, gộp
bằng chứng, **chấm mức độ độc lập của bằng chứng**, rồi viết báo cáo song ngữ
VI/EN có trích dẫn.

Đóng góp phương pháp nằm ở chữ in đậm: EEC (Effective Evidence Count) và IR
(Independence Ratio). Bốn bài chép lại của nhau chỉ đáng giá gần một bằng
chứng, không phải bốn — EEC/IR định lượng điều đó qua đồ thị phụ thuộc giữa
các nguồn.

Sáu bước (`pipeline/orchestrator.py`), trong đó **bước 2–3 nằm trong một vòng
nghiên cứu**:

1. lập kế hoạch → 2. tìm kiếm + tải nguồn → 3. bóc tách bằng chứng →
4. gộp bằng chứng → 5. chấm EEC/IR → 6. viết báo cáo song ngữ + kiểm cơ học.

Vòng lặp (`pipeline/vong_nghien_cuu.py`, sửa 26/09/2026 theo đề cương §5.6):
sau bước 3, chạy tạm bước 4–5 để có **EEC từng nhận định**; nhánh nào có nhận
định trọng yếu với EEC < k (= 3) thì model viết lại truy vấn nhắm **nguồn độc
lập** (né các miền đã có; ưu tiên nguồn sơ cấp, toà soạn khác, tiếng Anh) và
quay lại bước 2 với `known_urls`. Tiêu chí cũ (đếm nguồn) giữ làm chế độ đối
chứng `tieu_chi_dung: so_nguon` — nó bị lừa bởi bài đăng lại. *Quyết định* có tìm
tiếp là số đo xác định; chỉ *nội dung* truy vấn mới phụ thuộc model. Bốn điều
kiện dừng: mọi nhánh đủ nguồn, hết trần vòng, hết ngân sách bước, vòng vừa rồi
không thu được nguồn mới. `max_search_rounds: 1` = luồng tĩnh, dùng chạy đối
chứng.

## 2. Bản đồ mã nguồn

`src/vi_research_agent/` — 67 tệp Python:

| Thư mục | Vai trò |
|---|---|
| `pipeline/` | Sáu bước + điều phối, trần bước, ghi log lần chạy |
| `evidence/` | **Lõi luận văn**: đồ thị phụ thuộc, 6 tín hiệu, EEC/IR, độ tin nguồn, bất đồng |
| `search/` | Tavily, OpenAlex, trình duyệt trực tiếp |
| `preprocessing/` | Tách từ tiếng Việt, chuẩn hoá dấu, nhúng BGE-M3, đọc PDF |
| `llm/` | Ba provider (Anthropic/OpenAI/local), thử lại, **nhật ký gọi mô hình** |
| `report/` + `export/` | Dựng báo cáo theo mục, kiểm cơ học, xuất Markdown |
| `evaluation/` | Bộ đo 4 chiều, thí nghiệm cắt bỏ, hiệu chỉnh ngưỡng, đo tín hiệu |
| `db/` | Lược đồ 32 bảng + bộ nạp (mới, ngoài đề cương) |
| `api/` + `ui/` | FastAPI + SSE, giao diện React |

`scripts/` — 11 script: `preflight.py` (chạy trước mọi lần chạy thật),
`init_db.py`, `import_run.py`, `kiem_tra_db.py`, và nhóm script thực nghiệm
(`chay_ablation.py`, `do_tin_hieu.py`, `tao_mau_tap_am.py`,
`verify_calibration.py`, `tai_toan_van.py`, `kiem_tra_link.py`,
`do_recall_common_source.py`).

**342 test xanh** (36 tệp trong `tests/`).

## 3. Dữ liệu được lưu ở đâu — ba tầng

1. **Trong bộ nhớ**: `PipelineState` sống theo một lần chạy, mất khi tiến
   trình tắt.
2. **Trên đĩa** (`runs/`): `<run_id>.json` ghi một lần lúc kết thúc (state +
   phiên bản model + snapshot config), `<run_id>.llm.jsonl` ghi từng dòng
   trong lúc chạy (prompt và phản hồi thô của mỗi lượt gọi mô hình).
   Đây là **bản gốc** để tái lập thực nghiệm.
3. **MySQL** (32 bảng): lớp **truy vấn**, nạp từ tầng 2 bằng
   `scripts/import_run.py`. Xoá DB không mất dữ liệu — nạp lại từ `runs/`.

Lần chạy vỡ giữa chừng không ghi `runs/<run_id>.json` (thư mục đó là dữ liệu
tái lập, không phải nhật ký lỗi) nhưng vẫn để lại `.llm.jsonl` để soi.

## 4. Chạy thế nào

```
python scripts/preflight.py            # kiểm khoá API, gói, cache BGE-M3, quyền ghi
python -m vi_research_agent.cli "<câu hỏi>"
python scripts/import_run.py           # nạp runs/*.json vào DB
```

Lần đầu dựng DB: `python scripts/init_db.py` rồi `python scripts/kiem_tra_db.py`.

## 5. Trạng thái: phần mã đi trước, phần người chưa bắt đầu

Đang ở **tuần 3/13** (dự án bắt đầu 01/09, kết thúc 30/11) nhưng mã đã ở mức
tuần 9–10 — sớm khoảng sáu tuần. Lợi thế thật, và nó đến từ chỗ lập trình là
phần nén được nhiều nhất.

Phần **không** nén được thì chưa động tới, và đó là rủi ro thật của dự án:

* `runs/` **rỗng** — chưa có lần chạy pipeline thật nào. Mọi nhận định về
  chất lượng prompt bước 1/3/6 hiện là suy đoán.
* Ngưỡng cùng ngôn ngữ **0,90 chưa hiệu chỉnh**; ngưỡng xuyên ngữ mới thử
  trên mẫu PhoMT n=40. Đây là đầu vào trực tiếp của EEC/IR — để trượt tới lúc
  chạy thực nghiệm chính thức thì mọi số Chương 4 phải chạy lại.
* Bộ nhãn trùng lặp chỉ có **tập dương** (16 cụm, 52 URL); chưa có cặp độc
  lập thật nên chưa kết luận được precision của bất kỳ tín hiệu nào.
* Hai trường đoạn dấu hiệu trống 56/56 cặp.

Ba gạch đầu dòng cuối là **việc đọc và phán xử của người làm luận văn**, máy
không thay được. Chi tiết và thứ tự: `VIEC_CAN_LAM.md`.

## 6. Bốn quyết định dễ quên (và lý do)

* **JSON là bản gốc, DB là lớp truy vấn.** Ngược lại thì một lần `DROP` là
  mất dữ liệu thực nghiệm.
* **Khoá chính gộp `(run_id, id)`** cho các bảng thực thể theo lần chạy:
  pipeline sinh id cục bộ (`c1`, `e1`, `s1`), id một cột làm lần chạy thứ hai
  đâm vào lần thứ nhất.
* **EEC = Kish theo cụm sau ngưỡng θ, đơn vị đếm là NGUỒN** (26/09/2026) —
  không theo Kish toàn cục của đề cương; căn cứ ở `docs/DE_CUONG_5_5_2_SUA.md`.
* **Snapshot đóng băng** (`snapshot.che_do: ghi | phat_lai`) cho thực nghiệm;
  **robots.txt + giãn nhịp** cho trang agent tự tải.
* **Vòng nghiên cứu: quyết định bằng số đo, nội dung bằng model.** Để model
  tự quyết "đã đủ chưa" thì câu "vòng 2 chạy vì nhánh X chỉ có 1 nguồn" không
  kiểm chứng lại được từ dữ liệu lần chạy.
* **Model chấm điểm tách khỏi model viết báo cáo**, và mọi số đo sinh từ mô
  hình nền tảng chỉ dùng để gỡ lỗi prompt — không thay số liệu Chương 4.
* **Thiếu điều kiện thì trả "chưa đo được"/`None`**, không trả 0. Một số đo
  bằng 0 và một số đo không tồn tại là hai chuyện khác nhau.

Cố ý **không** làm (§6 đề cương): đa tác tử, học tăng cường trực tuyến, đa
phương thức, tinh chỉnh mô hình dịch, xuất PDF/HTML, hội thoại nhiều lượt.
