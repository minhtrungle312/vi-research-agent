# Nhật ký sự cố trong quá trình phát triển agent

Tổng hợp các vấn đề đã gặp từ 12/09/2026 đến 10/11/2026, kèm nguyên nhân và cách
đã giải quyết. Nguồn: lịch sử các phiên làm việc, `runs/*.json` + `runs/*.llm.jsonl`
của các lần chạy thật, và bộ test. Mỗi mục ghi:

- **Triệu chứng**: điều quan sát được.
- **Nguyên nhân**: điều kiểm tra được trong mã hoặc dữ liệu (ghi rõ khi chỉ là suy luận).
- **Giải quyết**: cách sửa đã làm, kèm tệp liên quan.
- **Trạng thái**: ✅ đã sửa · ⚠️ đã giảm nhẹ / sửa một phần · ⏳ còn mở.

Phần cuối có danh sách các vấn đề còn mở, và các bài học rút ra dùng được cho
Chương 3–4 của luận văn.

---

## A. Phương pháp EEC/IR và đồ thị phụ thuộc

### A1. Công thức EEC toàn cục cho giá trị sai khi các cụm có kích thước khác nhau ✅
- **Triệu chứng:** 10 bản đăng lại của một bài cộng 3 nguồn độc lập (n = 13, 4 cụm) chỉ cho EEC ≈ 1,64. Thêm một bản sao vào hai nguồn độc lập thì EEC lại *giảm* (2,0 → 1,5).
- **Nguyên nhân:** design effect của Kish được định nghĩa trên tương quan **trong cụm**. Lấy trung bình trên toàn ma trận cặp thì trộn lẫn các cặp độc lập giữa hai cụm với các cặp trùng trong cùng cụm. Hai cách tính chỉ cho cùng kết quả khi mọi cụm có cùng kích thước.
- **Giải quyết:** EEC = Σ_c n_c / (1 + (n_c − 1)·w̄_c) tính trên từng thành phần liên thông, cắt cạnh theo ngưỡng θ. Công thức cũ giữ lại làm nhánh đối chứng (`evidence_metrics.formula: global_design_effect`). Mô phỏng biết trước đáp án cho thấy Kish theo cụm vững nhất trên 18 tổ hợp (`scripts/thu_nghiem_cong_thuc_eec.py`); đoạn thay thế §5.5.2 của đề cương nằm ở `docs/DE_CUONG_5_5_2_SUA.md`. Có test kiểm tính đơn điệu.

### A2. EEC đếm bằng chứng thay vì đếm nguồn ✅
- **Triệu chứng:** một bài có hai trích dẫn cho EEC = 2 và IR = 1.
- **Nguyên nhân:** đỉnh của đồ thị là bằng chứng (`ExtractedEvidence`), không phải nguồn.
- **Giải quyết:** gắn `source_id` lên từng đỉnh. `compute_evidence_metrics` gộp bằng chứng về cấp nguồn trước khi tính, và trọng số giữa hai nguồn lấy theo cặp trích dẫn có trọng số lớn nhất (26/09).

### A3. Thiếu loại phụ thuộc "cùng nguồn gốc" (common_source) ✅
- **Triệu chứng:** hai bài viết khác câu chữ nhưng cùng dẫn một văn bản hoặc số liệu gốc lại bị coi là độc lập. Trên 16 cụm nhãn tay, EEC bị thổi lên 23,5%, và ba cụm bị báo IR = 1 ("độc lập hoàn toàn").
- **Nguyên nhân:** cả bốn detector cũ đều so A với B trực tiếp. Tài liệu gốc thường không có trong tập bằng chứng, nên chúng không có gì để nối.
- **Giải quyết:** thêm tín hiệu common_source. Hai bằng chứng chỉ được nối khi cùng nêu một số hiệu văn bản trong hoặc cạnh trích dẫn đỡ **cùng một nhận định**. Trọng số đặt khoảng 0,9 (không phải 1) và cần biện luận trong luận văn.

### A4. `cosine_similarity` trả 1.0000000000000002 làm sập bước 4 ✅
- **Triệu chứng:** hai bài đăng lại y nguyên làm pydantic báo lỗi `DependencyEdge.weight ≤ 1`.
- **Nguyên nhân:** sai số dấu phẩy động khi tính `float(np.dot())`.
- **Giải quyết:** kẹp kết quả về [−1, 1] trong `preprocessing/embeddings.py`. **Bài học:** vector trong test hồi quy phải thật sự gây tràn (`[0.6, 0.8000000000000002]`). Đã xác nhận test chuyển đỏ khi tạm bỏ phần kẹp.

### A5. Nhãn ngôn ngữ theo trang làm chọn sai ngưỡng tương đồng ✅
- **Triệu chứng:** ở run AI/việc làm `8a8228b4`, 35/118 bằng chứng bị gắn sai ngôn ngữ. Cặp EN–EN dùng ngưỡng xuyên ngữ 0,70 (quá lỏng), còn trang tiếng Anh bị gắn nhãn `vi` dùng ngưỡng 0,90 (quá chặt).
- **Nguyên nhân:** `_guess_language` của Tavily gắn `vi` nếu trang có bất kỳ dấu tiếng Việt nào, ngược lại gắn `other`; không bao giờ gắn `en`. OpenAlex cũng để `language = null` với khoảng 1/3 bài tiếng Việt.
- **Giải quyết:** `preprocessing/ngon_ngu.py` nhận diện ngôn ngữ cho **từng đoạn trích** và gắn EN tường minh; ngưỡng được chọn theo cặp đoạn trích (07/11). Với OpenAlex, `_infer_language` chỉ suy ra tiếng Việt, không đoán EN.

### A6. Kết hợp tín hiệu bằng `max`, trong khi đề cương ghi noisy-OR ⚠️
- **Giải quyết:** thêm `ket_hop_tin_hieu: max | noisy_or` kèm `he_so_tin_hieu`; mặc định vẫn là `max`. Chọn cách nào cần dữ liệu có nhãn (TN2) và ý kiến giảng viên.

### A7. IR gián đoạn tại ngưỡng tương đồng ⏳
- Cosine thô được dùng thẳng làm trọng số, nên IR nhảy từ 1,000 (sim 0,899) xuống 0,526 (sim 0,901). Chuẩn hoá lại thang trong khoảng [θ, 1] sẽ hết nhảy, nhưng làm đổi mọi con số. Phải quyết trước khi chạy số liệu chính thức.

---

## B. Luồng agent: vòng nghiên cứu, ngân sách, điều kiện dừng

### B1. Agent chạy tĩnh 6 bước, chưa "động" như đề cương ✅
- **Giải quyết (21/09 → 26/09):** bước 2–3, rồi bước 2–5, chạy thành vòng lặp (`pipeline/vong_nghien_cuu.py`). Việc có tìm tiếp hay không do **số đo** quyết định; chỉ nội dung truy vấn vòng sau là do mô hình viết lại, có đường dự phòng xác định khi mô hình trả rác.
- **Lỗi phụ gặp khi dựng vòng lặp:**
  - truy vấn vòng sau phải **giữ nguyên id nhánh**, cấp id mới thì độ bao phủ không bao giờ đóng;
  - bước lấp sàn `min_queries` sinh 3 truy vấn **trùng hệt nhau** khi kế hoạch chỉ có một nhánh, tức 3 lần gọi API trả cùng kết quả (đã loại trùng và xoay hậu tố);
  - bộ hậu tố dự phòng phải khác bộ hậu tố lấp sàn, nếu không vòng 1 đã dùng hết ứng viên.

### B2. Dừng theo "số nguồn phân biệt" bị lừa bởi bài đăng lại ✅
- **Nguyên nhân:** hai trang đăng lại cùng một bài vẫn được đếm là 2 nguồn, nên nhánh đó bị coi là đã đủ.
- **Giải quyết:** điều kiện dừng mặc định chuyển sang EEC ≥ k theo nhận định trọng yếu (đề cương §5.6). Prompt viết lại truy vấn nhắm nguồn độc lập (nguồn sơ cấp, toà soạn khác, ngôn ngữ khác). Tiêu chí cũ giữ làm `tieu_chi_dung: so_nguon` để đối chứng.

### B3. Lần chạy thật đầu tiên ra báo cáo rỗng ✅
- **Triệu chứng (run `8bb9a5b0`, 17/10):** thu 71 nguồn, chỉ đọc 8 nguồn, ra 0 nhận định.
- **Nguyên nhân:**
  1. `max_steps = 25` dùng chung cho tìm kiếm và bóc tách. Tìm kiếm tiêu 17 bước nên bóc tách chỉ còn 8.
  2. Nguồn được đọc theo thứ tự đến.
  3. 8 kết quả đầu của Tavily cho truy vấn tiếng Việt đều là trang Microsoft lạc đề, nên mô hình trả `{"items": []}`, và đó là câu trả lời đúng.
- **Giải quyết:**
  - tách hạn mức đọc riêng (`max_nguon_doc_moi_vong: 15`);
  - chọn nguồn để đọc theo cosine BGE-M3 với câu hỏi (`pipeline/xep_nguon.py`); nguồn dư vào hàng chờ cho vòng sau.

### B4. Điều kiện dừng theo EEC không bao giờ kích hoạt ✅ (đổi dạng tiêu chí)
- **Triệu chứng:** mọi lần chạy đều dừng vì `het_ngan_sach_buoc` hoặc `het_tran_vong`.
- **Nguyên nhân:** 90–97% nhận định chỉ có 1 nguồn độc lập, nên điều kiện "mọi nhận định trọng yếu đạt EEC ≥ k" không bao giờ thoả, kể cả với k = 2 (đã mô phỏng trên 6 run).
- **Giải quyết (08/11):** thêm tiêu chí `eec_bao_hoa`: dừng khi một vòng mới làm độ phủ EEC tăng ít hơn `nguong_bao_hoa`. Thêm chế độ `ghi_du_vong` để khi ghi snapshot thì luôn chạy đủ vòng, nhờ đó TN4 phát lại được mọi chiến lược dừng. Ngưỡng **chưa hiệu chuẩn**: với dữ liệu của 50 câu, ngưỡng 0,05 cho dừng sau vòng 2 ở 8/50 câu, ngưỡng 0,10 ở 21/50 câu.

### B5. Vòng 3 chưa bao giờ chạy ✅
- **Nguyên nhân:** vòng 1 đã tiêu 15–17 trong 25 bước tìm kiếm.
- **Giải quyết:** `max_steps: 45`. Đợt `ghi50` cho thấy cả 50/50 câu đều chạy đủ 3 vòng.

### B6. Cờ `truy_van_do_llm` trong `vong_log` lệch một vòng ✅
- Cờ được gán vào bản ghi của vòng trước. Đã sửa để cờ đi cùng truy vấn của chính vòng đó, và sửa test cũ vốn đang khẳng định đúng hành vi sai.

---

## C. Bóc tách bằng chứng (bước 3) và prompt

### C1. Prompt bóc tách không chứa câu hỏi gốc ✅
- **Triệu chứng:** mô hình trả rỗng với những tài liệu đúng nội dung nhưng lệch từ khoá hoặc năm.
- **Nguyên nhân:** prompt chỉ đưa vào truy vấn con (chuỗi từ khoá), nên mô hình coi từ khoá là điều kiện phải khớp.
- **Giải quyết:** đưa câu hỏi gốc vào đầu ngữ cảnh và cho phép `sub_query_id = null`. Trên 10 tài liệu ViFactCheck, số nhận định giữ lại tăng từ 2,3 lên 9,3. **Bài học:** 218 test xanh vẫn không bắt được lỗi này, vì đây là lỗi hợp đồng giữa prompt và mô hình, không phải lỗi mã.

### C2. Mất dữ liệu mà không có dấu vết ✅
- Bước 1 bỏ truy vấn con sai lược đồ; bước 3 bỏ JSON hỏng, trích dẫn không nguyên văn và id lạ; bước 6 bỏ sót nhận định. Không trường hợp nào báo lỗi.
- **Giải quyết:** mọi nhánh "bỏ qua rồi đi tiếp" đều ghi số đếm và `logging.warning`. Có test riêng `tests/test_mat_mat_am_tham.py`, kiểm rằng mất mát **được đếm**.

### C3. Qwen bóc tách kém hơn Claude với prompt viết cho Claude ✅
- **Triệu chứng:** qwen3.8-flash bị loại 35% trích dẫn vì sai nguyên văn; qwen3.7-plus trả rỗng ở 12/30 nguồn.
- **Giải quyết:** thêm biến thể prompt theo hồ sơ mô hình (`pipeline/prompt_boc_tach.py`): `goc` giữ nguyên prompt cũ, thêm `chat` và `chat2`, cùng hai cách so khớp `chinh_xac` và `noi_long` (nới lỏng khoảng trắng, Unicode, dấu câu, và trả về đoạn gốc của nguồn).

### C4. Qwen Max sinh nhận định "meta" và tự thêm năm, ngày ✅
- **Triệu chứng:** có nhận định kiểu "tài liệu này không đề cập đến thép" lọt vào báo cáo. Claude chép số từ **phần chữ của nhận định** do Max viết, chứ không lấy từ trích dẫn.
- **Nguyên nhân:** prompt `chat` ép phải rút nhận định từ mọi nguồn.
- **Giải quyết:** prompt `chat2` cấm nhận định mô tả chính tài liệu, và chỉ cho nhận định diễn đạt lại nội dung có trong trích dẫn. Thêm bộ lọc `la_nhan_dinh_meta`; quét 889 nhận định thì bộ lọc không bắt nhầm câu nào. Kết quả: số câu lệch số liệu từ 3 về 0.

### C5. Thống kê "giữ nhờ so khớp nới lỏng" luôn bằng 0 ✅
- **Nguyên nhân:** `cong_don_thong_ke` liệt kê tay từng trường nên bỏ sót trường mới thêm.
- **Giải quyết:** cộng tự động mọi trường của `ThongKeBocTach`, kèm test hồi quy.

### C6. Văn bản tiếng Việt từ Tavily mất chữ â/Â ✅
- **Triệu chứng:** "Liên minh chu u"; 28/46 nguồn tiếng Việt bị mất. Snapshot đã ghi cũng lỗi sẵn.
- **Giải quyết:** `search/sua_mat_ky_tu.py` nhận diện văn bản mất â rồi tải lại trang bằng trình tải dự phòng. Bản mới chỉ được nhận khi là **cùng một bài**, kiểm bằng độ phủ cụm 6 từ ≥ 0,6. Trần đếm số **lượt tải**, không đếm số lượt thành công.

---

## D. Viết báo cáo (bước 6) và kiểm tra tự động

### D1. Claude trả 0 ký tự dù tiêu hết 8.192 token ✅
- **Nguyên nhân (suy luận từ log `token_out = 8192`, `response_raw` rỗng):** chế độ suy nghĩ thích ứng (adaptive thinking) dùng hết trần token ra.
- **Giải quyết:** thêm `thinking: disabled` và `max_tokens: 32000` vào config. Client Anthropic luôn gọi `messages.stream` (SDK 1.7 từ chối gọi không stream khi max_tokens lớn) và ghi `stop_reason`. Khi phản hồi rỗng, thử lại một lần với trần gấp đôi, sau đó báo `PhanHoiRong`.

### D2. Báo cáo một lượt bị cắt giữa câu ✅
- **Nguyên nhân:** với 127 nhận định, độ dài đầu ra vượt cả 32.000 token.
- **Giải quyết:** chuyển mặc định sang `per_section`: mỗi mục là một lượt gọi riêng, mục lỗi không kéo theo cả báo cáo. Thêm giới hạn `max_nhan_dinh_moi_muc: 6`.

### D3. Một mục lớn mất vì JSON có ngoặc kép không escape ✅
- **Triệu chứng:** mục 22 nhận định bị ghi là "không thu được bằng chứng".
- **Giải quyết:**
  - thử lại một lần khi JSON hỏng, và prompt cấm dùng ngoặc kép thẳng;
  - `SubQueryGap.ly_do` phân biệt "không có bằng chứng" với "lỗi khi soạn";
  - lượt viết tóm tắt cũng được thử lại một lần (08/11, sau khi PL-08 mất tóm tắt).

### D4. Bộ kiểm số liệu báo nhầm ✅
- **Triệu chứng:** 5/7 cờ là báo nhầm: CO₂ với CO2, tên tháng tiếng Anh, CO2/G20 bị coi là con số. Ở đợt kiểm 2 lĩnh vực, 11/12 cờ là số lấy từ chính câu hỏi ("năm 2026", "Luật … 2025").
- **Giải quyết:**
  - chuẩn hoá chữ số chỉ số dưới/trên;
  - bỏ chữ số dính sau chữ cái ở phía câu (vẫn giữ ở phía trích dẫn);
  - đọc được tên tháng tiếng Anh;
  - số có trong câu hỏi được tách thành **cờ nhẹ** `so_tu_cau_hoi`.

### D5. Nhận định không gắn được nhánh bị rơi khỏi báo cáo ✅
- **Giải quyết:** gom các nhận định này vào mục "Thông tin liên quan khác". `CitedStatement.sub_query_id` theo quy ước `""` chứ không phải `null`, và có validator đổi null thành `""`, vì run cũ chứa null làm `load_run` vỡ.

### D6. Giới hạn số nhận định mỗi mục lược đúng phần dưới ngưỡng ✅
- Đề cương §5.6 yêu cầu không loại bỏ âm thầm. Đã thêm phụ lục "Nhận định khác chưa đưa vào thân bài", kèm EEC và link nguồn (`NhanDinhLuoc`).

### D7. `glossary_terms_used` luôn rỗng ở chế độ per_section ✅
- Đã sửa để quét summary và từng câu sau khi chuyển báo cáo về dạng song ngữ. Lớp thuật ngữ chỉ chèn vào prompt những thuật ngữ có xuất hiện trong bằng chứng của mục đó.

---

## E. Phát hiện bất đồng giữa các nguồn

### E1. Một lượt gọi Gemini lỗi làm hỏng cả lần chạy ✅
- **Triệu chứng (run `683804b9`):** lỗi 429 ở bước 6 làm mất phần Claude đã trả khoảng $0,61.
- **Giải quyết:**
  - phát hiện bất đồng là bước phụ: lỗi ở đây thì vẫn viết báo cáo và gắn cờ `loi_kiem_bat_dong`; báo cáo và UI ghi rõ "chưa kiểm được", để phân biệt với "không có bất đồng";
  - `llm/retry.py` chờ đúng thời gian server yêu cầu (`Retry-After`, `retryDelay`), tối đa 120 giây.

### E2. Gemini hết hạn mức theo ngày, 18/35 câu thiếu bất đồng ✅
- **Nguyên nhân:** gói miễn phí `gemini-3.8-flash` chỉ cho 20 request mỗi ngày.
- **Giải quyết:**
  - `scripts/chay_lai_bat_dong.py` chạy bù bất đồng từ dữ liệu đã lưu (không tốn tiền Claude hay hạn mức Max), giữ bản cũ ở `*.json.truoc_bat_dong`; người dùng bật tính phí cho Gemini;
  - `llm/han_muc.py`: khi **bất kỳ** mô hình nào (Claude, Qwen, Gemini) hoặc Tavily hết hạn mức thì dừng cả đợt chạy (xem J6).

### E3. Bộ phát hiện bất đồng bỏ sót mâu thuẫn thật ✅ (chờ chạy lại)
- **Triệu chứng:** KT-04 (khởi công 12/2026 hay 12/2027) và KT-05 (áp dụng từ 01/01 hay 01/7/2026) ra 0 bất đồng. Trên cả 50 câu, chỉ có 11 cặp mâu thuẫn ở 4 câu.
- **Nguyên nhân (tầng chọn cặp):**
  - mỗi câu có 485–677 cặp ứng viên, gần như tất cả cùng điểm, rồi bị cắt còn 20 cặp **theo thứ tự id**, gần như ngẫu nhiên;
  - tín hiệu lệch số tắt khi hai đoạn cùng chứa năm "2026".
- **Giải quyết (10/11):**
  - cách chọn mới `ngu_nghia`: xếp theo cosine embedding, thêm tín hiệu mốc thời gian hiểu ngày/tháng/quý, tăng lên 60 cặp chia 3 lượt, và giới hạn số cặp mỗi bằng chứng;
  - cách cũ giữ lại làm `cach_chon: goc`;
  - kiểm offline: 5/6 câu có mâu thuẫn đã biết đưa được cặp đúng tới Gemini (cách cũ: 3/6);
  - còn cần chạy lại cho cả 50 câu bằng `chay_lai_bat_dong.py --tat-ca`. Các tham số **chưa hiệu chuẩn trên nhãn**.

---

## F. Mô hình, provider, chi phí

### F1. SDK anthropic 1.x không còn nhận tham số temperature ✅
- Lần chạy đầu trên `.venv` của người dùng vỡ ngay. Đã bỏ tham số này và thêm test.

### F2. Mô hình chấm điểm còn để chỗ giữ chỗ `REPLACE_ME` ✅
- Preflight **chặn** khi tên mô hình còn là chỗ giữ chỗ, vì lỗi này chỉ lộ ra ở bước chấm điểm, sau khi đã trả tiền cho mọi bước trước đó. Mô hình chấm điểm sau đó chuyển sang Gemini (`llm/gemini_client.py`).

### F3. `.env` cũ ép provider chấm điểm về openai ✅
- Dòng `VIRA_SCORING_LLM_PROVIDER=openai` trong `.env` ghi đè YAML. Đã sửa `.env.example` và hướng dẫn người dùng xoá dòng đó.

### F4. Client OpenAI gắn cứng `max_tokens = 4096` và không ghi `finish_reason` ⚠️
- Không sửa client cũ, theo yêu cầu giữ nguyên đường cũ. Qwen có client riêng (`llm/qwen_client.py`) với tắt suy nghĩ, bắt phản hồi bị cắt hoặc rỗng, và ghi `model_tra_ve`.

### F5. Qwen trả 403 `AccessDenied.Unpurchased`, rồi 401 ✅
- **Nguyên nhân:**
  - tài khoản Model Studio khi đó chỉ có quyền dùng mô hình nhập vai;
  - Token Plan dùng **khoá riêng (`sk-sp-`) và base URL riêng**, phải lấy đúng dòng có biểu tượng OpenAI trong console.
- **Giải quyết:** cấu hình hồ sơ mô hình có tên (`report_profiles`), chuyển được bằng `VIRA_REPORT_LLM`; mặc định vẫn là Claude.

### F6. Chi phí Claude cho TN4 quá cao ✅
- **Giải quyết:** tách vai trò mô hình riêng cho bước 3 (`extraction_chon`), để Qwen Max bóc tách và Claude viết báo cáo. Trên 3 lĩnh vực, tổ hợp này không kém toàn Claude về EEC mà chỉ tốn khoảng 1/3 tiền Claude. Đợt 50 câu: $0,226 mỗi câu.

### F7. `model_versions` ghi một mô hình cục bộ chưa từng chạy ✅
- Đã ghi `local_reader_llm: "khong_dung"`, và thêm `extraction_llm`, `prompt_boc_tach`, `so_khop_trich_dan` để không trộn nhầm các cấu hình khi phân tích.

### F8. `embedding.device: cuda` trên máy không có GPU ✅
- BGE-M3 vỡ với lỗi "Torch not compiled with CUDA". Lỗi chỉ lộ ra khi bước chọn nguồn bắt đầu gọi embedding. Config đã đổi sang `device: cpu`. Chưa có cơ chế tự lùi về CPU.

---

## G. Tìm kiếm, nguồn, snapshot

### G1. Phát lại snapshot không khớp ✅
- **Triệu chứng:** lần phát lại trước khi sửa chỉ trúng 5/22 truy vấn và lấy được 34/113 nguồn.
- **Nguyên nhân:** snapshot khoá theo truy vấn, mà bước 1 gọi mô hình thật nên kế hoạch thay đổi giữa các lần chạy.
- **Giải quyết:** `search/snapshot_ke_hoach.py` lưu cả kế hoạch lẫn truy vấn của từng vòng. `scripts/dung_ke_hoach_tu_run.py` dựng lại quỹ đạo cho các run ghi cũ. Sau khi sửa, phát lại khớp 12/12 truy vấn và 113/113 nguồn.

### G2. Nâng cấp lên toàn văn PDF tạo nguồn trùng ✅
- Đã đổi sang sửa `Source` tại chỗ thay vì thêm nguồn mới, vì thêm mới làm EEC đếm một công bố thành hai.
- `pdfium` đánh dấu chỗ ngắt dòng có gạch nối bằng U+FFFE; chuỗi này phải nối liền lại, nếu không trích dẫn in ra sẽ không tìm thấy trong bản gốc.

### G3. Thiếu `pypdfium2` (hoặc chạy bằng sai trình Python) ⚠️
- Pip báo gói đã cài nhưng preflight báo thiếu. Nguyên nhân là lệnh `python` trỏ tới một trình Python khác `.venv`. Cách xử lý: gọi thẳng `.\.venv\Scripts\python.exe` và cài gói bằng `python -m pip`. Trong mã, lỗi `ImportError` ở vòng nâng cấp PDF của bước 2 **vẫn chưa được bắt** (xem phần còn mở).

### G4. Robots.txt và giãn nhịp truy cập ✅
- `search/cong_truy_cap.py`: theo RFC 9309 (4xx thì cho phép, 5xx hoặc mất kết nối thì cấm), tôn trọng Crawl-delay, User-Agent ghi đúng tên agent, không giả trình duyệt.

---

## H. Lưu trữ, nhật ký gọi mô hình, cơ sở dữ liệu

### H1. Prompt và phản hồi thô không được lưu ở đâu ✅
- **Giải quyết:** `llm/nhat_ky.py` ghi `runs/<run_id>.llm.jsonl`, flush từng dòng. Móc ghi đặt ở **lớp cha của client**, vì `complete_json` parse bên trong client nên bọc từ ngoài sẽ mất phản hồi thô của lượt JSON hỏng. Có test kiểm tên trường bên ghi khớp với bên nạp DB.

### H2. Lần chạy vỡ giữa chừng mất trắng ✅
- Lần chạy vỡ được lưu vào `runs/do_dang/<run_id>.json` kèm `PipelineState.loi`. File này đủ để chẩn đoán cùng với `.llm.jsonl`.

### H3. Va chạm khoá chính giữa hai lần chạy ✅
- **Nguyên nhân:** id cục bộ (c1, e1, …) lặp lại giữa các lần chạy, trong khi test cũ chỉ nạp **cùng** một lần chạy hai lần nên không chạm tới lỗi này.
- **Giải quyết:** dùng khoá chính gộp `(run_id, id)` và thêm test hai lần chạy khác nhau. `create_all` không sửa bảng đã có, nên phải `DROP DATABASE` rồi tạo lại.

### H4. Script DB vỡ khi chạy thật dù test xanh ✅
- Ba lỗi: `.env` không đọc được làm script chết; `import init_db` chéo giữa hai script, vỡ khi `PYTHONSAFEPATH=1`; dòng in "utf8mb4" trên SQLite là sai sự thật.
- **Giải quyết:** chuyển `db/env.py::doc_env` vào package; khi không đọc được `.env` thì chỉ cảnh báo. **Bài học:** phải chạy thử script trên SQLite tạm trước khi bàn giao, vì test chỉ gọi hàm thư viện, không chạy script.

### H5. Các bẫy mất dữ liệu âm thầm của MySQL ✅
- `init_db.py` chặn khi `sql_mode` không có STRICT, charset không phải utf8mb4, hoặc `max_allowed_packet` quá nhỏ. Dùng `MEDIUMTEXT` cho toàn văn, `DATETIME(6)` quy về UTC không múi giờ. `chuan_hoa_url` cố ý giữ query string. `scripts/kiem_tra_db.py` kiểm khói trên máy chủ thật.

### H6. Đọc `.llm.jsonl` bằng `splitlines()` làm sót dòng ✅
- **Nguyên nhân:** `splitlines()` cắt cả ký tự U+2028 nằm trong nội dung trang web, nên một dòng JSON bị chặt đôi (PL-10).
- **Giải quyết:** đổi sang `split("\n")` ở script hàng loạt, script so sánh, bộ nạp DB và `dung_ke_hoach_tu_run.py`.

---

## I. API và giao diện

### I1. SSE mất các bước đã xong khi mở tab muộn ✅
- SSE phát lại các sự kiện đã lưu cho client mới kết nối rồi mới stream tiếp. Lỗi này chỉ lộ ra với dữ liệu giả lập, vì với API thật pipeline chạy chậm hơn người bấm.

### I2. UI đứng im hoặc hiện sai dữ liệu khi chạy dài ✅
- **Nguyên nhân:**
  - `theo_doi` cắt kết nối sau 300 giây không có sự kiện (bước 2 có lúc im lặng khoảng 210 giây);
  - không có heartbeat;
  - đổi sang lần chạy khác thì sự kiện của lần chạy cũ đè lên.
- **Giải quyết:** bỏ giới hạn 300 giây, gửi heartbeat `: ping` mỗi 15 giây, dùng ref `dangXem` và đóng luồng SSE cũ. Thêm "mức B": trạng thái lưu bền ở `runs/dang_chay/` và sao sang bảng `run` / `step_event` theo kiểu cố gắng, không bắt buộc (`api/trang_thai.py`); khởi động lại server thì lần chạy đang dở được đánh dấu "bị gián đoạn".

### I3. Lỗi kiểu TypeScript và lỗi hiển thị ✅
- `Nguon.publisher` là trường không có ở backend, khiến tên nguồn luôn rơi về hostname. Dùng `<a>` trong SVG thì tsc báo lỗi (đổi sang `<g onClick>`). Thẻ `<details>` nằm trong `<p>` là HTML sai. UI trước đây chưa bao giờ hiển thị phần tiếng Anh (nay có nút Song ngữ).
- Môi trường Node cho tsc nằm ở env conda `nodejs-ui`.

### I4. Cổng API và proxy Vite lệch nhau ⚠️
- Server mặc định chạy cổng 8000, còn Vite proxy tới 8002. Khi chạy UI dev phải khởi động server với `--port 8002`.

### I5. Bản đồ bằng chứng có nút chồng lên nhau ✅
- Bố cục mới: mô phỏng lực không ghim vào khung, co giãn cho vừa khung, rồi tách các nút còn chồng. Trên 3 run thật, không còn cặp nút nào chồng nhau, và bố cục vẫn tất định.

---

## J. Môi trường Windows, script, chạy hàng loạt

### J1. Console Windows crash khi in tiếng Việt ✅
- `cli._ensure_utf8_stdio()` ép stdout/stderr sang UTF-8.

### J2. `ModuleNotFoundError: vi_research_agent` ✅
- Package chưa được cài vào `.venv`. Cài một lần bằng `pip install -e .` ở gốc repo. Snapshot và đường dẫn `-o` tính theo thư mục đang đứng, nên phải chạy từ gốc repo.

### J3. Lỗi trong script PowerShell ✅
- Viết `"$h:"` thì PowerShell hiểu là biến theo ổ đĩa, phải viết `"${h}:"`.
- File `.ps1` dùng CRLF nên phép thay chuỗi không ăn; phải chuẩn hoá xuống dòng trước khi sửa. File lưu dạng UTF-8 có BOM.
- `powershell -File … -HoSo a,b` truyền vào **một chuỗi** chứ không phải mảng, nên script phải tự tách theo dấu phẩy.

### J4. Màn hình đứng im lâu trông giống bị treo ⚠️
- Có hai lúc màn hình đứng yên khá lâu: nạp `transformers` hoặc BGE-M3 mất 1–3 phút (Windows Defender quét file), và Gemini chờ đúng thời gian server yêu cầu. Một lần người dùng bấm Ctrl+C trong lúc nạp thư viện.

### J5. Chạy hàng loạt bị mất kết quả khi lỗi giữa chừng ✅
- **Yêu cầu:** câu nào chạy xong thì lưu ngay câu đó.
- **Giải quyết:** `scripts/chay_hang_loat.py`:
  - lưu run JSON, báo cáo `.md` và một dòng sổ `tien_do.jsonl` (fsync) ngay sau từng câu;
  - chạy lại cùng `--ten` thì bỏ qua những câu đã xong;
  - có trần chi phí Claude (`--tran-claude`), và Ctrl+C thì lưu phần dở dang.

### J6. Hết hạn mức ở bước phụ mà đợt chạy vẫn đi tiếp ✅
- **Giải quyết:** `llm/han_muc.py` nhận diện lỗi hết hạn mức hoặc hết tiền của Claude, Qwen, Gemini và Tavily.
  - Ở bước chính (bao gồm cả lúc viết lại truy vấn, trước đây âm thầm chuyển sang truy vấn dự phòng): dừng lần chạy, lưu phần dở dang.
  - Ở bước phụ (bất đồng): lần chạy vẫn xong nhưng mang cờ `het_han_muc`.
  - Script hàng loạt dừng cả đợt với mã thoát 3.

### J7. Biến môi trường còn sót làm sai cấu hình đợt chạy ⚠️
- Chạy đợt toàn Claude xong mà chưa xoá `VIRA_EXTRACTION_LLM` thì đợt sau cũng chạy toàn Claude. Phải chạy `--kiem-tra` để in bảng cấu hình trước mỗi đợt.

---

## K. Kiểm thử

### K1. Test chập chờn do fake embedding phụ thuộc `hash()` ✅
- Vector 2 chiều sinh từ `hash()` của Python đổi theo `PYTHONHASHSEED`, nên khoảng 14% số cặp có cosine ≥ 0,9. Đã đổi sang seed sha256 và vector 64 chiều. Từ đó bộ test luôn được chạy với hai seed (0 và 11).

### K2. Các lớp lỗi bộ test không bắt được
- Lỗi hợp đồng giữa prompt và mô hình (C1, C3, C4); lỗi hiển thị (I3); lỗi chỉ có khi chạy script thật (H4); lỗi chỉ có trên máy chủ thật (H5); lỗi chỉ có với API thật (D1, E2). Mỗi lớp cần một kiểu kiểm khác: chạy thử prompt, mock HTML, chạy script trên SQLite tạm, kiểm khói DB, và một lần chạy thật nhỏ.

### K3. Một lần lỗi không tái hiện được (10/11) ⏳
- Trong 12 lần chạy bộ test 500 test, có 1 lần lỗi (seed 0); 11 lần sau đều xanh, và chưa ghi được tên test. Nghi là một test có yếu tố thời gian ở phần API.

---

## L. Vấn đề còn mở

| # | Vấn đề | Ghi chú |
|---|---|---|
| L1 | Ngưỡng θ, τ, `nguong_bao_hoa`, `cos_toi_thieu` chưa hiệu chuẩn | Cần nhãn D0–D4 (TN2), chọn trên tập dev |
| L2 | IR gián đoạn tại ngưỡng tương đồng (A7) | Quyết trước khi chạy số liệu chính thức |
| L3 | noisy-OR hay max (A6) | Cần nhãn và ý kiến giảng viên |
| L4 | Chạy lại bất đồng cho cả 50 câu bằng `cach_chon: ngu_nghia` | `chay_lai_bat_dong.py --ten ghi50 --tat-ca` (147 lượt Gemini) |
| L5 | ✅ 11/11: lỗi tải toàn văn (kể cả thiếu `pypdfium2`) chỉ bỏ qua nguồn đó, giữ tóm tắt, ghi `TruyVanDaPhat.loi` | `tests/test_buoc2_loi.py` |
| L6 | ✅ 11/11: lỗi lẻ của Tavily → truy vấn trả 0 nguồn (`so_truy_van_loi`); hết hạn mức vẫn ném lên để dừng đợt; nếu mọi truy vấn đều lỗi thì bước 2 báo lỗi | Một lỗi tìm kiếm làm vỡ lần chạy; chuỗi lỗi Tavily trong `han_muc.py` chưa được đối chiếu với lỗi thật |
| L7 | ✅ 11/11: `report.tieu_de_muc: dien_dat_lai`, thêm một lượt gọi diễn đạt lại (không thấy bằng chứng, tiêu đề mang số lạ thì bỏ) | Đề xuất cho bước 1 sinh thêm tiêu đề hiển thị |
| L8 | ⏳ 11/11: đã có bản nháp top 300 domain (`data/phan_loai_domain/`), chờ người dùng duyệt rồi chạy `ap_phan_loai_domain.py --ghi` | Phán xử phương pháp của người làm luận văn |
| L9 | Truy vấn con tiếng Anh cho chủ đề chính sách Việt Nam hầu như không tìm được nguồn | Thấy rõ ở mục "Chưa trả lời được" của đợt ghi50 |
| L10 | 82 câu lệch số liệu thật trong đợt ghi50 chưa kiểm tay | Cần ước lượng tỷ lệ báo nhầm |
| L11 | Chạy tiếp từ bước dở ("mức C") | Người dùng để sau |
| L12 | Client OpenAI cũ còn `max_tokens = 4096` (F4) | Không dùng trong cấu hình hiện tại |
| L13 | Không tự lùi về CPU khi không có CUDA (F8) | Config đang đặt `cpu` |
| L14 | Lỗi test không tái hiện được (K3) | Theo dõi |

---

## M. Bài học chung

1. **Lỗi nguy hiểm nhất là lỗi không báo lỗi.** Prompt bỏ sót tài liệu, nhận định bị bỏ rơi, JSON hỏng hay bước phụ hết hạn mức đều không làm chương trình dừng. Chúng chỉ làm số liệu kém đi và dễ bị đọc nhầm thành kết luận về phương pháp. Vì vậy nhánh "bỏ qua rồi đi tiếp" nào cũng phải để lại số đếm, và cờ "chưa kiểm" phải khác "không có".
2. **Test xanh không đủ.** Mỗi lớp lỗi ở K2 cần đúng loại kiểm của nó. Lần chạy thật đầu tiên bao giờ cũng lộ ra lỗi mà dữ liệu giả lập không lộ.
3. **Đọc log trước khi sửa.** Với hầu hết các lần chạy hỏng, `runs/<id>.llm.jsonl` cùng `runs/do_dang/<id>.json` đủ để tìm ra nguyên nhân mà không cần chạy lại. Ví dụ: báo cáo rỗng là do thứ tự nguồn chứ không phải prompt; thiếu bất đồng là do tầng chọn cặp chứ không phải Gemini.
4. **Thay đổi mô hình hoặc prompt phải làm thành tuỳ chọn chuyển qua lại** (`report_chon`, `extraction_chon`, `prompt_boc_tach`, `cach_chon`) và được ghi vào `model_versions`. Nhờ vậy mọi lần chạy cũ vẫn so sánh được, và không trộn nhầm cấu hình trong Chương 4.
5. **So sánh cấu hình phải dùng phát lại snapshot** trên cùng bộ nguồn. Câu hỏi gõ tuỳ ý trên UI không dùng làm số liệu thực nghiệm.
6. **Không sửa mã khi người dùng đang có lần chạy dài**, và không chạy phân tích nặng song song (máy chỉ còn khoảng 1 GB RAM trống khi BGE-M3 đang được nạp).

---

## N. Sửa sau đánh giá output đợt ghi50 (10/11/2026)

Nguồn: `DANH_GIA_GHI50_BAT_DONG.md`. Mọi thay đổi đều có tuỳ chọn quay về hành vi cũ.

### N1. Nguồn mạng xã hội được dẫn như nguồn tin cậy ✅
- **Triệu chứng:** facebook.com là domain được dẫn nhiều nhất (224 lượt); 16,6% câu báo cáo dẫn mạng xã hội; nguồn chỉ là đoạn trích ~145 ký tự; 27% nhận định ≥ 2 nguồn dựa một phần vào mạng xã hội.
- **Quyết định của người làm luận văn:** mạng xã hội không phải nguồn uy tín.
- **Giải quyết:** `search/loai_nguon.py`, `search.nguon_mxh: loai_bo | danh_dau | giu_nguyen` (mặc định `loai_bo`, env `VIRA_NGUON_MXH`). `loai_bo` không đọc nguồn đó; `danh_dau` đọc nhưng gắn nhãn "⚠ mạng xã hội — không phải nguồn uy tín" và không tính vào EEC/IR. Nhãn này được ưu tiên hơn `domain_categories`.

### N2. Chỉ 9% nguồn có ngày đăng ✅
- **Giải quyết:** `search/ngay_dang.py` lấy ngày do nguồn tự khai: trường ngày của API, ngày trong URL, tiền tố "Nov 17, 2025 —" của đoạn trích, nhãn "Ngày đăng:". Cố ý **không** dùng ngày trên banner đầu trang (vneconomy hiện ngày hôm nay) và ngày trong thân bài (thường là ngày của sự kiện). Tỷ lệ nguồn có ngày tăng từ 9% lên 26%.

### N3. Khoảng 2/3 cặp "mâu thuẫn" thực ra là thông tin đã cập nhật, chênh do làm tròn, hoặc khác phạm vi ✅
- **Giải quyết:**
  - `conflict_detection.prompt_phan_xu: co_ngay` gửi kèm ngày đăng của mỗi bên và thêm loại `cap_nhat`, có ghi bên nào mới hơn (`ben_moi_hon`);
  - báo cáo và UI tách thành mục riêng "Thông tin đã thay đổi theo thời gian";
  - `loc_lam_tron` bỏ các cặp chỉ lệch do làm tròn (8,18% và 8,2%);
  - `gop_trung` gộp các cặp cùng cặp nhận định và cùng loại.

### N4. 47/82 câu lệch số liệu lấy số từ tiêu đề nguồn ✅
- **Nguyên nhân:** tiêu đề nguồn được in cạnh trích dẫn trong ngữ cảnh viết mục, nên Claude chép số hiệu văn bản từ tiêu đề sang câu.
- **Giải quyết:** `report.so_tieu_de_la_co_nhe` biến các số này thành cờ nhẹ `so_tu_tieu_de`. `report.an_nhan_dinh_co_so_la` giấu phần chữ nhận định chứa số không có trong trích dẫn, câu hỏi hay tiêu đề (334/5.343 nhận định), để Claude chỉ thấy trích dẫn.
- Đã sửa thêm lỗi tách "7,8" thành "7, 8" trong bộ kiểm.

### N5. Áp chính sách mới lên 50 lần chạy đã lưu ✅
- `scripts/ap_dung_lai.py` chạy offline: điền ngày, áp chính sách mạng xã hội, dựng lại đồ thị và EEC, lập lại hồ sơ nguồn, chấm lại câu lệch số, xuất lại báo cáo. Tuỳ chọn `--viet-lai` viết lại bước 6 bằng Claude. Bản gốc giữ ở `*.json.truoc_ap_dung_lai`; script chạy lại cho cùng kết quả.
- Đo trên bản sao 50 lần chạy: câu dẫn mạng xã hội 296 → 0; EEC ≥ 3 từ 136 xuống 101; bất đồng 130 → 94; câu lệch số nặng 82 → 43, cộng 45 cờ nhẹ do số lấy từ tiêu đề. **Giới hạn:** suất đọc mà nguồn mạng xã hội đã chiếm không được bù bằng nguồn khác; muốn bù phải phát lại toàn bộ.
- `chay_lai_bat_dong.py` điền ngày đăng trước khi phân xử, lưu kết quả của mọi phiên bản trước vào `state.bat_dong_cac_phien_ban`, và nhãn phiên bản có thêm cấu hình prompt.

### N6. Khoảng một nửa số cặp "không thống nhất" là khác phạm vi ✅ (11/11/2026)
- **Triệu chứng:** vòng 3 có 73 cặp được in là mâu thuẫn, nhưng chỉ khoảng 30% là mâu thuẫn thật. Khoảng 45–50% thực ra là khác phạm vi: hai phiên bản PhoGPT, công suất thiết kế so với công suất hiện đạt, mục tiêu so với dự báo, hai văn bản khác nhau.
- **Nguyên nhân:** lượt phân xử (Gemini Flash) thấy hai con số khác nhau về cùng một chủ đề là kết luận mâu thuẫn.
- **Giải quyết:** thêm `evidence/conflict.py::kiem_pham_vi`, một lượt hỏi riêng: hai bên có cùng đối tượng, cùng đại lượng, cùng thời kỳ không. Lượt này chỉ chạy trên các cặp đã bị gọi là mâu thuẫn.
  - Kết luận `khac_pham_vi` hoặc `chi_tiet` thì cặp bị bỏ khỏi báo cáo, nhưng vẫn giữ ở `state.bat_dong_bi_loai`.
  - Kết luận `cap_nhat` thì cặp chuyển sang mục "Thông tin đã thay đổi theo thời gian".
  - Lượt kiểm bị lỗi thì giữ nguyên cặp và đánh dấu `chua_kiem`.
- **Cấu hình:** `conflict_detection.kiem_pham_vi` và `kiem_pham_vi_llm` (report/extraction/scoring, mặc định report).
- **Thử trên 73 cặp với claude-sonnet-5:**
  - Bản prompt "không chắc thì bỏ": giữ 11 cặp, bỏ sót 13/21 mâu thuẫn thật.
  - Bản chọn: giữ 23 cặp, khoảng 87% đúng, bỏ sót 4/21.
- **Chạy cho các lần chạy đã lưu:** `chay_lai_bat_dong.py --chi-kiem-pham-vi`, không phân xử lại.
- **Giới hạn:** thân bài báo cáo đã viết vẫn có thể nhắc tới các bất đồng bị bỏ, vì danh sách bất đồng được đưa vào prompt lúc viết mục.

### N7. Một chủ đề bất đồng bị in thành nhiều mục ✅ (11/11/2026)
- **Triệu chứng:** sau khi kiểm phạm vi, KT-05 có 6 mục mà 4 mục cùng nói về ngày hiệu lực thuế TNCN; PL-03 có 3 mục cùng nói về mức phạt. Bước `gop_trung` chỉ gộp các cặp có cùng cặp nhận định.
- **Giải quyết:** thêm `gan_nhom_chu_de`, gán trường `EvidenceConflict.nhom` và không gọi mô hình. Hai cặp vào cùng nhóm khi có chung một trích dẫn và hai bên giống nhau (cosine ≥ 0,80), hoặc khi gần như trùng hẳn (≥ 0,95). Markdown, giao diện và prompt viết mục đều in mỗi nhóm thành một mục, mỗi trích dẫn in một lần. Bật bằng `conflict_detection.gop_chu_de`.
- **Kết quả trên ghi50:** 74 mục còn 60. Đọc tay cả 11 nhóm, nhóm nào cũng đúng một chủ đề; dự báo của ADB không bị gộp với của WB hay IMF.
- **Giới hạn:** các cặp cùng chủ đề nhưng không có trích dẫn chung vẫn in riêng. Ví dụ KT-05 còn 3 mục "mốc thời gian".

### N8. `ap_dung_lai.py` làm mất `bat_dong_bi_loai` ✅
- **Nguyên nhân:** script dựng lại state từ bản `.truoc_ap_dung_lai`, nhưng chỉ chép `conflicts` từ bản hiện hành sang, bỏ sót danh sách cặp bị loại.
- **Giải quyết:** chép thêm trường này, kèm một `assert` và một test.

### N9. Nhãn người cho bất đồng ⏳
- `data/nhan/bat_dong_ghi50_phieu.csv` là phiếu gán mù 112 cặp; khoá đáp án nằm riêng trong `..._khoa.csv`. Hướng dẫn ở `docs/HUONG_DAN_GAN_NHAN_BAT_DONG.md`, script chấm là `scripts/cham_nhan_bat_dong.py` (tính κ, precision và tỷ lệ bỏ sót).
- Hai cặp đã biết bị bỏ sót, cố ý **không** chỉnh prompt cho riêng chúng để tránh khớp quá mức với dữ liệu: tuyến đường sắt đi qua 15 hay 20 tỉnh, và Viettel có 14 hay 13 trung tâm dữ liệu.

### N10. Sửa sau đánh giá phat_lai50 ✅ (13/11/2026)
- **Dòng độ tin cậy** (`report.cau_do_tin_cay: ro_rang`; `cu` = bản cũ): ghi rõ "câu trên trích k" khi câu chỉ trích một phần nguồn của nhận định (535/2.699 câu trên hai đợt). Chỉ nói "cùng dẫn về một nguồn gốc" khi EEC < 1,5; còn lại ghi "các nguồn có liên hệ với nhau". Không còn câu nào tự mâu thuẫn (trước đây 9 câu trên 31). Giao diện dùng cùng quy ước.
- **Gộp chủ đề nới lỏng** (`conflict_detection.gop_chu_de_chung_trich_dan`): gộp thêm hai cặp cùng loại có chung một trích dẫn. phat_lai50: 43 → 36 mục "không thống nhất"; giu_rieng25 giữ nguyên 12.
- **Tiêu đề mục**: thử lại một lần khi phản hồi rỗng; hết hạn mức thì ném lỗi lên. Lấp run thiếu bằng `ap_dung_lai.py --bu-tieu-de` (phat_lai50: chỉ GD-01).
- Áp thử trên bản sao của 75 run: số câu, số bằng chứng và số câu lệch số liệu không đổi.
- **Chưa sửa:** khoảng 1/4 số cặp "không thống nhất" thật ra là thông tin đã cập nhật (dự báo IMF theo kỳ, Section 122 so với thuế đối ứng, ngưỡng 500 triệu lên 1 tỷ) hoặc là hai sự kiện khác nhau (FTSE 10/2025 và 3/2026). Muốn sửa phải đổi prompt kiểm phạm vi và gọi lại mô hình; ghi thành giới hạn.

### N11. Chờ nhãn: chấm Excel, TN4 offline, L2, L10 ✅ (13/11/2026)
- Chi tiết trong `docs/VIEC_DA_LAM_CHO_NHAN.md`. Script chấm đọc `gan_nhan_phat_lai50.xlsx`; thêm B0′, MCC, F1 lớp độc lập, chọn tham số theo MCC.
- TN4 mô phỏng offline (`danh_gia/tn4_mo_phong.py`, `scripts/tn4_mo_phong.py`); `workflow_limits.ghi_du_vong_khi_phat_lai` (env `VIRA_GHI_DU_VONG_KHI_PHAT_LAI`). 8 câu phat_lai50 dừng ở vòng 2 chưa chạy bù.
- L2: `evidence_merging.trong_so_nhung: cosine_tho | co_gian`, mặc định cũ; chọn cùng θ.
- L10: 27 cờ — 6 báo nhầm, 10 thêm ngữ cảnh, 9 không căn cứ (chủ yếu câu thuật lại bất đồng), 2 không rõ. Bộ kiểm số nhận số viết bằng chữ tiếng Anh.
- Client Claude/Gemini ghi `model_tra_ve`.

### N12. Bảng thuật ngữ lĩnh vực có mục sai nghĩa ✅ (14/11/2026)
- Phát hiện khi đo nhất quán song ngữ (mục 6.9): khoảng 1/4 số lần bản Anh không dùng từ của bảng là do bảng chọn sai nghĩa; 3 mục dịch sai hẳn (Giảm phát = Inflation, Luật hình sự = Civil law, Tòa dân sự = Criminal court).
- Sửa: `data/glossary/thuat_ngu_linh_vuc_v2.json` (bản v1 giữ nguyên; mỗi mục đổi có `sua_v2` lưu giá trị cũ) + cách khớp `report.glossary_khop: v2` (cụm dài nhất; Điều/Điểm/Khoản chỉ khi có số hiệu). Mặc định pydantic vẫn là cũ; `config/default.yaml` bật v2. `tests/test_glossary_v2.py`.

### N13. 14,7% bằng chứng trong báo cáo vẫn mất chữ â ✅ (14/11/2026)
- phat_lai50: 442 nguồn có bằng chứng bị mất â; tải lại sửa được 275, còn 167 (xaydungchinhsach.chinhphu.vn, luatvietnam.vn, vnexpress.net…); 476/3.230 bằng chứng được trích hiển thị chữ lỗi.
- Nguyên nhân (đối chiếu snapshot): 94 trang chưa từng được tải nên phát lại không có; 36 trang trả rỗng; 37 trang trả trang khác (không qua `cung_bai`). Tải lại không thể sửa hết.
- Sửa: `preprocessing/khoi_phuc_a.py` khôi phục â trên văn bản (từ đơn + cặp từ, chỉ cấu trúc phụ âm + â + phụ âm cuối; bỏ viết tắt ≤3 chữ hoa và token trong URL). Mô hình `data/khoi_phuc_a/mo_hinh.json.gz`. Giữ riêng 144 văn bản: đúng 94,5% từ có â, chèn nhầm 19/300.807; 275 cặp thật: recall 98,5%, precision 99,95%. `search.khoi_phuc_mat_ky_tu` (pydantic false, YAML true); `ap_dung_lai.py` áp offline cho nguồn + trích dẫn (giữ nguyên văn 12.414/12.414). phat_lai50: 476 → 1 bằng chứng trong báo cáo từ nguồn lỗi.
- Giới hạn: từ hai nghĩa đều hợp lệ (khu/khâu, ty/Tây, my/mây) và chữ hoa ≤3 ký tự (NGN) không khôi phục.

### N14. Cửa sổ bóc tách bị menu/liên kết chiếm chỗ ✅ (15/11/2026)
- Phát hiện từ TN1: bước 3 cắt 12.000 ký tự đầu; ~59% ký tự văn bản API là dòng liên kết ngoài bài → cửa sổ chỉ chứa 65,1% số câu mà bản tải lại đưa vào được.
- Sửa: `preprocessing/loc_phan_thua.py` bỏ TRỌN dòng (gần như toàn liên kết, `data:image`, dòng lặp, mục danh sách < 6 từ không số); giữ dòng bảng, văn xuôi, mục có số. `preprocessing.loc_phan_thua` (pydantic false, YAML true); `extract_evidence(loc_phan_thua=)`. Kiểm nguyên văn vẫn trên toàn `raw_text`.
- Đo offline: độ phủ 65,1% → 76,4% (trần 87,2%); giữ 99,5% trích dẫn phat_lai50 (mất ~0,5%: tiêu đề/chú thích nằm trong liên kết). Bản nháp đầu làm vỡ trích dẫn nhiều dòng (cắt khoảng trắng cuối dòng, bỏ dòng trống) và xoá mục danh sách có số — đã sửa trước khi cài.
- Đo trên bóc tách (TN1, 284 nguồn, 15/11/2026): bằng chứng/nguồn 7,38 → 8,05 (+0,67 [+0,39; +0,98]), lấp ~54% khoảng cách tới tải lại; tỷ lệ trích dẫn bị loại không đổi. GIỮ bật. Chi phí 1,16M token vào + 0,34M ra (≈ $4,4).
- Phiếu gán nhãn mù bản 1 tạo với DataValidation showErrorMessage=False → Excel nhận mọi giá trị; người 1 điền nhầm thang bất đồng vào trang TN2, người 2 gõ 'pham_vi', 'cap_nhap'. Bản 2 người 1 (`gan_nhan_mu_nguoi1_ban2.xlsx`) bật chặn.

### N15. Nhãn người: gợi ý bị chép, gán lại mù, khoá cấu hình ✅ (15/11/2026)
- Lượt gán đầu: người 1 trùng gợi ý mô hình 98,8% (TN2), bất đồng cả hai người 98,6% → chỉ dùng cho dev TN2. Gán lại mù (xoá cột gợi ý, chặn giá trị ngoài danh sách; bản 1 quên `showErrorMessage` nên phải làm bản 2 cho người 1). Hai người lệch nhiều: TN2 κ nhị phân 0,07 (59 cặp), bất đồng κ 0,21; thống nhất 18 + 50 cặp vênh → `data/nhan/nhan_chot.json`.
- TN2 test (86% phụ thuộc): B5 F1 0,92 = B0′, MCC −0,03 → không hiệu chỉnh θ (khoá 0,5; 0,90/0,70; cosine_tho; max). EEC mức nhận định (33 nhận định test): MAE 0,42 vs số nguồn thô 0,79 (−0,37 [−0,62; −0,12]), ngang Vendi.
- Bất đồng (139 cặp): có ích 46% phần in; bị loại 45,5% vs giữ 46,3% → `conflict_detection.kiem_pham_vi: false`; mục 'đã thay đổi' chỉ 1/44 là cập nhật → `report.tach_muc_cap_nhat: false` (BilingualReport.tach_muc_cap_nhat, markdown + UI). Cả hai là tuỳ chọn, mặc định pydantic = cũ.
- Đợt chốt: `scripts/chay_giu_rieng_chot.ps1` (giu_rieng25_chot, snapshot giu_rieng, trần Claude $10).

### N16. Đợt chốt giu_rieng25_chot + đối chiếu chấm dịch ✅ (15/11/2026)
- giu_rieng25_chot: 25/25 (1 lần dừng tay CS-T01 chạy lại), Claude $4,81, 5,8 giờ, 0 truy vấn thiếu snapshot/lỗi, 0 nguồn MXH, cấu hình khoá đúng. 9/25 dừng ở vòng 2.
- So với dev (cùng hàm, tong_hop_*_v2.csv): EEC TB 1,39 vs 1,41; đơn nguồn 56,8% vs 56,5%; nguồn không độc lập 46,8% vs 40,0%; nhánh chưa trả lời 0,64 vs 0,42; câu lệch số 8/827 (2 câu bất đồng) vs 11/1.837.
- TN4 trên giu_rieng25 (ghi đủ 3 vòng): bão hoà EEC −0,0026 [−0,0111; 0,0055], nhánh đủ nguồn +0,0038 [−0,0029; 0,0102] → tái lập kết luận dev.
- Chấm dịch: đúng nghĩa κw 0,65 (60 ngẫu nhiên 0,45); mô hình dễ dãi, sót lỗi ở tóm tắt (bản Anh thêm chi tiết); tự nhiên κw 0,17.

### N17. Sửa sau bản rà soát đóng góp ✅ (15/11/2026)
- **Baseline hằng số (nặng nhất).** Mục 6.4.1 trước đây chỉ so EEC với số nguồn thô và Vendi. Thêm hằng "luôn 1,0": MAE 0,21 [0,09; 0,36], thấp hơn EEC 0,42 và Vendi 0,41 — vì nhãn người cho EEC = 1,0 ở 26/33 nhận định test. Kết luận đổi thành H2 không được ủng hộ ở cả mức cặp lẫn mức nhận định. Bảng 6.6 mới (các bảng 6.6–6.15 cũ dời thành 6.7–6.16); tóm tắt, 7.1, 7.2 sửa theo.
- **"Chặn trên".** Mục 4.1 và 7.2 gọi EEC là chặn trên mà chưa đo cạnh báo nhầm. Precision của bộ phát hiện trên 180 cặp test là 0,855 ≈ tỷ lệ nền 0,856 (14,5% cạnh sai), nên bỏ cách gọi này, chỉ nêu là kỳ vọng kèm điều kiện.
- **Đóng góp.** Chương 1 viết lại thành 4 dòng dựa trên bằng chứng: hệ thống + hạ tầng tái lập; đặc tả vấn đề bằng nhãn người (85,6% cặp phụ thuộc, 78,8% nhận định hai nguồn thực chất một nguồn); EEC hình thức hoá + đánh giá trung thực; bộ dữ liệu. Dùng EEC làm tín hiệu điều khiển hạ xuống "đã cài đặt và đo, không tính là đóng góp đã chứng minh".
- **Phụ lục B thêm 4 hàng chưa khai:** H4 đổi chỉ số đo, chỉ số quyết định RQ1, các tầng chỉ số không chạy (tầng 3, AIS/ALCE, ECE), và phương án dự phòng κ < 0,5 (gộp D1+D2, gán lại) chưa thực hiện.
- **Nhất quán:** Bảng 6.4 ghi rõ 0,7/0,6 là giá trị lưới chọn trên dev còn cấu hình khoá là 0,90/0,70; 7,1% → 6,9% ở mục 4.7; "khoảng 50%" ở 3.1 viết lại kèm mẫu số; hàng "Bất đồng" của Bảng 6.16 không còn ghi lượt kiểm phạm vi là đã xử lý; câu "kiểm chứng bằng mô phỏng" ở 4.4 thay bằng các tiên đề biên có test đơn vị.
- **Tài liệu tham khảo:** 6 mục thiếu thông tin đã bổ sung đầy đủ (BrowseComp arXiv:2504.12516; BrowseComp-ZH arXiv:2504.19314; SemEval-2022 Task 8; DeepResearch Bench; RARE arXiv:2604.19047; Vendi-RAG arXiv:2502.11228) và thêm trích dẫn trong bài cho 3 mục chưa được dẫn. 28/28 mục đều được trích, không mục nào còn dấu chờ.

### N18. Lỗi khớp cạnh theo URL toàn cục ✅ (19/11/2026)
- `scripts/do_tin_hieu_provenance.py::nap_van_ban` khoá cạnh theo **cặp URL** trên một từ điển dùng chung cho mọi câu hỏi. Hai câu hỏi khác nhau có thể cùng thu được đúng hai URL đó, nên một cạnh của câu A bị gán cho cặp của câu B.
- Hậu quả: `co_canh` dư 1 cặp trên tập test (32f98df38ad1, nhóm cùng chủ đề, vi–vi) → độ nhạy của hệ thống hiện tại báo 0,617 thay vì 0,610; tỷ lệ bắt được nhóm “cùng chủ đề” báo 1/12 thay vì 0/12.
- Sửa: khoá theo (câu hỏi, cặp URL). Script mới `scripts/tn2_do_phu.py` khớp theo **id nguồn trong phạm vi từng lần chạy** — cách đúng, vì `edge.source_a/b` là id bằng chứng, phải tra qua `evidence.source_id`.
- Bài học: mọi phép khớp cặp phải mang theo phạm vi (lần chạy hoặc câu hỏi); URL là khoá toàn cục nên không đủ.

### N19. Số liệu cũ sót lại ở chương 7 ✅ (21/11/2026)
- Khi sửa mục 6.3.2 (nguyên nhân tải lại hỏng) và mục 6.3.1 (độ nhạy 0,617 → 0,610), tôi chỉ sửa ở chương 6; **mục 7.3 vẫn giữ số cũ** (0,62; “25 trang chặn truy cập tự động”). Người dùng phát hiện khi đọc lại.
- Bài học: mỗi lần đổi một con số, phải tìm con số đó trên **toàn bộ** các tệp `seg_*.py` và `thesis_front.py`, không chỉ ở mục đang sửa. Tóm tắt chương, chương 1 và chương 7 là ba chỗ hay sót nhất.
- Cũng trong lượt này: khoảng κ ghi −0,12 vì chỉ lấy giá trị thấp nhất trong **một** cặp so sánh, bỏ sót cặp (mô hình ngoài × người 1) = −0,168. Khi báo một khoảng, phải tính trên **mọi** cặp đã có.

### N20. Chưa làm
- Không ghi được `addopts = "-rf"` vào `pyproject.toml` vì tệp bị sandbox bảo vệ. Cần thêm tay để test chập chờn (K3) in tên khi lỗi.
