# Kế hoạch xây dựng tác tử nghiên cứu sâu tiếng Việt

Tài liệu này cụ thể hoá **Research Proposal** (`research_proposal_LeMinhTrung.pdf`) thành
kế hoạch kỹ thuật và cấu trúc mã nguồn trong thư mục `agent/`.

## 1. Mục tiêu của scaffold này

Không xây một demo đơn giản, mà dựng **khung kiến trúc đúng theo 6 bước pipeline** và
đúng theo **các trục thiết kế đã chọn cho tiếng Việt** (Bảng 1, mục 5.2 của proposal), để
từ đó lấp dần logic thật trong 13 tuần thực hiện. Các phần thuần thuật toán (đồ thị phụ
thuộc, EEC, IR) được cài đặt và có unit test chạy được ngay; các phần cần gọi dịch vụ
ngoài (LLM, search API, embedding model) được cài đặt qua interface trừu tượng để cắm
provider thật vào sau mà không sửa lại phần lõi.

## 2. Ánh xạ Bảng 1 (trục thiết kế) → cấu trúc mã nguồn

| Trục thiết kế (proposal) | Lựa chọn | Nơi cài đặt |
|---|---|---|
| Động cơ tìm kiếm | Kết hợp API tìm kiếm + trình duyệt + đầu nối nguồn đặc thù | `search/base.py` (interface `SearchProvider`), `search/tavily_provider.py`, `search/browser_provider.py` |
| Tiền xử lý | Bắt buộc tách từ + chuẩn hoá dấu trước khi index/embedding | `preprocessing/vietnamese_text.py` |
| Luồng công việc | Động nhưng có kiểm soát: trần số bước, sàn số truy vấn | `pipeline/orchestrator.py` (`WorkflowLimits`) |
| Gộp bằng chứng | Hai ngưỡng: cùng ngôn ngữ / xuyên ngôn ngữ | `evidence/similarity.py`, `pipeline/step4_evidence_merging.py` |
| Cấu trúc tác tử | Tác tử đơn, module hoá | Toàn bộ package `vi_research_agent`, đa tác tử để ở mục "hướng mở rộng", không cài trong scaffold này |

## 3. Pipeline 6 bước (mục 5.2–5.3 proposal) → module

1. **Lập kế hoạch** — `pipeline/step1_planning.py`: phân rã câu hỏi nghiên cứu tiếng Việt
   thành các truy vấn con, xác định loại thông tin cần tìm.
2. **Tìm kiếm và truy hồi** — `pipeline/step2_search_retrieval.py`: gọi `SearchProvider`
   nhiều vòng, tôn trọng `WorkflowLimits` (trần bước / sàn truy vấn).
3. **Bóc tách thông tin** — `pipeline/step3_extraction.py`: trích nội dung liên quan,
   bằng chứng, thông tin dẫn nguồn từ mỗi `Source`.
4. **Gộp bằng chứng** — `pipeline/step4_evidence_merging.py`: dùng
   `evidence/similarity.py` (2 ngưỡng cùng/khác ngôn ngữ, embedding BGE-M3) để phát hiện
   ứng viên trùng lặp/đăng lại/dịch lại.
5. **Đánh giá bằng chứng** — `pipeline/step5_evidence_evaluation.py` +
   `evidence/dependency_graph.py` + `evidence/metrics.py`: dựng đồ thị phụ thuộc, tính
   **EEC** và **IR** (công thức ở mục 4 bên dưới).
6. **Tổng hợp và viết báo cáo** — `pipeline/step6_report_synthesis.py` +
   `terminology/glossary.py`: sinh báo cáo song ngữ Việt–Anh, trích dẫn kèm link, thuật
   ngữ nhất quán.

`pipeline/orchestrator.py` nối 6 bước thành một `run()` end-to-end, nhận truy vấn tiếng
Việt và trả về `BilingualReport`.

## 4. Thiết kế công thức EEC / IR (mục 5.4 proposal)

Proposal mô tả EEC/IR ở mức khái niệm và trích các nền tảng lý thuyết liên quan
(Kish 1965 — *design effect* cho mẫu tương quan; Fitelson 2001 và Bovens & Hartmann 2003
— bằng chứng độc lập trong suy luận Bayes). Scaffold này hiện thực hoá bằng công thức
**design-effect** sau, dùng làm giả thuyết ban đầu để thực nghiệm cắt bỏ (mục 5.4/7):

Cho một nhận định có `n` nguồn hỗ trợ, với ma trận trọng số phụ thuộc từng cặp
`w_ij ∈ [0, 1]` (tổng hợp từ các tín hiệu: trùng nội dung trong cùng ngôn ngữ, quan hệ
đăng lại/dẫn nguồn, và tương đương xuyên ngôn ngữ qua embedding đa ngôn ngữ):

```
w̄ = trung bình w_ij trên mọi cặp i < j          (0 nếu n < 2)
EEC(n, w̄) = n / (1 + (n - 1) · w̄)
IR = EEC / n                                     (∈ (0, 1], = 1 khi mọi nguồn độc lập)
```

Đây là dạng suy rộng của *design effect* trong lấy mẫu khảo sát (Kish, 1965), áp dụng cho
"cỡ mẫu bằng chứng": khi `w̄ = 0` (mọi nguồn độc lập) thì `EEC = n`; khi `w̄ = 1` (mọi
nguồn hoàn toàn phụ thuộc) thì `EEC = 1`.

**Phạm vi lấy trung bình `w̄` (đã sửa 2026-09-12).** Bản đầu tính `w̄` trên **toàn bộ** ma
trận cặp (n×n) với lập luận rằng như vậy "pha loãng" ảnh hưởng của các cặp không liên quan
mà không cần bước gộp cụm. Lập luận đó **sai**, và các ví dụ số trong
`tests/test_evidence_metrics.py` không phát hiện ra vì chúng chỉ phủ trường hợp các cụm
CÓ CÙNG KÍCH THƯỚC — đúng trường hợp duy nhất mà hai cách tính trùng nhau. Design effect
của Kish được định nghĩa theo tương quan **nội cụm**; khi lấy trung bình trên toàn bộ ma
trận, các cặp độc lập giữa hai cụm bị trộn vào cùng một số với các cặp trùng lặp trong
cụm, và khi kích thước cụm lệch nhau EEC tụt xuống DƯỚI số cụm độc lập thực tế. Ví dụ:
một tin được 10 trang đăng lại cùng 3 nguồn độc lập (n=13, 4 cụm) cho EEC ≈ 1.64 — thấp
hơn cả 2, dù có 4 bằng chứng độc lập. Đây chính là kịch bản trung tâm của đề án (tin tức
tiếng Việt bị đăng lại hàng loạt), nên dạng đó không dùng được làm chỉ số chính.

Công thức chính hiện nay áp design effect **riêng cho từng thành phần liên thông** rồi
cộng lại:

```
EEC = Σ_c  n_c / (1 + (n_c - 1) · w̄_c)
```

với `w̄_c` là trung bình trọng số trên mọi cặp bên trong cụm `c`. Cách này KHÔNG gây "đếm
hai lần": mỗi cặp `(i, j)` chỉ thuộc đúng một cụm, nên phân hoạch theo cụm dùng mỗi trọng
số đúng một lần. Với trọng số nhị phân, EEC bằng đúng số cụm độc lập.

Dạng cũ được giữ lại dưới tên `global_design_effect` và chọn được qua
`config.evidence_metrics.formula` (mặc định `cluster_design_effect`), để đưa vào thí
nghiệm cắt bỏ ở mục 5.4 như một biến thể để đối chiếu — không phải làm chỉ số chính.

Ngoài việc chọn nguồn đại diện khi trích dẫn (`EvidenceCluster.representative_evidence_id`),
**thành phần liên thông** (`evidence/dependency_graph.py`) nay cũng là đơn vị phân hoạch
cặp để tính EEC.

**Lưu ý khi báo cáo IR.** `IR = EEC / n` có sàn `1/n`, nên không so sánh trực tiếp IR giữa
các Claim có `n` khác nhau; tổng hợp trên nhiều Claim dùng
`evaluation/metrics.py::mean_independence_ratio` (có trọng số theo `n`, tương đương
`ΣEEC / Σn`).

Việc thí nghiệm cắt bỏ (mục 5.4) — bật/tắt từng tín hiệu phụ thuộc (trùng lặp cùng ngôn
ngữ, quan hệ dẫn nguồn, trùng lặp xuyên ngôn ngữ) — được hỗ trợ sẵn vì mỗi tín hiệu là
một hàm sinh cạnh độc lập trong `dependency_graph.py`, có thể bật/tắt qua config.

## 5. Đa nhà cung cấp (theo lựa chọn của bạn)

- **LLM**: `llm/base.py` định nghĩa `LLMClient` (phương thức `complete`, `complete_json`).
  `llm/anthropic_client.py` và `llm/openai_client.py` cài đặt cụ thể;
  `llm/local_client.py` là chỗ cắm mô hình nhỏ chạy cục bộ (theo mục 5.5: "tác vụ đơn
  giản như đọc/tóm tắt dùng mô hình nhỏ chạy cục bộ"). `llm/factory.py` chọn provider
  theo `config/default.yaml` + biến môi trường, tách riêng model dùng để **sinh báo cáo**
  và model dùng để **chấm điểm** (mục 5.5: "Mô hình chấm điểm được tách khỏi mô hình tạo
  báo cáo nhằm hạn chế thiên vị").
- **Search**: `search/base.py` định nghĩa `SearchProvider`. `search/tavily_provider.py`
  là cài đặt mặc định (theo lựa chọn của bạn). `search/browser_provider.py` là điểm mở
  rộng cho "đầu nối nguồn đặc thù" (báo điện tử/cổng thông tin trong nước) theo Bảng 1.

## 6. Việc CHƯA làm trong scaffold (đúng phạm vi proposal, mục 6/8.3)

- Không xây kiến trúc đa tác tử, học tăng cường trực tuyến, đa phương thức — để ở mục
  "hướng phát triển sau đề án".
- Không huấn luyện/tinh chỉnh mô hình dịch riêng — thuật ngữ được quản lý qua
  `terminology/glossary.py` (bộ nhớ thuật ngữ + prompt), không phải bài toán nghiên cứu.
- `search/browser_provider.py`, `llm/*_client.py`, `preprocessing/embeddings.py` gọi
  API/model thật nên cần API key hoặc tải model — được cài như lớp mỏng có thể chạy được
  khi có key, kèm chú thích rõ chỗ cần điền.

## 7. Việc tiếp theo, bám theo lịch 13 tuần (mục 8.2)

| Tuần | Việc | Đã có trong scaffold? |
|---|---|---|
| 1 | Khảo sát tài liệu, chốt yêu cầu, thiết kế dữ liệu bằng chứng | ✅ `models/schemas.py` |
| 2–4 | Nguyên mẫu tác tử + pipeline tìm kiếm/đọc nguồn | ✅ khung bước 1–3, cần nối provider thật |
| 5–6 | Gộp bằng chứng, phát hiện phụ thuộc | ✅ khung `similarity.py`/`dependency_graph.py`, cần tinh chỉnh ngưỡng bằng dữ liệu thật |
| 7–8 | EEC/IR, kiểm thử trường hợp trùng lặp | ✅ công thức + test; cần bộ dữ liệu trùng lặp thật để hiệu chỉnh |
| 9 | Đầu ra song ngữ + quản lý thuật ngữ | ✅ khung `glossary.py`/`step6`, cần prompt + đánh giá chất lượng dịch |
| 10–11 | Bộ đánh giá + chạy thực nghiệm | ✅ khung `evaluation/harness.py`, cần bộ dữ liệu (ViFactCheck, PhoMT/MTet mẫu) |
| 12 | Dự phòng | — |
| 13 | Phân tích, viết đề án | — |

## 8. Nhật ký sửa lỗi và bổ sung (đợt 1 — sau khi scaffold ban đầu được tạo)

Sau khi dựng khung lần đầu, đã rà lại và sửa các lỗ hổng thật (không phải
"để dành làm sau"), cộng thêm hạ tầng hỗ trợ thực nghiệm:

- **`browser_fallback` từng là no-op** (`step2_search_retrieval.py` chỉ có
  `pass`) — đã nối thật: tìm kiếm giới hạn domain qua `search.direct_access_domains`
  (Tavily `include_domains`) và fetch trực tiếp `search.known_direct_urls` qua
  `BrowserFallbackSearchProvider`, đều có unit test.
- **`Source.domain` chưa từng được set** khi tạo từ Tavily/browser — khiến
  `detect_republish_or_syndication` không bao giờ loại được cặp "cùng
  domain" như thiết kế. Sửa tận gốc: `Source` tự suy `domain` từ `url` qua
  `model_validator` (`models/schemas.py`).
- **`workflow_limits.max_steps` chưa từng được kiểm tra** — thêm
  `pipeline/step_budget.py` (`StepBudget`), dùng chung giữa bước 2 và 3
  (đếm mỗi truy vấn tìm kiếm + mỗi tài liệu đưa qua LLM); hết ngân sách thì
  dừng thu thập thêm và đi tiếp đến bước 4-6 với dữ liệu đã có, KHÔNG crash.
- **Dedup Claim trước đây so chuỗi y hệt** (`_normalize_claim_key`) — hai
  nguồn diễn đạt cùng một nhận định khác câu chữ sẽ bị tách nhầm thành 2
  Claim, làm sai EEC/IR. Đã đổi sang gộp bằng embedding
  (`claim_deduplication.similarity_threshold` trong config), có test xác
  nhận cả trường hợp gộp đúng và không gộp nhầm.
- **Thêm retry/backoff** (`llm/retry.py::with_retry`) cho mọi lệnh gọi
  Anthropic/OpenAI/local LLM và Tavily/browser fallback — lỗi mạng/rate-limit
  tạm thời không còn làm cả pipeline crash ngay lần đầu.
- **Thêm log tái lập kết quả** (`pipeline/run_logger.py`): mỗi lần chạy CLI
  lưu `runs/<run_id>.json` gồm `PipelineState` đầy đủ + phiên bản model đã
  dùng + snapshot config (mục 5.5: "bảo đảm khả năng so sánh và tái lập kết
  quả").
- **Sửa lỗi UTF-8 trên Windows**: `cli.py` in tiếng Việt ra console mặc định
  (cp1252) từng crash với `UnicodeEncodeError` ngay ở dòng `--help` đầu
  tiên — đã ép `stdout`/`stderr` sang UTF-8 khi khởi động.
- **Tải và tích hợp dữ liệu thật** (mục 4.3 proposal): `data/eval/vifactcheck_sample.json`
  (40 dòng, MIT) và `data/eval/phomt_sample.json` (40 dòng, CC-BY-NC-ND-4.0)
  — tải trực tiếp từ Hugging Face Datasets Server, xem `data/eval/NOTICE.md`
  cho nguồn gốc/giấy phép. `evaluation/datasets.py` cung cấp loader cho mẫu
  (offline) và bản đầy đủ (`load_*_full`, cần `pip install datasets`).
  MTet cố tình KHÔNG có mẫu cục bộ — 2 mirror kiểm tra được đều có vấn đề
  (lỗi encoding hoặc đóng gói lại dạng chỉ thị hội thoại), xem lý do chi
  tiết trong `data/eval/NOTICE.md`.
- **Thêm `evaluation/calibration.py`**: hiệu chỉnh ngưỡng tương đồng xuyên
  ngôn ngữ bằng chính dữ liệu PhoMT/MTet (ví dụ dương = cặp câu thật, ví dụ
  âm = ghép lệch chỉ số), chọn ngưỡng theo Youden's J — hiện thực hoá đúng
  vai trò "cơ sở kiểm chứng" của 2 bộ ngữ liệu này theo mục 4.3 proposal.
- **17 file test mới** (72 test tổng cộng, toàn bộ chạy được không cần API
  key/internet) — bao gồm test tích hợp `test_orchestrator_integration.py`
  chạy `DeepResearchAgent.run()` end-to-end với LLM/Search/Embedding giả
  lập, xác nhận ID sinh ra ở một bước được bước sau tham chiếu đúng.

**Vẫn còn hạn chế sau đợt này** (xem thêm mục 6):
- Chưa từng chạy pipeline với API key thật — prompt ở bước 1/3/6 là bản
  phác thảo đầu, gần như chắc chắn cần chỉnh sau khi thấy output thật.
- `same_language_similarity_threshold` (0.90) và `claim_deduplication.similarity_threshold`
  (0.85) vẫn là số mặc định hợp lý, CHƯA hiệu chỉnh bằng dữ liệu thật (thiếu
  bộ dữ liệu trùng lặp cùng ngôn ngữ có nhãn).
- VnCoreNLP vẫn chưa cài đặt (raise `NotImplementedError`).
- `search.direct_access_domains`/`known_direct_urls` vẫn rỗng — cần điền
  theo lĩnh vực thực nghiệm thật.

## 8.1. Hiệu chỉnh bằng dữ liệu thật (đợt 2 — cài lib + chạy BGE-M3 thật)

Đã cài đủ mọi thư viện trong `requirements.txt` (kể cả `sentence-transformers`
+ `torch`, ~250MB) và chạy thử thật, không chỉ dừng ở mã nguồn:

- `underthesea` tách từ đúng trên câu tiếng Việt thật (kiểm tra thủ công).
- Tải BGE-M3 thật (~2.2GB, cache tại `~/.cache/huggingface`) và chạy
  `evaluation/calibration.py` trên `data/eval/phomt_sample.json` (40 cặp câu
  thật) qua `scripts/verify_calibration.py`. Kết quả chi tiết ở
  `data/eval/calibration_results.md`; tóm tắt: ngưỡng mặc định ban đầu
  (0.85, chọn theo trực giác) làm bỏ sót 57.5% cặp dịch thật — đã cập nhật
  `cross_lingual_similarity_threshold` trong `config/default.yaml` thành
  **0.70** dựa trên khoảng tách biệt thực đo được giữa cặp dương/âm.
- Đây là bằng chứng cụ thể cho việc "cần hiệu chỉnh ngưỡng bằng dữ liệu
  thật" nêu ở mục 5.4 proposal — không chỉ là khuyến nghị lý thuyết.

## 8.2. Tín hiệu phụ thuộc thứ năm: `common_source` (đợt 3)

**Vấn đề.** Bốn tín hiệu ban đầu đều đo mức GIỐNG NHAU về văn bản giữa hai
bằng chứng (cosine embedding, trùng câu, quote chứa quote). Vì vậy cả bốn
đều trượt — *về mặt nguyên lý, không phải do cài đặt tối giản* — dạng phụ
thuộc sau: hai bài viết độc lập, câu chữ khác hẳn nhau, nhưng cùng dẫn lại
**một tài liệu gốc thứ ba không nằm trong tập bằng chứng** (một công bố của
Cục Thống kê, một công văn, một bản tin dự báo). Tài liệu gốc thường không
được retrieve về nên không có đỉnh nào trong đồ thị để nối cạnh tới: phụ
thuộc tồn tại qua một đỉnh vô hình.

Đây cũng là loại phụ thuộc duy nhất trong 5 nhãn `relation_type` của
`data/eval/cap_trung_lap_tieng_viet.json` mà không detector nào bắt được.

**Cách giải quyết.** `evidence/origin_cues.py` rút *khoá nguồn gốc* từ văn
bản quanh quote, ba loại theo độ đặc trưng giảm dần: `vb:` số hiệu văn bản
pháp luật, `so:` trị số đặc thù, `cq:` cơ quan phát ngôn **kèm** mốc thời
gian. Hai bằng chứng giao khoá khác rỗng thì coi như cùng nguồn gốc.

Hai điểm thiết kế cần biện luận trong luận văn:

1. Đây là **quan hệ lớp tương đương**, không phải quan hệ từng cặp: mọi bài
   cùng khoá tạo một clique, nên N bài cùng nguồn gốc thành đúng một thành
   phần liên thông — khớp với cách `cluster_design_effect` áp design effect
   theo từng cụm (mục 4).
2. Trọng số mặc định **0.90, không phải 1.0** (`common_source_weight`): hai
   phóng viên đọc cùng một báo cáo vẫn ghi lại độc lập nên còn một phần nhỏ
   giá trị xác nhận (sai sót sao chép của bên này không kéo theo bên kia),
   nhưng phần lớn giá trị bằng chứng biến mất vì tính đúng đắn của nhận định
   phụ thuộc hoàn toàn vào tài liệu gốc duy nhất.

Đổi độ nhạy lấy độ chính xác, có ý thức: khoá `cq:` bắt buộc có đồng thời
cơ quan **và** ngày, vì riêng tên cơ quan quá phổ biến trong tin tức Việt
Nam. Hệ quả là ca "cùng cơ quan nhưng khác mốc thời gian" (ví dụ C15) không
sinh khoá. Trị số tròn (`50%`, `100%`) bị loại vì hai bài độc lập cũng dễ
trùng.

**Lượng hoá mức độ quan trọng** (dùng nhãn trong `cap_trung_lap_tieng_viet.json`
làm oracle, trọng số 1.0 cho 4 nhãn trùng lặp và 0.90 cho `common_source`):

- 7/16 cụm bị ảnh hưởng; tổng EEC bị **thổi lên 23.5%** khi thiếu tín hiệu
  (35.53 so với 28.77).
- Nghiêm trọng hơn con số trung bình: **3 cụm (C10, C11, C15) bị báo là
  IR = 1.000 — "độc lập hoàn toàn"** khi chỉ dùng 4 tín hiệu, trong khi
  thực tế mọi nguồn trong cụm đều truy về một tài liệu gốc. Đây là sai
  *định tính*, không phải sai lệch nhỏ: đúng loại kết luận mà EEC/IR được
  đặt ra để ngăn.

Lưu ý về hướng sai số, cần nêu khi biện luận: sai số này **ngược dấu** với
sai số của công thức EEC cũ (mục 4 — dạng `global_design_effect` làm EEC bị
*hạ* xuống). Hai sai số từng bù nhau một phần, nên sau khi sửa công thức
thì việc bổ sung tín hiệu này càng cấp, không phải càng bớt cấp.

**Đo recall: harness đã xong, con số còn chờ toàn văn.**

`evaluation/recall_common_source.py` + `scripts/do_recall_common_source.py`
dựng lại đúng đường chạy của pipeline (`Source.raw_text` ← toàn văn →
`detect_common_source`) rồi đối chiếu với 9 cạnh có nhãn. Harness có test
riêng (`tests/test_recall_common_source.py`) pin hai chỗ dễ làm con số đẹp
lên giả tạo: URL thiếu toàn văn bị loại khỏi **mẫu số** (không tính là trượt,
cũng không tính là bắt được), và chỉ cạnh nối tới bài **gốc** mới đối chiếu
nhãn — vì bộ nhãn mô tả quan hệ "URL này với bài gốc".

Cần toàn văn 35 URL trên 28 domain. Môi trường agent chặn toàn bộ domain báo
Việt Nam theo allowlist, nên phải chạy trên máy người dùng:

```
python scripts/tai_toan_van.py            # 35 URL của 7 cụm có nhãn
python scripts/do_recall_common_source.py # -> data/eval/recall_common_source.md
```

**Phát hiện về bộ nhãn (cần sửa schema, mục 6).** Ý định ban đầu là đo cận
trên của recall mà không cần mạng, bằng cách lấy ghi chú người gán nhãn làm
ngữ cảnh cho cả hai phía rồi giao khoá như detector thật. Phép đo đó cho
**0/9** và con số đó **vô nghĩa**: ghi chú bất đối xứng. Ghi chú của bản sao
mô tả dấu hiệu ("cùng Công văn 412/TTg-TCCV", "409 người, 85.000 tỷ"), còn
`original_note` của bài gốc là văn xuôi bình luận về bộ dữ liệu ("đây là cụm
lớn nhất trong bộ dữ liệu") — hầu như không bao giờ nhắc lại dấu hiệu. Giao
hai phía thì luôn rỗng, bất kể detector tốt hay tồi.

Hệ quả cho việc thu thập dữ liệu: muốn đo được recall mà không cần tải lại
toàn văn, bộ nhãn phải ghi **đoạn văn bản chứa dấu hiệu ở CẢ HAI phía** (ví
dụ thêm trường `doan_dau_hieu` cho cả bài gốc và bản sao), không chỉ một câu
mô tả quan hệ.

**Số đo được ngay (không phải recall).** `--phu-dau-hieu` rút khoá một phía
từ ghi chú: **4/9** cạnh sinh được khoá (vb 1, so 1, cq 2) — tức lược đồ khoá
phủ được cả ba loại dấu hiệu mà người gán nhãn thực sự gặp. Con số này bị
nhiễu bởi văn phong ghi chú (5 ghi chú còn lại không viết ra giá trị dấu
hiệu, ví dụ C03 chỉ ghi "cùng hội nghị giao ban 14/7") nên **không được báo
cáo như recall của hệ thống**; nó chỉ nói lược đồ khoá không lệch loại.

**Về precision.** Bộ nhãn là tập dương, chưa có tập âm sạch. Cặp mang nhãn
khác (`verbatim`, `translation`...) vẫn là cặp phụ thuộc — hai bài đăng lại
đương nhiên cùng nguồn gốc — nên cạnh `common_source` nối chúng không phải
dương tính giả; harness đếm riêng thành `cap_nghi_ngo` để phán xử tay. Muốn
kết luận về precision thì cần tập âm riêng: các cặp **độc lập thật** cùng chủ
đề (hai phóng viên, hai nguồn gốc khác nhau). Đây là việc thu thập dữ liệu
còn thiếu, nên ghi vào mục 6 chứ không im lặng bỏ qua.

## 8.3. Kết xuất báo cáo có trích dẫn và chỉ số (đợt 4)

Trước đợt này `BilingualReport` chỉ tồn tại dưới dạng JSON dump ra stdout:
`ReportConfig.languages / include_citations / include_source_links` là khoá
chết, không đường code nào đọc; chỉ số EEC/IR in ra màn hình rời khỏi văn bản
báo cáo. Đợt này thêm `export/markdown.py` (`to_markdown`, `to_metrics_csv`)
và nối vào CLI qua `--xuat` / `-o` (`--xuat-json` ghi JSON ra tệp).

**Quyết định thiết kế 1 — chỉ số đứng cạnh chính câu nó nói về.** `CitedStatement`
được thêm trường `claim_id` (trước đó chỉ có `evidence_ids` + `source_urls`,
không có đường nối ngược về `EvidenceMetrics`). Đây là chỗ dễ sai nhất và im
lặng nhất của cả module: in lệch cặp thì báo cáo vẫn trông hợp lệ nhưng nói
sai về độ tin cậy của từng nhận định, và không ai phát hiện khi đọc. Test
`test_chi_so_dung_canh_dung_nhan_dinh` khoá riêng hành vi này.

**Quyết định thiết kế 2 — nhóm trích dẫn theo cụm phụ thuộc (`≡`).** Chạy
end-to-end lộ ra một vấn đề mà bản thân đầu ra làm rõ: một câu dựa trên 4
nguồn, trong đó 3 nguồn đăng lại cùng một bài, in ra `[1][2][3][4]` — trông
như bốn xác nhận độc lập, trong khi dòng ngay dưới nó nói `EEC=2.00`. Phần
trích dẫn tự phản bác chính chỉ số. Nay in `[1≡2≡4][3]` kèm một dòng chú giải:
các nguồn cùng cụm tính là MỘT bằng chứng hữu hiệu. Đây chính là đóng góp của
luận văn hiện ra ngay trong thân báo cáo, không chỉ trong một con số mà người
đọc phải tự đối chiếu. Cần bảng tra `evidence_id → url` nên `to_markdown` nhận
thêm tham số `evidence`; thiếu nó thì lùi về dạng phẳng — mất phần nhóm, không
mất trích dẫn.

**Một nguồn sự thật cho chỉ số.** CLI trước đó in chỉ số từ `state.metrics`
còn phần export đọc `report.evidence_metrics` — hai nguồn cho cùng một dữ
liệu, phân kỳ thì màn hình và tệp nói khác nhau mà không ai thấy. Nay cả hai
đọc từ `report.evidence_metrics`; `state.metrics` giữ lại cho log tái lập.
Lỗi này do test CLI bắt được, không phải do đọc mã.

**Phụ lục kiểm tay.** Báo cáo in phân rã cụm (số bằng chứng, `w̄`, đại diện)
để kiểm lại EEC bằng tay theo công thức §4 — cần cho phần đánh giá của luận
văn, vì một con số EEC không tự chứng minh được nó đúng.

**Quyết định thiết kế 3 — dòng tổng kết mức báo cáo.** Cảnh báo ⚠ theo từng
nhận định chỉ thấy được khi đọc hết báo cáo. Mục "Độ tin cậy tổng thể" đứng
ngay sau tóm tắt, nói thẳng `k/n` nhận định có `EEC` dưới ngưỡng — đó là thông
tin về độ tin cậy của CẢ báo cáo, không phải của một câu.

**Quyết định thiết kế 4 — phụ lục nói vì sao các bằng chứng cùng cụm.** Mỗi
cụm giờ in kèm loại tín hiệu đã nối nó và số cạnh mỗi loại, ví dụ *"nối bởi
`near_duplicate_same_language`×3, `common_source`×3"*. Cần cho phân tích lỗi ở
Chương 4: cụm do `common_source` nối là **suy luận** (hai bài cùng dẫn một văn
bản gốc), yếu hơn cụm do `verbatim` nối (trùng câu chữ) — trộn hai loại vào
cùng một con số EEC thì không phán xử được tín hiệu nào sai. `to_markdown` vì
vậy nhận thêm `edges`; thiếu nó thì phụ lục vẫn in, chỉ bỏ phần tín hiệu.

**Lỗi sập pipeline do dấu phẩy động (bắt được khi chạy end-to-end).**
`cosine_similarity` trả `float(np.dot(a, b))`, với hai bài đăng lại y nguyên
thì dot product của hai vector trùng nhau ra `1.0000000000000002`. Giá trị này
đi thẳng vào `DependencyEdge.weight` (ràng buộc pydantic `le=1.0`) nên vượt
ngưỡng một phần tỉ tỉ cũng làm **sập cả bước 4**, và đây là ca thường gặp nhất
của đồ thị phụ thuộc chứ không phải ca biên. Đã kẹp về `[-1, 1]` ngay trong
`cosine_similarity` để mọi chỗ gọi đều an toàn. Test hồi quy
`test_bang_chung_trung_khop_y_nguyen_khong_lam_vo_rang_buoc_weight` dùng vector
thật sự tràn (`[0.6, 0.8000000000000002]`) — đã xác nhận nó đỏ khi bỏ clamp,
vì một test dùng vector không tràn sẽ xanh cả khi lỗi còn nguyên.

**Việc CHƯA làm, cần ghi rõ:**

1. **Số trích dẫn đánh theo thứ tự URL đã sắp, không theo cụm.** Vì
   `source_urls` được `sorted()` ở bước 6, cụm hiện ra không liền số
   (`[1≡2≡4][3]`). Đúng nhưng khó đọc; muốn liền số thì phải đánh số nguồn
   theo thứ tự cụm, tức đổi cách sinh `source_urls`.
2. **Chưa có `to_html` / PDF.** Proposal nói báo cáo song ngữ có trích dẫn,
   không nói định dạng. Markdown + CSV đủ cho phần đánh giá; xuất PDF (pandoc)
   là việc trình bày, để sau.
3. **Không có trích dẫn trong phần tóm tắt.** Tóm tắt do LLM viết tự do,
   chưa ràng buộc về `claim_id` nên không thể gắn số trích dẫn mà không đoán.
4. **Phụ lục nói loại tín hiệu nhưng chưa nói `detail`.** Cạnh mang sẵn
   `detail` (`cosine=0.973`, khoá `vb:` đã khớp...) — muốn truy vết vì sao một
   CẶP cụ thể bị coi là phụ thuộc thì vẫn phải đọc log JSON.
5. **EEC trộn mọi loại cạnh vào một trọng số.** Phụ lục in loại tín hiệu để
   người đọc tự phán xử, nhưng nếu Chương 4 kết luận `common_source` có
   precision thấp hơn các tín hiệu khác thì phải hạ riêng trọng số của nó —
   chưa làm, và cần số precision thật (mục 8.2) trước khi làm.

## 9. Cách chạy

Xem `README.md` để cài đặt phụ thuộc và chạy thử `python -m vi_research_agent.cli`.
Unit test không cần API key: `pytest tests/`.

## 10. Lớp web (chat + lịch sử + panel bằng chứng)

**Quyết định nền: API là lớp ĐỌC trên `runs/`.** Không có cơ sở dữ liệu thứ hai.
Mỗi lần chạy — dù bắt đầu từ CLI hay từ UI — ghi đúng một file
`runs/<run_id>.json` qua `pipeline/run_logger.py`, và tab lịch sử / khung chat /
panel chi tiết chỉ là ba cách trình bày file đó. Lý do: khi phần in ra màn hình
của CLI đọc `state.metrics` còn phần export đọc `report.evidence_metrics`, hai
nguồn đã phân kỳ một lần và phải gộp lại (mục 8); thêm một DB vào giữa là mở lại
đúng chỗ đó ở quy mô lớn hơn. Hệ quả có lợi cho luận văn: số liệu Chương 4 không
phụ thuộc vào việc chạy bằng đường nào.

**Kênh tiến độ (`pipeline/progress.py`).** Orchestrator phát `started` **và**
`done` cho từng bước trong 6 bước, kèm số đo của chính bước đó. Phát cả
`started` là có chủ đích: biết "bước 2 đã bắt đầu, chưa xong" chính là thông tin
cho biết nó đang treo ở đâu — với API thật, bước 2–3 chiếm gần hết thời gian.
Callback tự nổ không được làm vỡ lần chạy (một lần chạy thật tốn token và vài
phút; client ngắt kết nối không được phép làm mất kết quả) — có test pin.

Số đo của bước 2 gồm `so_nguon_thieu_toan_van`. Đây là nguyên nhân số một khiến
báo cáo ra rỗng một cách "hợp lệ": nguồn không lấy được toàn văn thì bộ lọc
grounding ở bước 3 loại sạch bằng chứng, và nếu không đếm ngay tại bước 2 thì
giao diện chỉ hiện được một báo cáo trống không giải thích được.

**Job chạy trên thread, không dùng broker.** Pipeline bị chặn bởi API bên ngoài
chứ không bởi CPU, nên Celery/Redis chỉ đổi lấy khả năng chạy nhiều tiến trình
với giá là thêm một service phải dựng lúc bảo vệ. Đánh đổi thật: restart tiến
trình là mất job đang chạy — chấp nhận được vì kết quả đã xong nằm trên đĩa.

**SSE phát lại sự kiện đã có.** Mỗi job giữ danh sách sự kiện; client mới kết nối
nhận cả phần đã phát rồi mới stream tiếp. Không có phần này thì mở tab muộn hoặc
F5 giữa đường là mất trắng các bước đã xong. Lỗi này ẩn với API thật (pipeline
chậm hơn người bấm) nhưng lộ ngay với dữ liệu giả lập — nên nó có test riêng
(`test_sse_phat_lai_su_kien_cho_client_ket_noi_muon`).

**Lần chạy vỡ KHÔNG ghi vào `runs/`** (thư mục đó là dữ liệu tái lập thực
nghiệm; state dở dang lẫn vào sẽ làm nhiễu phần đánh giá) nhưng vẫn phải hiện
trong tab lịch sử kèm lỗi, nếu không thì một lần chạy tốn token mà vỡ sẽ biến
mất không dấu vết.

**Việc CHƯA làm ở lớp này:**

1. **Frontend `ui/` chưa từng được build hay chạy.** Máy dựng nó không có Node,
   nên lỗi biên dịch TypeScript và lỗi runtime React chưa loại trừ được. Phần
   API Python có test (`tests/test_api.py`), phần React thì không.
2. **Không có xác thực, không giới hạn tốc độ.** Bất cứ ai gọi được
   `POST /api/runs` là tiêu token API key của bạn. Chỉ bind `127.0.0.1`; đừng
   mở ra mạng ngoài mà chưa thêm hai thứ này.
3. **`ui/src/types.ts` phải sửa tay khi `models/schemas.py` đổi** — không có
   bước sinh mã. Cân nhắc xuất OpenAPI schema của FastAPI thành kiểu TS nếu
   lược đồ còn đổi nhiều.
4. **Ngưỡng cảnh báo EEC < 2 bị lặp ở hai chỗ** (`export/markdown.py` và
   `DetailPanel.tsx`); đổi ngưỡng phải đổi cả hai.
5. **Chưa có huỷ lần chạy đang chạy.** Đóng tab chỉ ngắt SSE, pipeline vẫn chạy
   tới hết và vẫn tiêu token — cần cờ huỷ kiểm tra giữa các bước mới dừng được.
6. **Chưa dùng hội thoại làm ngữ cảnh.** Khung chat hiện là một câu hỏi = một
   lần chạy độc lập; câu hỏi tiếp theo không thấy lần trước. Làm hội thoại nhiều
   lượt là thay đổi về phương pháp ở bước 1 (viết lại truy vấn theo ngữ cảnh),
   không phải việc của UI, nên để ngoài phạm vi cho tới khi Chương 4 xong.

## 11. Nguồn học thuật (OpenAlex + PDF) và tín hiệu trích dẫn

**Vì sao thêm.** Trước bước này mọi nguồn đều là báo/trang web, nên một yêu cầu kiểu
"tổng quan nghiên cứu về X" chỉ có thể được trả lời bằng báo đưa tin *về* nghiên cứu —
tức là bằng chứng phái sinh, đúng loại phụ thuộc mà EEC/IR được thiết kế để phát hiện.
Tự tạo ra tình trạng đó ở tầng thu thập rồi đo nó ở tầng đánh giá là mâu thuẫn.

**Quyết định 1 — phát cả hai dạng truy vấn.** Đo trên OpenAlex 16/09/2026, chủ đề CBAM–thép:
truy vấn tiếng Anh 1.330 kết quả, tiếng Việt 29; nhưng 29 kết quả tiếng Việt là paper tiếng
Việt đúng chủ đề, không nằm trong tập tiếng Anh (kho có 81.515 bài `language=vi`). Kết luận:
hai tập bổ sung nhau. Không đổi lược đồ kế hoạch — prompt bước 1 đã yêu cầu ít nhất một truy
vấn tiếng Anh — chỉ gửi nguyên tập truy vấn đã có sang đầu nối học thuật.

**Quyết định 2 — nâng toàn văn sửa nguồn tại chỗ.** Tải PDF thành công thì thay `raw_text`
của chính nguồn đó. Nếu thêm nguồn mới, một công bố thành hai nguồn và EEC đếm thành hai
quan sát độc lập về cùng nội dung — sai ở đúng đại lượng trung tâm của luận văn. Dựa vào
tín hiệu trùng lặp để gộp lại hai nguồn do mình tự tách ra là lấy heuristic che lỗi thiết kế.
Không ghi đè khi PDF cho văn bản rỗng/ngắn hơn tóm tắt (PDF scan, trang chặn bot, trang bìa).

**Quyết định 3 — `citation_metadata` là tín hiệu thứ sáu, không gộp vào `citation_or_quote`.**
Nó đọc `referenced_works` do nhà xuất bản khai báo, nên là tín hiệu duy nhất trong đồ thị
**có ground truth** — không có dương tính giả, do đó không có tham số ngưỡng và dùng
weight 1.0. Gộp vào tín hiệu suy-từ-câu-chữ thì thí nghiệm cắt bỏ (§5.4) không đo riêng được
precision của từng cái, mà đó chính là số liệu mục việc-chưa-làm đang thiếu. Hai ràng buộc
ngữ nghĩa: cạnh vô hướng (ai dẫn ai không quan trọng khi đếm bằng chứng độc lập), và đồng
trích dẫn **không** sinh cạnh (cùng dẫn một công trình nền là chuyện thường trong văn liệu
khoa học, không kéo theo mất tính độc lập).

**Hai lỗi thật phát hiện khi test.**
- pdfium đánh dấu chỗ gạch nối bị bỏ ở cuối dòng bằng `U+FFFE` (ngắt dòng thường thì trả
  `\r\n`). Lọt ký tự này thì nó nằm giữa một từ: bộ lọc grounding vẫn báo khớp (so với cùng
  `raw_text`), nhưng quote vào báo cáo là chuỗi người đọc **không tìm lại được** trong bản gốc.
  Đã chuẩn hoá thành nối liền, có test đối chứng cho ngắt dòng thường.
- OpenAlex để `language: null` cho 1/3 paper tiếng Việt trả về trong lần đo thật. Để nguyên
  `OTHER` thì cả tín hiệu cùng ngôn ngữ và xuyên ngữ đều phân loại sai cặp chứa nguồn đó —
  sai ở đầu vào của EEC/IR. Đã suy ngôn ngữ từ ký tự có dấu, và **chỉ** suy ra tiếng Việt
  (vắng ký tự Việt không có nghĩa là tiếng Anh; đoán thành EN sẽ tạo cặp xuyên ngữ giả).

**Chưa làm.** (a) Chưa có OCR nên PDF scan ảnh cho văn bản rỗng — nguồn đi tiếp như nguồn
thiếu toàn văn, đã có `so_nguon_thieu_toan_van` đếm. (b) Bước 6 chưa in tên tạp chí/DOI trong
phần trích dẫn, nên báo cáo hiện dẫn paper như dẫn một trang web. (c) Nhánh PDF chỉ kiểm được
bằng test (allowlist mạng của môi trường phát triển chặn domain nhà xuất bản), chưa có lần
chạy thật tải PDF đầu-cuối.

## 12. Hạ tầng thực nghiệm (ablation, đo tín hiệu, preflight)

Ba module thêm sau khi nhánh nguồn học thuật xong, mục đích là để khi có lần
chạy thật đầu tiên thì không phải dừng lại viết công cụ đo.

### 12.1 `evaluation/ablation.py` — cắt bỏ tín hiệu (proposal mục 5.4)

Chạy **ba** chế độ chứ không chỉ leave-one-out, vì mỗi chế độ trả lời một câu
khác nhau:

| chế độ | trả lời |
|---|---|
| `day_du` | mốc so sánh |
| `bo:<tín hiệu>` | đóng góp **biên** — mất gì khi bỏ nó |
| `chi:<tín hiệu>` | sức mạnh **đứng riêng**, tách khỏi che phủ lẫn nhau |
| `khong_tin_hieu` | mốc EEC = n, IR = 1 — toàn hệ tín hiệu kéo EEC xuống bao nhiêu |

Hai chỗ dễ đọc sai, đã pin bằng test:

1. `delta_eec ≈ 0` ở leave-one-out **không** kết luận được tín hiệu vô dụng.
   Cột `so_cap_doc_quyen` (số cặp chỉ riêng nó bắt được) mới phân biệt "tín
   hiệu yếu" với "tín hiệu bị trùm lên".
2. Ngay cả tín hiệu bị trùm hoàn toàn vẫn làm `delta_eec` khác 0 một chút:
   đồ thị lấy **max** trọng số, nên bỏ tín hiệu trọng số cao để lại trọng số
   thấp hơn. Đó là chênh lệch về MỨC phụ thuộc, không phải CẤU TRÚC — phân
   biệt bằng `so_cum`.

IR tổng hợp luôn là `ΣEEC / Σn`, không phải trung bình cộng IR từng Claim (IR
có sàn `1/n` nên trung bình cộng thiên vị Claim ít nguồn).

### 12.2 `evaluation/do_tin_hieu.py` — precision/recall từng tín hiệu

Ba nguyên tắc, mỗi cái sinh ra từ một cách hỏng đã gặp:

- Thiếu mô hình nhúng → `do_duoc=False` ("chưa đo được"), **không** trả 0.
- Thiếu tập âm → `precision = None`, **không** trả 1.0. Không có cặp độc lập
  thật thì mọi cạnh detector sinh ra đều rơi vào tập dương nên precision luôn
  bằng 1 bất kể detector tồi đến đâu.
- Cặp thiếu văn bản bị loại khỏi **mẫu số** và được đếm riêng
  (`bo_qua_thieu_van_ban`), không tính là bỏ sót.

Lược đồ nhãn mở rộng hai trường, giải quyết đúng vấn đề bất đối xứng đã ghi ở
`recall_common_source.py`: `doan_dau_hieu` (phía bản sao) và `doan_dau_hieu_goc`
(phía bài gốc). Có cả hai thì đo được recall mà không cần tải toàn văn.

Tập âm `cap_doc_lap` vẫn **chưa có nhãn** — khung sinh bằng
`scripts/tao_mau_tap_am.py`, việc gán nhãn là phán xử của con người. Cặp âm đạt
yêu cầu là cặp **khó**: cùng chủ đề, cùng thời điểm, hai toà soạn tự thu thập.
Hai bài khác chủ đề hẳn là cặp âm vô dụng vì mọi detector đều đúng trên chúng.

### 12.3 `scripts/preflight.py`

Một lần chạy thật tốn tiền API và vài chục phút; hỏng ở bước 6 vì thiếu một
khoá là mất cả lượt. Script báo **toàn bộ** vấn đề một lượt, phân hai mức:
`CHẶN` (pipeline sẽ hỏng, mã thoát 1) và `CẢNH BÁO` (chạy được, chỉ chậm hoặc
thiếu). Thiếu khoá API là CHẶN; thiếu cache BGE-M3 (~2.2 GB) chỉ là CẢNH BÁO.

## 13. Chạy thử prompt trước lượt chạy thật (19/09/2026)

Chạy bước 1/3/6 bằng LLM ngoài cấu hình repo trên dữ liệu thật có sẵn (15 câu
hỏi ba lĩnh vực; 10 đoạn tin ViFactCheck). Không sinh số EEC/IR, không ghi
`runs/` — xem `BAO_CAO_CHAY_THU_PROMPT.md`.

Hai thay đổi mã rút ra từ đó:

1. **Bước 3 nhận câu hỏi gốc.** Truy vấn con là chuỗi từ khoá cho công cụ tìm
   kiếm; dùng chúng làm tiêu chí đọc hiểu khiến model bỏ tài liệu đúng nội dung
   nhưng lệch từ khoá (2,3 so với 9,3 nhận định giữ lại, 3 lần chạy mỗi phương
   án, tài liệu lạc đề vẫn trả rỗng ở cả hai). Cho phép `sub_query_id=null`.
2. **Mất mát phải đếm được.** Ba nhánh "bỏ qua rồi đi tiếp" ở bước 1/3/6 nay
   ghi cảnh báo kèm số lượng; bước 1 dừng sớm nếu kế hoạch rỗng. Không đếm thì
   ở Chương 4 chúng hiện ra thành con số thấp không phân biệt được với "nguồn
   không liên quan". Pin bằng `tests/test_mat_mat_am_tham.py`.
