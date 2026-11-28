# Đối chiếu đề cương bản chỉnh sửa (17/08/2026) ↔ mã nguồn (26/09/2026)

Nguồn: `Proposal_LeMinhTrung_ban_chinh_sua.docx` (đọc toàn văn, 520 đoạn) và
repo `D:\master\Theise\agent` (314 test xanh). Mỗi dòng dưới đây được kiểm
bằng cách đọc mã hoặc chạy thử, không suy từ tài liệu cũ.

Bản chỉnh sửa khác bản gốc ở những chỗ **đổi cam kết**, không chỉ viết thêm:
IR → EIR, công thức hình thức cho EEC, bốn tín hiệu kết hợp noisy-OR, thang
D0–D4, EEC làm điều kiện dừng (RQ4, Đóng góp 2), năm baseline, bộ chỉ số năm
tầng, snapshot đóng băng, 800 cặp nhãn. `DOI_CHIEU_DE_CUONG.md` đối chiếu với
bản gốc nên **đã lỗi thời** ở hầu hết các mục này.

---

## A. Lỗi trong mã, độc lập với đề cương — **ĐÃ SỬA 26/09/2026**

**A1. Cùng một nguồn bị đếm thành nhiều bằng chứng độc lập.**
Đỉnh của đồ thị là *bằng chứng* (`ExtractedEvidence`), không phải *nguồn*.
Không tín hiệu nào nối hai bằng chứng cùng `source_id`. Chạy thử: một bài,
hai câu trích khác nhau cho cùng một nhận định → 0 cạnh, N = 2, **EEC = 2,0,
IR = 1,0** ("độc lập hoàn toàn"). Bước 3 cho phép nhiều mục trên một nguồn nên
trường hợp này sẽ xảy ra thường xuyên với mô hình thật. Đề cương định nghĩa
S(c) là tập **nguồn** nên không mắc lỗi này. Cách sửa tối thiểu: gộp bằng
chứng theo `source_id` trước khi tính (hoặc thêm cạnh trọng số 1,0).

**Đã sửa:** `build_dependency_graph` gắn `source_id` lên đỉnh; `compute_evidence_metrics` gộp bằng chứng về cấp nguồn (trọng số giữa hai nguồn = max giữa các cặp trích dẫn) trước khi tính; `raw_source_count` nay là số nguồn phân biệt. Test: `test_hai_trich_dan_cung_mot_bai_la_mot_nhan_chung`.

---

## B. Mâu thuẫn trực tiếp — cần bạn quyết định, không tự sửa được

**B1. Công thức EEC chính (§5.5.2).** — **ĐÃ QUYẾT 26/09: hướng (a)**, Kish theo cụm sau ngưỡng θ; đã thử bằng mô phỏng (`scripts/thu_nghiem_cong_thuc_eec.py`), đoạn thay thế cho đề cương ở `docs/DE_CUONG_5_5_2_SUA.md`; `evidence_metrics.edge_threshold: 0.5` đã thêm, chưa hiệu chuẩn.


Đề cương: `EEC = N / (1 + (N−1)·ρ̄)` với ρ̄ lấy trên **mọi cặp** — Kish toàn cục.
Mã: mặc định `cluster_design_effect` (Kish **theo từng cụm** rồi cộng); dạng
toàn cục chỉ giữ để làm thí nghiệm cắt bỏ, kèm phản ví dụ đã có test: một tin
bị 10 trang đăng lại + 3 nguồn độc lập (N = 13, 4 cụm) cho EEC toàn cục ≈ 1,64
— **thấp hơn 2** dù có 4 bằng chứng độc lập. Đó đúng là kịch bản trung tâm của
luận văn, và nó mâu thuẫn với chính cách đề cương diễn giải EEC ("số nhân
chứng độc lập", §4.3).

Điểm tương tác cần biết: nếu áp noisy-OR với σ̃_sem mềm (B2), gần như mọi
cặp cùng chủ đề có w > 0, đồ thị thành **một** thành phần liên thông, và dạng
theo cụm **suy biến thành dạng toàn cục**. Tức là giữ dạng theo cụm thì phải
ngưỡng hoá cạnh trước khi tách cụm — một tham số nữa phải hiệu chuẩn.

Hai hướng: (a) sửa đề cương, đưa dạng theo cụm lên làm định nghĩa chính và
giải thích bằng phản ví dụ; (b) giữ đề cương, đổi mặc định trong mã, và báo
cáo phản ví dụ như một giới hạn. Hướng (a) mạnh hơn khi bảo vệ.

**B2. Cách kết hợp tín hiệu (§5.5.1).**
Đề cương: 4 tín hiệu σ_dup, σ_sem, σ_cite, σ_prov, kết hợp **noisy-OR**
`w = 1 − ∏(1 − α_k·σ_k)` với α_k hiệu chuẩn trên dev.
Mã: 6 tín hiệu, kết hợp bằng **max** (`dependency_graph.py:337`), trọng số
gán cứng (0,95; 1,0; hoặc cosine thô), không có α_k. Ánh xạ đề xuất 6 → 4:

| Đề cương | Tín hiệu trong mã | Ghi chú |
|---|---|---|
| σ_dup (MinHash/SimHash) | `republish_or_syndication` | mã dùng Jaccard trên tập câu, **không phải** MinHash/SimHash |
| σ_sem (BGE-M3, theo cặp ngôn ngữ) | `near_duplicate_same_language` + `cross_lingual_equivalence` | mã dùng ngưỡng cứng, đề cương dùng `clip((σ−τ)/(1−τ))` |
| σ_cite (dẫn nguồn tường minh) | `citation_metadata` + phần "trong tập" của `common_source` | |
| σ_prov (cùng nguồn sơ cấp) | `citation_or_quote` + phần "ngoài tập" của `common_source` | |

Sáu tín hiệu gộp về bốn nhóm là việc gọi tên lại, không mất gì; phần phải
viết mới là noisy-OR, α_k, σ̃_sem mềm, và thí nghiệm "noisy-OR vs max".

**B3. Điều kiện dừng của vòng nghiên cứu (§5.6, RQ4, Đóng góp 2).** — **ĐÃ SỬA 26/09**: mặc định `tieu_chi_dung: eec` — sau bước 3 mỗi vòng chạy tạm bước 4–5, nhánh thiếu khi có nhận định trọng yếu (3 nhận định nhiều nguồn nhất) với EEC < k = 3; prompt vòng sau đưa `mien_da_co` + nhận định yếu và ưu tiên nguồn sơ cấp → toà soạn khác → tiếng Anh. Tiêu chí đếm nguồn giữ làm `so_nguon` để đối chứng TN4 (có test cho thấy nó bị lừa bởi hai bản đăng lại). Chiến lược dừng theo độ liên quan vẫn chưa có.


Vòng lặp thêm ngày 21/09 dừng theo **số nguồn phân biệt ≥ 2 trên mỗi truy
vấn con**, đo **sau bước 3**. Đề cương: dừng khi **EEC ≥ k (k = 3) trên mỗi
nhận định trọng yếu**, phản hồi **từ bước 5 về bước 2**, và truy vấn vòng sau
phải **nhắm vào nguồn có khả năng độc lập** (khác toà soạn, khác ngôn ngữ,
nguồn sơ cấp). Đây là Đóng góp 2 — không thể để lệch.

Tin tốt: khung vòng lặp, bốn điều kiện dừng, nhật ký vòng và bảng
`research_round` dùng lại được nguyên. Việc phải đổi: đưa bước 4–5 vào trong
vòng (rẻ — hai bước này không gọi mô hình), đổi hàm đo khoảng trống từ đếm
nguồn sang EEC theo nhận định, đổi prompt viết lại truy vấn theo hướng "nguồn
độc lập". `eec_warning_threshold: 2.0` cũng phải thành k = 3 cho khớp.

TN4 còn cần **ba** chiến lược dừng trên cùng ngân sách: số vòng cố định (đã
có: `max_search_rounds`), ngưỡng độ liên quan (**chưa có**), EEC ≥ k.

**B4. Thang nhãn D0–D4 (§5.4, Bảng 2).**
Bộ nhãn hiện dùng `relation_type` (verbatim / paraphrase / partial_quote /
common_source / translation). Ánh xạ gần đúng: D4 ← verbatim, translation;
D3 ← partial_quote; D2 ← common_source; paraphrase nằm giữa D4 và D3 tuỳ có
ghi nguồn hay không — phải xem lại từng cặp. **Không có mẫu D1, không có D0**
(chưa có cặp âm nào).

---

## C. Đề cương cam kết, mã chưa có

| Cam kết | Mục | Trạng thái |
|---|---|---|
| Đổi tên IR → EIR | ký hiệu | báo cáo in `EIR`; tên trường `independence_ratio` giữ nguyên để run cũ/CSDL/UI đọc được |
| EIR* = (EEC−1)/(N−1), cờ "bằng chứng đơn nguồn" | 5.5.3 | **đã có** (`eir_chuan_hoa`, `don_nguon_goc`, `so_nguon_goc`); báo cáo nói thẳng "cả N nguồn cùng dẫn về một nguồn gốc" |
| EEC_cc (số thành phần sau ngưỡng θ), EEC_spec (Vendi bậc 1) | 5.5.2 | EEC_cc có (`so_nguon_goc`); Vendi chỉ có trong script thử nghiệm |
| Tổng hợp cấp báo cáo: EEC TB, Cov@EEC≥k, tỷ lệ đơn nguồn | 5.5.4 | dòng tổng kết báo cáo có số nhận định dưới k (= 1 − Cov@EEC≥k) và số nhận định nhiều nguồn một gốc |
| Baseline B1 (chuẩn hoá URL + băm), B2 (MinHash/SimHash), B3 (một ngưỡng chung), B4 (Vendi) | 6.3 | chưa — chỉ có B0 (`khong_tin_hieu`) và B5 (`day_du`); hàm chuẩn hoá URL có trong `db/importer.py` nhưng chưa thành baseline |
| Cắt bỏ: noisy-OR vs max; ba biến thể EEC; bỏ xuyên ngôn ngữ | 6.3 | bỏ từng tín hiệu đã có; ba mục còn lại chưa |
| Hiệu chuẩn theo F-beta, β > 1 | 5.5.5 | chưa |
| Tầng 1: P/R/F1/F-beta tách mono/cross, AUC-ROC, ARI | 6.4 | chỉ có precision/recall theo tín hiệu (`do_tin_hieu.py`) |
| Tầng 2: Spearman, MAE giữa EEC tự động và EEC từ nhãn | 6.4 | chưa |
| Tầng 3: Recall@k, α-nDCG@10, Subtopic Recall | 6.4 | chưa |
| Tầng 4: citation precision/recall kiểu AIS/ALCE, bao phủ theo nugget | 6.4 | chỉ có `citation_accuracy` **cấu trúc** (câu có trỏ tới bằng chứng hay không), chưa kiểm bằng chứng có thật sự ủng hộ câu |
| Tầng 5: AUC của EEC, ECE, chi phí token | 6.4, 6.5.1 | chưa (nhật ký gọi mô hình đã ghi token → chi phí tính được) |
| κ Cohen, α Krippendorff | 6.2.2 | chưa |
| Wilcoxon + kích thước hiệu ứng, 3 lần chạy/cấu hình | 6.4 | chưa |
| Tỷ lệ nhất quán thuật ngữ (trên danh mục chốt trước), tỷ lệ bảo toàn trích dẫn | 5.7 | thuật ngữ đang là điểm 1–5 do mô hình chấm — **khác** định nghĩa đề cương; bảo toàn trích dẫn chưa có |
| Snapshot: nội dung thô + thời điểm + mã băm mỗi trang | 6.7.2 | một phần: `raw_text`, `retrieved_at` nằm trong `runs/*.json`; cột `raw_text_sha256` có trong CSDL; chưa băm lúc thu thập |
| **Chạy thực nghiệm chính trên snapshot đóng băng** | 6.7.2 | **đã có** — `snapshot.che_do: ghi | phat_lai` bọc cả ba nhà cung cấp; phát lại không gọi mạng, kiểm SHA-256 toàn văn |
| robots.txt, giới hạn tần suất truy cập | 6.7.3 | **đã có** cho trang agent tự tải (RFC 9309, giãn nhịp theo máy chủ + Crawl-delay); User-Agent trung thực |
| Chặn miền nguồn của ViFactCheck khi chạy TN3 | 6.5.1 | chưa |
| Mô hình nhỏ cục bộ cho đọc/tóm tắt | 6.7.1 | `get_local_reader_llm()` tồn tại, không bước nào gọi |
| Truy cập trực tiếp nguồn đặc thù | Bảng 1 | cơ chế có, `direct_access_domains: []` rỗng |

## D. Dữ liệu và gán nhãn — phần không lập trình được

| Cam kết | Hiện có |
|---|---|
| Khảo sát thí điểm: 10 chủ đề, ~300 bài, tuần 1 | chưa |
| 90–120 truy vấn, người thứ hai duyệt | **15** (3 lĩnh vực) |
| ~800 cặp D0–D4, ≥ 250 cặp Việt–Anh, ≥ 30% cặp âm khó | 16 cụm / 56 bản sao; 4 cặp translation; **0 cặp âm** |
| Hai người gán độc lập + người thứ ba; hướng dẫn gán; gán thử 100 cặp | chưa |
| Chia dev/test theo truy vấn | chưa |

Ghi chú nhỏ: `cap_trung_lap_tieng_viet.json` tự mâu thuẫn — `thong_ke` ghi
22 verbatim / 52 URL, đếm thật từ `examples` là 26 verbatim / 56 bản sao.

## E. Khớp với đề cương

Tác tử đơn mô-đun, sáu bước; vòng nghiên cứu có trần bước và sàn truy vấn
(cần sửa điều kiện dừng — B3); hai ngưỡng tương đồng tách theo cặp ngôn ngữ;
tách từ + chuẩn hoá dấu; BGE-M3; Tavily + trình duyệt + OpenAlex; báo cáo
song ngữ + bảng thuật ngữ, mỗi trích dẫn kèm liên kết; mô hình chấm điểm tách
khỏi mô hình viết; ViFactCheck và PhoMT có mẫu; phạm vi ba lĩnh vực; các mục
ngoài phạm vi (đa tác tử, RL trực tuyến, đa phương thức, huấn luyện mô hình
dịch) đều không làm.

## F. Tiến độ theo kế hoạch 13 tuần mới (§10.2)

Hôm nay 26/09/2026 là **tuần 4** (bắt đầu 01/09). Kế hoạch mới chia hai luồng:

* **Luồng kỹ thuật** — đi trước: phần của tuần 2–3 (nguyên mẫu) và phần lớn
  tuần 4–5 (tín hiệu, đồ thị) đã có, chỉ còn chỉnh theo mục B.
* **Luồng dữ liệu** — **trễ khoảng ba tuần**: theo kế hoạch, cuối tuần 3 phải
  xong khảo sát thí điểm, 90–120 truy vấn, snapshot nguồn, hướng dẫn gán nhãn
  và vòng gán thử 100 cặp kèm κ; tuần 4–5 là gán chính ~800 cặp. Chưa mục nào
  bắt đầu.

Chính đề cương viết rằng gán nhãn "cần 3–4 tuần và không thể đợi hệ thống
hoàn thiện" — nên luồng dữ liệu, không phải luồng mã, là đường găng.

## G. Chỗ đề cương nên tự sửa

1. **Định nghĩa EEC chính** — xem B1.
2. **"EEC là chặn trên" (§5.4, §8.1)** chỉ đúng khi không có cạnh dương giả.
   §5.5.5 thừa nhận cạnh dương giả có tồn tại, và việc chọn β > 1 còn cố ý
   chấp nhận thêm chúng. Nên viết "chặn trên, trong giới hạn tỷ lệ cạnh dương
   giả đo được ở TN2".
3. **Đơn vị đếm** — nên nói rõ một nguồn cho nhiều trích dẫn vẫn là một phần
   tử của S(c) (xem A1), vì đây là chỗ cài đặt dễ làm sai.
4. Ba ô "cần điền" ở §6.7.1 (tên/phiên bản LLM, mô hình cục bộ, ngân sách API)
   và các tài liệu tham khảo đánh dấu [cần kiểm chứng] vẫn còn nguyên.
