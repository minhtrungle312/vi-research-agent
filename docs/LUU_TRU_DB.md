# Lưu trữ lâu dài: thiết kế cơ sở dữ liệu

Trạng thái hiện tại: mỗi lần chạy ghi một tệp `runs/<run_id>.json` (state +
config_snapshot + model_versions). Không có DB, không có chỉ mục, không lưu
prompt/phản hồi thô, và `runs/` nằm trong `.gitignore`.

## Nguyên tắc: JSON là bản gốc, DB là lớp truy vấn

`runs/*.json` vẫn là bản ghi gốc bất biến của một lần chạy. DB được **nạp
lại được** từ chúng bằng `scripts/import_run.py`. Lý do:

* Đổi lược đồ DB giữa luận văn là chuyện chắc chắn xảy ra. Nếu DB là bản gốc
  thì mỗi lần đổi là một migration có rủi ro mất dữ liệu; nếu DB dựng lại
  được thì migration xấu nhất chỉ tốn thời gian nạp lại.
* Agent không phải mở kết nối DB lúc chạy — một chỗ hỏng ít đi trên đường
  chạy thật, và pipeline vẫn test được không cần DB.

**Ngoại lệ quan trọng:** dữ liệu *chỉ có trong DB* là **nhãn do người gán**
(nhóm D bên dưới). Nó không tái tạo được từ JSON. Hai hệ quả bắt buộc:
xuất định kỳ ra `data/eval/labels_*.csv` và commit vào git; và mọi thao tác
xoá trên nhóm D phải là `deleted_at` chứ không phải `DELETE`.

## Quy ước chung

* Khoá chính của thực thể theo lần chạy: **gộp `(run_id, id)`**, không phải
  `id` một cột. Lý do phát hiện khi chạy thật: `schemas.py` sinh id **cục bộ
  theo từng lần chạy** (`c1`, `e1`, `s1`...), nên id một cột làm lần chạy thứ
  hai đâm vào lần thứ nhất (`UNIQUE constraint failed: claim.id`). Áp dụng cho
  `sub_query`, `source`, `claim`, `evidence`, `evidence_cluster`, `conflict`;
  hai bảng con (`conflict_claim`, `evidence_cluster_member`) mang theo `run_id`
  và khoá ngoại gộp. Các bảng còn lại tự sinh id có tiền tố `run_id` lúc nạp
  (`statement`, `dependency_edge`, `query_log`, `verification_issue`,
  `llm_call`) nên không cần đổi.
* Id gốc được giữ nguyên trong cột `id` thay vì thêm tiền tố lúc nạp: số
  trong DB phải tra ngược được sang `runs/<run_id>.json` mà không cần giải mã.
* Thời gian: lưu UTC, kiểu `TIMESTAMPTZ` (Postgres) / `TEXT` ISO-8601 (SQLite).
* Trường danh sách ngắn (`claim_ids`, `external_ids`) lưu JSON; trường có
  truy vấn theo nó thì tách bảng nối (`statement_evidence`).
* Embedding lưu nhị phân float32 (`BYTEA`/`BLOB`), **không** lưu JSON: một
  vector 1024 chiều là 4 KB nhị phân so với ~20 KB text.
* Encoding UTF-8; MySQL phải là `utf8mb4` + `utf8mb4_unicode_ci`, nếu không
  tiếng Việt có dấu sẽ hỏng khi so sánh/sắp xếp.

---

## Nhóm A — lần chạy và chi phí

### `run`
| cột | kiểu | ghi chú |
|---|---|---|
| `run_id` | TEXT PK | `20260920T101500Z-ab12cd34` |
| `query` | TEXT | câu hỏi gốc, hiện chỉ nằm sâu trong state |
| `started_at`, `finished_at` | TIMESTAMP | |
| `status` | TEXT | `succeeded` / `failed` / `partial` |
| `error` | TEXT NULL | |
| `config_hash` | TEXT FK → `config` | |
| `synthesis_mode` | TEXT | `single_pass` / `per_section` |
| `schema_version` | INT | phiên bản lược đồ log lúc ghi |
| `code_version` | TEXT | git commit của repo lúc chạy |
| `steps_taken`, `queries_issued` | INT | |
| `so_nguon`, `so_nhan_dinh`, `so_bang_chung` | INT | phi chuẩn hoá để xếp hạng nhanh |
| `eec_trung_vi`, `ir_trung_binh` | REAL NULL | NULL = chưa đo được, không phải 0 |
| `json_path` | TEXT | trỏ về `runs/<run_id>.json` |

### `config`
`config_hash TEXT PK`, `json JSON`, `first_seen_at`. Tách riêng vì hàng chục
lần chạy dùng chung một cấu hình; và `WHERE config_hash = ?` là cách gom
nhóm thí nghiệm rẻ nhất.

### `run_model`
`run_id`, `vai_tro` (`report`/`scoring`/`local_reader`/`embedding`),
`provider`, `model`, `temperature`. PK `(run_id, vai_tro)`.
Chuẩn hoá thay vì 4 cột trên `run` để lọc được "mọi run dùng model chấm X".

### `step_event`
`id`, `run_id`, `step_no`, `ten`, `trang_thai`, `started_at`, `finished_at`,
`stats JSON`. Hiện các sự kiện này **chỉ nằm trong RAM** của `JobRegistry` và
mất khi restart.

### `research_round` (từ `ThongKeVong`) — **thêm 21/09**

Một dòng mỗi vòng nghiên cứu: `(run_id, vong)` khoá chính, `so_nhanh_thieu`,
`truy_van_moi` (JSON), `truy_van_do_llm`, `so_nguon_moi`, `so_bang_chung_moi`,
`ly_do_dung`. Đây là bảng trả lời "vòng động tăng độ bao phủ hay chỉ tăng chi
phí" — số tổng cuối lần chạy không tách được phần nào do vòng tìm tiếp mang
lại. `run.so_vong` và `query_log.vong` cùng thêm trong lần này.

### `query_log` (từ `TruyVanDaPhat`)
`id`, `run_id`, `thu_tu`, `loai` (`tim_kiem`/`tim_kiem_domain`/`url_truc_tiep`/
`hoc_thuat`/`toan_van`), `noi_dung`, `so_nguon_moi`, `at`.

### `extraction_stats` (từ `ThongKeBocTach`)
`run_id` PK, `so_nguon_dua_vao`, `so_nguon_json_hong`, `so_muc_thieu_truong`,
`so_muc_id_sai`, `so_trich_dan_khong_nguyen_van`, `so_muc_giu_lai`.

### `llm_call` — **đã hiện thực**
`id`, `run_id`, `buoc` (1..6), `vai_tro`, `provider`, `model`, `temperature`,
`system_prompt`, `messages JSON`, `response_raw TEXT`, `parsed_ok BOOL`,
`token_in`, `token_out`, `latency_ms`, `error`, `at`, `muc_sub_query_id NULL`.

Đây là bảng tôi đặt ưu tiên cao nhất: không có nó thì không trả lời được
"câu sai này từ ngữ cảnh nào ra", và không chứng minh được ràng buộc "mỗi
mục chỉ thấy bằng chứng của nhánh mình" — thứ chỉ nhìn thấy trong prompt.

Nguồn ghi: `llm/nhat_ky.py` (JSONL, flush từng dòng) + móc trong
`llm/base.py`. Móc nằm ở **lớp cha của client**, không phải lớp bọc bên
ngoài: `complete_json` parse ngay bên trong client, nên bọc từ ngoài sẽ mất
đúng thứ cần nhất — phản hồi thô của những lượt JSON hỏng. `parsed_ok` được
điền vào cùng dòng nhờ hoãn ghi tới sau khi parse; lượt gọi lỗi cũng được
ghi (`error`) rồi ném tiếp. `buoc` lấy từ `_step` của orchestrator,
`sub_query_id` lấy từ vòng sinh từng mục trong `report/sections.py`.

---

## Nhóm B — bằng chứng (lõi, nơi EEC/IR sống)

### `sub_query`
`id` PK, `run_id`, `text`, `rationale`, `priority`.

### `source`
`id` PK, `run_id`, `url`, `url_hash` (index — để join xuyên lần chạy),
`domain`, `title`, `language`, `source_type`, `venue`, `doi`,
`fulltext_url`, `retrieved_at`, `retrieved_via`, `published_at`,
`external_ids JSON`, `referenced_ids JSON`, `raw_text TEXT`,
`raw_text_sha256`, `raw_text_len`.

`raw_text` giữ trong DB: trang web đổi hoặc chết, đây là thứ duy nhất không
lấy lại được. `url_hash` là cột cho phép hỏi "nguồn nào xuất hiện ở bao
nhiêu lần chạy" — câu hỏi đó hiện không hỏi được.

### `claim`
`id` PK, `run_id`, `sub_query_id` FK NULL, `text`, `embedding BLOB NULL`.

### `evidence`
`id` PK, `run_id`, `claim_id` FK, `source_id` FK, `quote`,
`segmented_tokens JSON`, `embedding BLOB NULL`.

### `dependency_edge` (từ `DependencyEdge`)
`id`, `run_id`, `source_a` FK, `source_b` FK, `signal`
(`near_duplicate_same_language` | `republish_or_syndication` |
`citation_or_quote` | `citation_metadata` | `cross_lingual_equivalence` |
`common_source`), `weight`, `detail`. Index `(run_id, signal)`.

### `evidence_metric` (từ `EvidenceMetrics`)
`run_id`, `claim_id` — PK đôi; `raw_source_count`,
`effective_evidence_count`, `independence_ratio`, `formula`.

### `evidence_cluster` (từ `EvidenceCluster`)
`id`, `run_id`, `claim_id`, `representative_evidence_id`,
`average_pairwise_weight`; bảng nối `evidence_cluster_member(cluster_id,
evidence_id)`. Tách ra vì phân rã cụm là thứ hội đồng sẽ hỏi "vì sao 4 nguồn
chỉ tính thành 1,8".

### `source_profile` (từ `SourceTrustProfile`)
`run_id`, `source_id` PK đôi; `url`, `ten_hien_thi`, `phan_loai`,
`nhan_phan_loai`, `loai_nguon`, `ngay_cong_bo`, `lay_qua`, `co_toan_van`,
`doi`, `trung_voi_source_ids JSON`.

### `conflict` (từ `EvidenceConflict`)
`id` PK, `run_id`, `sub_query_id NULL`, `evidence_id_a`, `evidence_id_b`,
`source_url_a`, `source_url_b`, `loai`, `mo_ta`, `phat_hien_boi`;
bảng nối `conflict_claim(conflict_id, claim_id)`.

---

## Nhóm C — báo cáo và kiểm cơ học

### `report`
`run_id` PK, `summary_vi`, `summary_en`, `generated_at`,
`so_luot_goi_mo_hinh`, `glossary_terms_used JSON`.

### `statement` (từ `CitedStatement`)
`id`, `run_id`, `thu_tu`, `sub_query_id NULL`, `claim_id NULL`, `text_vi`,
`text_en`. Bảng nối `statement_evidence(statement_id, evidence_id, thu_tu)`
— tách ra vì "câu nào dựa trên nguồn nào" chính là truy vấn hay dùng nhất.

### `unanswered_sub_query`
`run_id`, `sub_query_id` PK đôi, `text`.

### `verification` (từ `KetQuaKiemTra`)
`run_id` PK (hoặc `(run_id, verified_at)` nếu chạy kiểm nhiều lần),
`so_cau`, `so_cau_khong_trich_dan`, `so_id_khong_ton_tai`,
`so_cau_co_so_lieu_lech`, `so_so_lieu_kiem`, `ty_le_cau_sach`,
`verifier_version`, `verified_at`.

Cho phép nhiều dòng mỗi run là cố ý: kịch bản demo nhịp 4 là **sửa lệch một
con số rồi chạy lại bộ kiểm** — lần kiểm đó phải lưu được cạnh lần kiểm sạch,
không ghi đè lên nó.

### `verification_issue` (từ `LoiKiemTra`)
`id`, `run_id`, `verified_at`, `loai` (`id_khong_ton_tai` /
`cau_khong_trich_dan` / `so_khong_co_trong_trich_dan`), `sub_query_id`,
`trich_cau`, `chi_tiet`.

---

## Nhóm D — thí nghiệm và nhãn người gán (chỉ có trong DB)

### `experiment`
`id` PK, `ten`, `mo_ta`, `bien_doi_gi` (vd `synthesis_mode`), `created_at`.

### `experiment_run`
`experiment_id`, `run_id`, `nhanh` (vd `single_pass` / `per_section`),
`ghi_chu`. PK đôi.

### `annotator`
`id`, `ten_viet_tat`, `vai_tro`. Không lưu thông tin cá nhân ngoài định danh
viết tắt.

### `label_source_pair` — nhãn cho đồ thị phụ thuộc
`id`, `run_id NULL`, `url_a`, `url_b`, `nhan` (`doc_lap` / `trung_lap` /
`dan_lai` / `khong_ro`), `annotator_id`, `ly_do`, `labeled_at`,
`deleted_at NULL`. Đây là tập để chấm precision/recall của tầng phát hiện
phụ thuộc, tức là căn cứ cho chính con số EEC/IR.

### `label_statement_support` — nhãn *applicability*
`id`, `run_id`, `statement_id`, `nhan` (`duoc_ho_tro` / `mot_phan` /
`khong_ho_tro`), `annotator_id`, `ly_do`, `labeled_at`, `deleted_at NULL`.
Bộ kiểm cơ học **không** đo được điều này; nó phải do người chấm trên mẫu.

### `threshold_sweep`
`id`, `tham_so` (vd `eec_warning_threshold`), `gia_tri`, `run_id` hoặc
`label_set`, `precision NULL`, `recall NULL`, `n_mau`, `at`.
Cột `NULL` được phép và có nghĩa "chưa đo được" — theo quy ước báo cáo số đo
của repo, thiếu điều kiện thì trả `None`, không trả `0`.

---

## Nhóm E — tuỳ chọn, tiết kiệm tiền API

### `fetch_cache`
`url_hash` PK, `url`, `fetched_at`, `http_status`, `content_sha256`,
`raw_text`, `language`. Chạy lại cùng truy vấn hiện gọi lại search API và tải
lại trang từ đầu; với thí nghiệm cắt bỏ (chạy nhiều biến thể trên cùng bằng
chứng) thì bảng này cắt phần lớn chi phí. Cần cột `fetched_at` và một quy
tắc hết hạn, vì dùng bản cache cũ mà không nói ra là làm sai kết quả.

---

## Riêng cho MySQL / MariaDB

Bốn chỗ dưới đây không phải tiểu tiết: ba chỗ đầu làm **mất dữ liệu trong im
lặng** hoặc làm lệnh nạp vỡ giữa chừng.

| Vấn đề | Phải làm |
|---|---|
| `TEXT` chỉ chứa 64 KB. Toàn văn một trang luật hoặc một bài báo dài vượt ngưỡng này thường xuyên, và MySQL ở chế độ mặc định **cắt cụt rồi chỉ cảnh báo**. | `source.raw_text`, `llm_call.messages`, `llm_call.response_raw` dùng `MEDIUMTEXT` (16 MB). Bật `sql_mode=STRICT_ALL_TABLES` để cắt cụt thành lỗi chứ không thành cảnh báo. |
| Khoá và chỉ mục cần độ dài xác định; `url` dài không index trực tiếp được. | Mọi id dùng `VARCHAR(64)` (uuid4 hex là 32 ký tự). `url` dùng `VARCHAR(2048)` **không** index; index đặt trên `url_hash CHAR(64)` (sha256 hex). |
| Collation mặc định có thể là `latin1` hoặc `utf8mb3` → tiếng Việt có dấu sắp xếp sai hoặc lỗi khi chèn. | `CREATE DATABASE ... CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;` Dùng `utf8mb4_unicode_ci` chứ không `utf8mb4_0900_ai_ci` để chạy được cả trên MariaDB. |
| `max_allowed_packet` mặc định (thường 4–16 MB) chặn một `INSERT` mang toàn văn dài. | Nạp theo lô nhỏ, và kiểm `SHOW VARIABLES LIKE 'max_allowed_packet'` trước khi nạp. |

Các kiểu còn lại: `DATETIME(6)` lưu UTC (không dùng `TIMESTAMP` — nó tự quy
đổi múi giờ theo phiên kết nối); `JSON` cho các trường danh sách (MariaDB
coi `JSON` là `LONGTEXT` kèm ràng buộc, vẫn dùng được); `VARBINARY(8192)`
cho embedding; `DECIMAL(6,3)` cho `weight`/`independence_ratio` nếu muốn so
sánh chính xác, `DOUBLE` nếu chấp nhận sai số dấu phẩy động; `TINYINT(1)`
cho boolean. Mọi bảng `ENGINE=InnoDB`.

## Chỉ mục tối thiểu

`run(started_at)`, `run(config_hash)`, `source(run_id)`, `source(url_hash)`,
`evidence(run_id, claim_id)`, `evidence(source_id)`,
`dependency_edge(run_id, signal)`, `evidence_metric(run_id)`,
`statement_evidence(evidence_id)`, `llm_call(run_id, buoc)`,
`verification_issue(run_id, loai)`.

## Việc cần làm (theo thứ tự)

1. `db/models.py` (SQLAlchemy) + `alembic` migration đầu tiên.
2. `scripts/import_run.py <runs/*.json>` — nạp lại được, chạy nhiều lần không
   nhân bản (upsert theo `run_id`).
3. ~~Ghi `llm_call`~~ — đã làm: móc trong `LLMClient` ghi
   `runs/<run_id>.llm.jsonl`, importer nạp vào DB.
4. Thêm `schema_version` vào payload `save_run`.
5. Truy vấn tổng hợp cho chương kết quả (view hoặc `scripts/report_stats.py`).

## Cách chạy (đã hiện thực)

Mã nằm ở `src/vi_research_agent/db/` (`models.py`, `session.py`, `importer.py`)
và hai script `scripts/init_db.py`, `scripts/import_run.py`. Phụ thuộc thêm:
`sqlalchemy`, `pymysql`, `cryptography` (MySQL 8 dùng `caching_sha2_password`,
thiếu `cryptography` thì kết nối bị từ chối ngay ở bước bắt tay).

1. Đặt chuỗi kết nối vào `.env` (xem `.env.example`). Chuỗi này **không** nằm
   trong YAML và không nằm trong mã.
2. `python scripts/init_db.py` — tạo database utf8mb4 nếu chưa có, tạo bảng,
   in các biến máy chủ. Lệnh trả mã lỗi khác 0 nếu có cảnh báo, vì cả ba cảnh
   báo đều thuộc loại làm mất dữ liệu trong im lặng.
3. `python scripts/import_run.py` — nạp toàn bộ `runs/*.json`. Nạp lại cùng
   một tệp không sinh hàng trùng: mọi hàng của `run_id` bị xoá rồi chèn lại.
   Nhóm bảng nhãn người gán nằm ngoài đường xoá này.

Kiểm chứng trong `tests/test_db_import.py`. SQLite được dùng để test, nên
engine bật `PRAGMA foreign_keys=ON`; không bật thì khoá ngoại không chạy và
bộ test sẽ xanh giả trong khi MySQL thật thì không. Riêng các kiểu cột của
MySQL không test được trên SQLite nên được pin bằng cách biên dịch DDL với
dialect MySQL và so chuỗi (`MEDIUMTEXT`, `ENGINE=InnoDB`, `DATETIME(6)`).

Nhật ký gọi mô hình: bật bằng `agent.bat_nhat_ky_llm(...)` ở nơi gọi
(`cli.py` và job của API đều đã bật, trừ khi `--no-save-run`). `run_id` được
cấp **trước** khi chạy để `runs/<run_id>.json` và `runs/<run_id>.llm.jsonl`
khớp nhau; `scripts/import_run.py` tự nạp tệp `.llm.jsonl` đi kèm.

Một điểm cần biết: lần chạy vỡ giữa chừng vẫn để lại `.llm.jsonl` nhưng
không có `runs/<run_id>.json`, nên importer bỏ qua nó (`llm_call` khoá ngoại
tới `run`). Tệp vẫn đọc được bằng tay — đó thường là lần chạy cần soi nhất.

## Kiểm khói trên máy chủ thật

`python scripts/kiem_tra_db.py` ghi một lần chạy giả rồi đọc lại và so từng
giá trị, sau đó tự xoá (`--giu` để giữ lại mà soi bằng SQL).

Vì sao cần dù bộ test đã xanh: test chạy trên SQLite, phần riêng của MySQL
chỉ được kiểm bằng cách so **chuỗi DDL sinh ra** — chưa lần nào chạm máy chủ
thật. Bốn thứ chỉ hỏng ở đó, và hỏng trong im lặng: dấu tiếng Việt + emoji
(cột không phải utf8mb4 thì chữ thành `?`), bài dài quá 64 KB (`TEXT` cắt
cụt, và `sql_mode` thiếu `STRICT_TRANS_TABLES` thì cắt không báo), micro giây
của `DATETIME(6)` (mất thì hai lần chạy trong cùng một giây hết phân biệt
được thứ tự), và blob embedding (sai định dạng thì đọc ra vẫn là số, chỉ là
số khác — không bao giờ ném exception).

Script đi qua đúng đường thật (`save_run` → JSON → `nap_tep`) chứ không tự
dựng hàng ORM: dựng thẳng thì bỏ qua đúng đoạn dễ sai nhất.

**Nếu đã tạo bảng trước ngày đổi khoá chính:** `create_all` không sửa bảng
đã tồn tại, nên phải xoá rồi tạo lại (`DROP DATABASE <tên>;` rồi chạy lại
`init_db.py`). Bỏ qua bước này thì lược đồ cũ vẫn còn, và lỗi chỉ hiện ra ở
lần chạy pipeline thứ hai.

## Đổi lược đồ 21/09/2026 (lần hai)

Thêm bảng `research_round`, cột `run.so_vong`, cột `query_log.vong` — tất cả
đi kèm vòng nghiên cứu. `create_all` không sửa bảng đã tồn tại, nên phải
`DROP DATABASE <tên>;` rồi chạy lại `scripts/init_db.py` (32 bảng).

## Đổi lược đồ 26/09/2026

`evidence_metric` thêm `so_nguon_goc`, `eir_chuan_hoa`, `don_nguon_goc` (NULL ở
run cũ); `research_round` thêm `so_nhan_dinh_duoi_k`. Vẫn 32 bảng. Lại phải
`DROP DATABASE <tên>;` rồi chạy `scripts/init_db.py`, `scripts/import_run.py`.
