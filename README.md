# Tác tử nghiên cứu sâu tiếng Việt và số bằng chứng hiệu dụng (EEC)

Mã nguồn và dữ liệu kèm luận văn thạc sĩ *"Xây dựng tác tử nghiên cứu sâu cho nghiên cứu
tiếng Việt dựa trên mô hình ngôn ngữ lớn"* (Lê Minh Trung, Trường Đại học FPT, 2026).

Trong tin tức tiếng Việt, nhiều nguồn dẫn lại cùng một gốc, nên đếm số nguồn tạo ra độ tin
cậy giả. Kho này chứa một tác tử nghiên cứu sâu sáu bước cho tiếng Việt, cách đo **số bằng
chứng hiệu dụng (EEC)** theo hiệu ứng thiết kế Kish trên cụm nguồn gốc, và toàn bộ thực
nghiệm đánh giá chính cách đo đó.

## Cấu trúc

| Thư mục | Nội dung |
|---|---|
| `src/vi_research_agent/` | Tác tử: sáu bước pipeline, tín hiệu phụ thuộc, chỉ số EEC và EIR, lớp mô hình, xuất báo cáo, lược đồ cơ sở dữ liệu |
| `scripts/` | Script chạy thực nghiệm và sinh bảng, hình của luận văn |
| `tests/` | 701 test đơn vị và test tích hợp |
| `data/eval/` | Bộ 75 câu hỏi nghiên cứu, chia tập dev, test và giữ riêng |
| `data/nhan/` | Hai bộ dữ liệu có nhãn người: 400 cặp nguồn (D0–D4) và 139 cặp bất đồng |
| `ket_qua/` | Kết quả các đợt chạy và các tệp số liệu dùng trong luận văn |
| `docs/` | Luận văn, nhật ký sự cố, bản đồ tái lập, hướng dẫn gán nhãn |
| `ui/` | Giao diện xem lại các lần chạy |

## Cài đặt

```bash
python -m venv .venv
.venv\Scripts\activate        # Windows; Linux/macOS: source .venv/bin/activate
pip install -e .
copy .env.example .env         # rồi điền khoá API của bạn
```

Cần khoá của dịch vụ tìm kiếm (Tavily) và của mô hình ngôn ngữ. Xem `.env.example`.

## Chạy

```bash
python -m vi_research_agent "câu hỏi nghiên cứu của bạn"
python scripts/chay_hang_loat.py --ten dot_moi --bo data/eval/bo_cau_hoi_50.json
```

## Tái lập các con số trong luận văn

`docs/TAI_LAP.md` ánh xạ từng bảng và từng hình của luận văn sang tệp dữ liệu và lệnh chạy
lại. Ví dụ:

```bash
python scripts/tn2_danh_gia.py --chi-test      # Bảng 6.4
python scripts/tn2_do_phu.py                   # Bảng 6.5 và 6.6
python scripts/mo_phong_eec.py                 # Bảng 4.3 và Hình 4.2
python -m pytest tests/ -q                     # toàn bộ test
```

## Dữ liệu: cái gì có và cái gì không

**Có trong kho**: mã nguồn, script, bộ 75 câu hỏi, hai bộ dữ liệu có nhãn người, các tệp
kết quả đã tổng hợp, và với mỗi nguồn được dùng làm bằng chứng thì có địa chỉ, tiêu đề,
ngày truy cập và đoạn trích đã dùng.

**Không có trong kho**, và lý do:

* **Khoá API** (`.env`): thông tin xác thực cá nhân.
* **Toàn văn các trang web đã tải** (`data/snapshots/`, `data/toan_van/`, `runs/`): bản
  quyền thuộc về các toà soạn. Phần này khoảng 3 GB. Nhờ vậy kho không phát hành lại nội
  dung báo chí, nhưng vẫn đủ dữ liệu để kiểm chứng từng nhận định qua địa chỉ nguồn và
  đoạn trích.
* **Nhật ký gọi mô hình** (`*.llm.jsonl`): chứa nguyên văn prompt kèm văn bản nguồn.

Vì snapshot không nằm trong kho, lệnh phát lại (`--phat-lai`) chỉ chạy được trên máy có
sẵn thư mục `data/snapshots/`. Các script đánh giá trong `docs/TAI_LAP.md` chạy trên các
tệp kết quả đã có nên không cần snapshot.

## Giấy phép

Mã nguồn theo giấy phép MIT. Dữ liệu có nhãn trong `data/nhan/` và `data/eval/` theo giấy
phép CC BY 4.0. Xem `LICENSE`.

## Trích dẫn

```
Lê Minh Trung (2026). Xây dựng tác tử nghiên cứu sâu cho nghiên cứu tiếng Việt dựa trên
mô hình ngôn ngữ lớn. Luận văn thạc sĩ, Trường Đại học FPT.
```
