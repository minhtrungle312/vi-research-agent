# Nguồn gốc và giấy phép dữ liệu mẫu

Các file trong thư mục này là **mẫu nhỏ** (không phải toàn bộ) trích trực tiếp
từ các bộ dữ liệu công khai được nêu trong proposal (mục 4.3), qua HF Datasets
Server API (`datasets-server.huggingface.co`), không chỉnh sửa nội dung — chỉ
chọn lọc cột. Dùng cho phát triển/test cục bộ; khi chạy thực nghiệm chính thức
cho luận văn, hãy tải bộ đầy đủ theo hướng dẫn trong
[`../../src/vi_research_agent/evaluation/datasets.py`](../../src/vi_research_agent/evaluation/datasets.py).

## `vifactcheck_sample.json`

- Nguồn: <https://huggingface.co/datasets/tranthaihoa/vifactcheck> (split `dev`, 40/723 dòng)
- Giấy phép: **MIT**
- Trích dẫn gốc: Hoa, T. T., Duy, T. Q., Tran, K. Q., & Nguyen, K. V. (2025).
  *ViFactCheck: A New Benchmark Dataset and Methods for Multi-domain News
  Fact-Checking in Vietnamese.* AAAI, 39(1), 308-316.
- Ánh xạ `label`: 0 = Supported, 1 = Refuted, 2 = NEI (theo dataset card trên
  Hugging Face — nên đối chiếu lại với bài báo gốc trước khi dùng để chấm điểm
  chính thức).

## `phomt_sample.json`

- Nguồn: <https://huggingface.co/datasets/ura-hcmut/PhoMT> (split `test`, 40/19151 dòng)
- Giấy phép: **CC-BY-NC-ND-4.0** (phi thương mại, không tạo tác phẩm phái
  sinh) — mẫu ở đây là trích nguyên văn, không chỉnh sửa câu chữ, kèm ghi
  nguồn đầy đủ để tuân thủ điều khoản "No Derivatives". **Nếu định public
  repo này, cân nhắc lại việc tái phân phối file này** do điều khoản ND;
  giữ nó ở phạm vi nội bộ/nghiên cứu là an toàn nhất.
- Trích dẫn gốc: Doan, L., Nguyen, L. T., Tran, N. L., Hoang, T., & Nguyen,
  D. Q. (2021). *PhoMT: A High-Quality and Large-Scale Benchmark Dataset for
  Vietnamese-English Machine Translation.* EMNLP 2021, 4495-4503.

## MTet — cố tình KHÔNG kèm mẫu cục bộ

Đã kiểm tra 3 bản mirror có trên Hugging Face qua Datasets Server:
- `albertvillanova/mtet` — datasets-server từ chối phục vụ vì dataset có
  loading script chạy mã Python tuỳ ý (cần `trust_remote_code=True`).
- `phongmt184172/mtet` — dữ liệu tiếng Việt bị **lỗi encoding** (mojibake,
  vd "l�m" thay vì "làm") ở các dòng kiểm tra — không dùng được.
- `hungeni/mtet_dataset` — encoding đúng, nhưng dữ liệu được đóng gói lại
  dưới dạng chỉ thị hội thoại (`"Dịch câu sau sang tiếng Anh: ..."` /
  `response`) thay vì cặp câu vi/en thuần, cần bóc tách thêm mới dùng được.

Vì không có bản nào vừa sạch vừa đúng cấu trúc để trích mẫu tự động một cách
đáng tin cậy, tôi không tạo `mtet_sample.json` để tránh đưa dữ liệu sai vào
luận văn. Xem `evaluation/datasets.py::load_mtet()` để tải bộ gốc
(`albertvillanova/mtet`, giấy phép CC-BY-NC-SA-4.0) qua thư viện `datasets`
khi cần — có cảnh báo rõ về việc dataset này yêu cầu `trust_remote_code=True`.
