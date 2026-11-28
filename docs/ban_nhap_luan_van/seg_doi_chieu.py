H(1, "Phụ lục B. Đối chiếu đề cương và hệ thống")
P("Trong quá trình cài đặt và chạy thử, một số lựa chọn đã khác với đề cương. Bản nháp mô tả đúng những gì hệ thống đang làm; "
  "bảng dưới tóm tắt các điểm khác so với đề cương.")
T(["Hạng mục", "Đề cương (17/08/2026)", "Hệ thống hiện tại (luận văn)", "Lý do"], [
    ["Công thức EEC chính", "Kish toàn cục: EEC = N / (1 + (N−1)·ρ̄), ρ̄ lấy trên mọi cặp nguồn",
     "Kish **theo cụm**: EEC = Σ_c n_c / (1 + (n_c−1)·w̄_c) trên các cụm (thành phần liên thông sau ngưỡng θ); dạng toàn cục giữ làm thí nghiệm cắt bỏ",
     "Dạng toàn cục cho EEC thấp hơn cả số cụm độc lập khi kích thước cụm lệch nhau (ví dụ 10 bản đăng lại + 3 nguồn độc lập → EEC ≈ 1,64 dù có 4 nguồn gốc). Đây đúng là kịch bản tin tức tiếng Việt (mục 4.4)"],
    ["Đánh giá EIR", "RQ3 hỏi \"EEC và EIR có phân biệt kết luận đúng và sai tốt hơn số nguồn thô không?\"",
     "EIR được định nghĩa (mục 4.5), tính và hiển thị (Bảng 6.2, Bảng 6.19) nhưng **không có thí nghiệm riêng**; mọi phép đo của TN2 và TN3 thực hiện trên EEC",
     "EIR = EEC/N nên sai số của nó là sai số của EEC, đã đo ở mục 6.4.1; một thí nghiệm riêng cần thêm nhãn cho nhận định nhiều nguồn mà ngân sách gán nhãn không đủ. Câu hỏi nghiên cứu giữ nguyên văn như đề cương; sai khác ghi ở đây"],
    ["Tín hiệu phụ thuộc", "4 tín hiệu σ_dup, σ_sem, σ_cite, σ_prov",
     "6 tín hiệu: trùng gần cùng ngôn ngữ, đăng lại, trích dẫn có ghi nguồn, siêu dữ liệu trích dẫn học thuật, tương đương xuyên ngữ, cùng nguồn gốc", "Tách σ_cite thành hai (văn bản / siêu dữ liệu OpenAlex) và σ_dup thành hai (nhúng / so câu) để thí nghiệm cắt bỏ đo riêng từng cái"],
    ["Cách kết hợp tín hiệu", "noisy-OR với hệ số α_k hiệu chuẩn", "**max** (mặc định); noisy-OR có sẵn làm tuỳ chọn cấu hình để so sánh", "max dễ diễn giải và không cần α_k; lựa chọn cuối: giữ max, hiệu chỉnh trên tập dev TN2 không có tín hiệu để chọn α_k"],
    ["Trọng số tín hiệu ngữ nghĩa", "σ̃_sem = clip((σ−τ)/(1−τ), 0, 1)", "Cosine thô (mặc định); dạng co giãn (σ−τ)/(1−τ) có sẵn làm tuỳ chọn", "Chọn cùng θ trên tập dev (mục 6.4.2)"],
    ["Điều kiện dừng", "Dừng khi mọi nhận định trọng yếu đạt EEC ≥ k", "Dừng khi **độ phủ EEC bão hoà** (tăng < 0,05 sau một vòng) hoặc hết trần 3 vòng; tiêu chí 'mọi nhận định đạt k' vẫn có làm tuỳ chọn. Mô phỏng TN4 cho thấy tiêu chí bão hoà không tốt hơn dừng ngẫu nhiên (mục 6.6)",
     "Trên dữ liệu thật gần như không câu nào có mọi nhận định đạt EEC ≥ 3, nên tiêu chí cũ suy biến thành 'chạy hết trần'"],
    ["Mô hình ngôn ngữ", "API cho lập kế hoạch/suy luận; mô hình nhỏ cục bộ cho đọc và tóm tắt; GPU 24–48 GB", "**Toàn bộ qua API**: Claude Sonnet 5 (lập kế hoạch, viết báo cáo), Qwen3.8-Max (bóc tách), Gemini 3.8 Flash (chấm, phân xử bất đồng). Chỉ BGE-M3 chạy cục bộ trên CPU", "Không có máy GPU; chi phí API đo được ≈ $0,21 Claude/câu hỏi là chấp nhận được (mục 6.1)"],
    ["Lĩnh vực", "3 lĩnh vực", "5 lĩnh vực: thêm Giáo dục và Khoa học máy tính", "Tăng đa dạng kiểu phụ thuộc"],
    ["Tập truy vấn", "90–120 truy vấn", "50 câu phát triển (5 × 10) + 25 câu giữ riêng (5 × 5)", "Ngân sách thời gian và API"],
    ["Tập cặp có nhãn", "~800 cặp, ≥ 250 cặp Việt–Anh", "400 cặp (250 Việt–Anh) + 139 cặp bất đồng", "Ngân sách gán nhãn"],
    ["Số lần chạy lặp", "3 lần / cấu hình", "1 lần; TN4 mô phỏng offline trên lần chạy đủ vòng", "Mô phỏng offline thay cho ~375 lần chạy lại"],
    ["Giả thuyết H4", "Điều kiện dừng theo EEC cho **độ chính xác trích dẫn và độ bao phủ bằng chứng** cao hơn dừng theo số vòng cố định, ở cùng ngân sách", "Đo bằng **độ phủ EEC và số truy vấn**; độ chính xác trích dẫn không đo theo từng điều kiện dừng", "TN4 mô phỏng offline trên lần chạy đủ vòng, không viết lại báo cáo cho từng điều kiện nên không có độ chính xác trích dẫn riêng (mục 6.6.1)"],
    ["Chỉ số quyết định RQ1", "Recall@k, α-nDCG@10 khi so cấu hình thiết kế tiếng Việt với cấu hình kiểu tiếng Anh", "Số bằng chứng giữ lại và tỷ lệ trích dẫn bị loại, trên cùng một nguồn với bốn phiên bản văn bản; trục tách từ bỏ hẳn", "Không có nhãn liên quan ở mức tài liệu để tính Recall@k; token tách từ không được bước nào đọc lại (mục 3.1)"],
    ["Bộ chỉ số năm tầng", "Đủ năm tầng", "Tầng 3 (Recall@k, α-nDCG@10, Subtopic Recall) **không chạy**; tầng 4 thiếu citation precision/recall kiểu AIS/ALCE; tầng 5 chỉ có AUC trên ba lần chạy thử TN3; ECE không dùng", "Thiếu nhãn liên quan ở mức tài liệu và nhãn quy kết câu với nguồn; ngân sách gán nhãn dồn cho tầng 1 và 2"],
    ["Phương án dự phòng khi κ thấp", "κ < 0,5 → sửa hướng dẫn, gộp D1 và D2 thành một mức, gán lại vòng hai (đề cương mục 10.3)", "**Thực hiện một phần**: κ đo được là 0,07 (phụ thuộc) và 0,21 (bất đồng). Phép gộp được tính lại trên chính nhãn đã có (mục 6.3.3); luận văn chọn cách diễn giải coi mức gộp là độc lập, khi đó κ lên 0,295. Chưa tổ chức vòng gán lại vì gán lại bằng phiếu cũ không sửa được nguyên nhân, phiếu phải được thiết kế lại để mang bằng chứng nguồn gốc (mục 7.2, 7.3), và đã hết thời gian", "Hết thời gian; được ghi thành giới hạn ở mục 7.2 và là việc đầu tiên nếu tiếp tục"],
    ["Tính năng mới ngoài đề cương", "—", "Phát hiện và phân xử bất đồng giữa nguồn; hồ sơ tin cậy nguồn theo loại tên miền; loại bỏ nguồn mạng xã hội; kiểm tra số liệu của câu báo cáo so với trích dẫn", "Yêu cầu sản phẩm: dưới mỗi trích dẫn có thông tin tin cậy và nguồn"],
], cap="Bảng B.1. Đối chiếu đề cương và hệ thống hiện tại", widths=[3, 4, 5.5, 4])
P("**Các thay đổi khác:**")
B(["**Mức D2 tính là phụ thuộc**, kể cả khi hai bài báo khác nhau chỉ cùng tóm tắt hoặc trích **một điều luật**, một văn bản pháp quy hay một thông cáo. Trong đánh giá, D2–D4 là phụ thuộc, D0–D1 là độc lập. Hệ quả: trong lĩnh vực pháp luật, EEC tiến gần số văn bản gốc được dẫn, đúng với ý nghĩa 'số bằng chứng độc lập'.",
   "**Điều kiện dừng giữ nguyên bão hoà EEC.** Quy tắc thay thế 'EEC chọn nhánh, dừng khi mọi nhánh đủ nguồn từ vòng 2' chỉ được đổi làm mặc định nếu cải thiện rõ rệt. Trên tập test, cải thiện là +0,0029 độ phủ so với dừng ngẫu nhiên, KTC 95% chứa 0 (mục 6.6.3), nên không đổi; quy tắc được giữ làm tuỳ chọn và báo cáo như kết quả khám phá.",
   "**TN3: không chạy đợt chính phân biệt đúng/sai** (14/11/2026): ba lần chạy thử (ViFactCheck chặn cả 9 báo, ViFactCheck chặn theo bài gốc, tin giả có thật từ ReINTEL) đều cho Δ AUC = 0 theo cấu trúc vì nhận định sai hầu như không có nguồn web ủng hộ; RQ3 được trả lời bằng kết quả âm có lý giải và phép đo mức thổi phồng số nguồn (mục 6.5).",
   "**Đã duyệt:** công thức EEC theo cụm nguồn gốc (hiệu ứng thiết kế Kish áp từng cụm), việc dùng mô hình qua API thay cho mô hình cục bộ, và phạm vi rút gọn ở Bảng B.1."])


