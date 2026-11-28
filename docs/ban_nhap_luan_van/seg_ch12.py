# ---------------------------------------------------------------- chương 1
H(1, "Chương 1. Giới thiệu")
H(2, "1.1. Bối cảnh và vấn đề")
P("Tác tử nghiên cứu sâu là một hướng phát triển nổi bật của các hệ thống dựa trên mô hình ngôn ngữ lớn hiện nay. Khác với cách trả lời một lần, tác tử lập kế hoạch, tìm kiếm nhiều vòng, đọc và tổng hợp nhiều nguồn rồi viết báo cáo có dẫn chứng.")
P("Phần lớn hệ thống và bộ đánh giá các tác tử hiện có được xây trong môi trường tiếng Anh. Với tiếng Việt, thông tin có hai đặc điểm cần lưu ý. Một là ngoài khác biệt về ngôn ngữ như tách từ và dấu thanh, nhiều trang đăng lại, sao chép hoặc biên dịch cùng một nội dung. Hai là nhiều bài viết cùng dựa trên một văn bản pháp luật hay một thông cáo.")
P("Luận văn tập trung vào vấn đề số nguồn tác tử thu được chưa chắc là số bằng chứng độc lập về nguồn gốc. Khi nhiều dẫn chứng cùng dựa trên một nguồn gốc nhưng được đếm riêng, hệ thống đánh giá quá cao độ tin cậy của kết luận và đưa ra nhiều trích dẫn trùng lặp. Mức trùng lặp này được đo ở mục 2.7, nơi hệ thống tìm được 4.143 cạnh phụ thuộc trên 6.748 nguồn của đợt phat_lai50.")
P("Bộ nhãn người gắn trên 180 cặp nguồn mà tác tử dùng làm bằng chứng xác nhận vấn đề này có thật, với 85,6% số cặp là phụ thuộc (mục 6.3). Để đo mức trùng lặp này một cách tự động, luận văn đề xuất số bằng chứng hiệu dụng EEC, đếm lại số nguồn sau khi gộp những nguồn cùng một gốc thành một (định nghĩa đầy đủ ở mục 4.4, ví dụ thật ở Hình 4.1). Ước lượng của EEC trên toàn bộ tập dev cho thấy một nhận định có từ hai nguồn trở lên có trung bình 3,27 nguồn, nhưng chỉ tương đương 1,96 bằng chứng độc lập (mục 2.7).")
H(2, "1.2. Câu hỏi nghiên cứu và giả thuyết")
T(["Mã", "Câu hỏi nghiên cứu", "Giả thuyết"], [
    ["RQ1", "Những trục thiết kế nào của tác tử cần điều chỉnh khi chuyển sang môi trường thông tin tiếng Việt, và các điều chỉnh đó có cải thiện độ bao phủ bằng chứng không?", "H1: Cấu hình có tiền xử lý đặc thù tiếng Việt và truy cập trực tiếp cho độ bao phủ bằng chứng cao hơn cấu hình mặc định."],
    ["RQ2", "Quan hệ phụ thuộc giữa nguồn tiếng Việt và Việt–Anh được phát hiện tự động với độ chính xác nào? Tách ngưỡng theo cặp ngôn ngữ có tốt hơn một ngưỡng chung?", "H2: Hai ngưỡng tốt hơn một ngưỡng, rõ nhất ở cặp xuyên ngữ."],
    ["RQ3", "EEC và EIR có phân biệt kết luận đúng và sai tốt hơn số nguồn thô không?", "H3: AUC của EEC cao hơn của số nguồn thô."],
    ["RQ4", "Dùng EEC làm điều kiện dừng có cải thiện chất lượng ở cùng ngân sách không?", "H4 (đề cương): Điều kiện dừng theo EEC cho độ chính xác trích dẫn và độ bao phủ bằng chứng cao hơn dừng theo số vòng cố định, ở cùng ngân sách. Luận văn đo H4 qua độ phủ bằng chứng và chi phí truy vấn; độ chính xác trích dẫn không đo riêng theo từng điều kiện dừng (Phụ lục B)."],
], cap="Bảng 1.1. Câu hỏi nghiên cứu", widths=[1.3, 8, 7])
H(2, "1.3. Mục tiêu")
B(["Xây dựng tác tử nghiên cứu sâu tiếng Việt chạy từ đầu đến cuối, có vòng lặp nghiên cứu động điều khiển bởi EEC.",
   "Phân loại quan hệ phụ thuộc D0–D4 và cài đặt sáu tín hiệu phát hiện, gồm tín hiệu xuyên ngữ Việt–Anh.",
   "Định nghĩa hình thức, cài đặt và đo EEC và EIR.",
   "Xây dựng bộ dữ liệu: 75 câu hỏi nghiên cứu, 400 cặp nguồn (399 có nhãn D0–D4), 139 cặp bất đồng có nhãn.",
   "Đánh giá theo năm tầng: phát hiện phụ thuộc, chỉ số EEC/EIR, truy hồi, chất lượng báo cáo, tác động đầu cuối (tầng 3 và một phần tầng 4 không chạy được trong phạm vi luận văn, Phụ lục B)."])
H(2, "1.4. Đối tượng và phạm vi")
B(["Đối tượng: kiến trúc và quy trình vận hành của tác tử nghiên cứu sâu tiếng Việt dựa trên mô hình ngôn ngữ lớn; trọng tâm là quan hệ phụ thuộc giữa nguồn và cách đo, cách dùng độ độc lập của bằng chứng.",
   "Lĩnh vực thực nghiệm (5): Kinh tế và chính sách; Thời sự xã hội; Pháp luật; Giáo dục; Khoa học máy tính.",
   "Quy mô: 50 câu hỏi phát triển (10 câu/lĩnh vực) và 25 câu hỏi giữ riêng (5 câu/lĩnh vực); 400 cặp nguồn có nhãn phụ thuộc; 139 cặp bất đồng có nhãn.",
   "Tên các đợt chạy dùng xuyên suốt luận văn: *ghi50* và *phat_lai50* là hai lần chạy trên 50 câu phát triển (gọi tắt là tập dev); *giu_rieng25* là lần chạy trên 25 câu giữ riêng, chỉ chạy một lần với cấu hình đã khoá. Trong các phép đo ở mức cặp nguồn, 180 cặp được tách riêng làm tập test. Chi tiết từng đợt ở Bảng 6.1.",
   "Mô hình: dùng qua API (Claude Sonnet 5, Qwen3.8-Max, Gemini 3.8 Flash); mô hình nhúng BGE-M3 chạy cục bộ trên CPU.",
   "Không thuộc phạm vi: đa phương thức, học tăng cường trực tuyến, kiến trúc đa tác tử, huấn luyện mô hình dịch."])
H(2, "1.5. Đóng góp")
P("Đóng góp chính của luận văn nằm ở một chuỗi bốn bước. Bước đầu là đo và xác nhận vấn đề bằng nhãn người. Bước hai là hình thức hoá một cách đếm có chiết khấu và cài nó vào một hệ thống chạy được. Bước ba là đo trung thực chính cách đếm đó và tìm ra nó chưa đủ tốt. Bước bốn là chuyển kết quả âm thành một đặc tả định lượng cho công trình sau. Bốn đóng góp cụ thể như sau.")
B(["**Đóng góp 1**: Hệ thống và hạ tầng tái lập: tác tử nghiên cứu sâu tiếng Việt sáu bước chạy từ đầu đến cuối trên 75 câu hỏi thuộc 5 lĩnh vực, với snapshot đóng băng cho phép phát lại toàn bộ thực nghiệm mà không gọi lại máy tìm kiếm.",
   "**Đóng góp 2**: Đặc tả thực nghiệm vấn đề bằng nhãn người: trên mẫu 180 cặp nguồn của tập test, theo nhãn chốt sau thống nhất, **85,6% số cặp là phụ thuộc**, và **78,8% nhận định được dẫn hai nguồn thực chất chỉ tương đương một nguồn** (26/33). Số đo này không dùng bộ phát hiện của hệ thống, nhưng phải đọc kèm ba giới hạn (mục 7.2): độ đồng thuận giữa hai người gán thấp (κ nhị phân 0,07); mẫu được rút phân tầng theo cosine từ các cặp cùng ủng hộ một nhận định, nên không đại diện cho mọi cặp nguồn; và mức D2 (hai bài cùng trích một văn bản gốc) được tính là phụ thuộc theo quy ước của luận văn.",
   "**Đóng góp 3**: Hình thức hoá EEC và EIR rồi đánh giá trung thực chính hai chỉ số đó. Phần hình thức hoá gồm hiệu ứng thiết kế Kish áp theo cụm nguồn gốc, đơn vị đếm là nguồn, và sáu tín hiệu phụ thuộc có xử lý riêng cho cặp xuyên ngữ. Phần đánh giá cho thấy ở mức cặp nguồn, các tín hiệu văn bản hiện có **không vượt được dự đoán hằng**. Ba kết quả chẩn đoán đi kèm kết luận âm này. Một là mô phỏng cho biết bộ phát hiện phải đạt độ nhạy khoảng 0,8 với độ đặc hiệu từ 0,6 thì EEC mới tốt hơn dự đoán hằng số. Hai là độ nhạy hiện tại đạt 61,0%, cao nhất ở mức đăng lại nguyên văn (76,7%) và thấp nhất ở mức dẫn lại có ghi nguồn (54,4%). Ba là các tín hiệu dựa trên nguồn gốc có chặn trên 0,54 vì 58% cặp phụ thuộc là cặp xuyên ngữ.",
   "**Đóng góp 4**: Bộ dữ liệu và bộ công cụ đánh giá cho tác tử nghiên cứu sâu tiếng Việt: 400 cặp nguồn (399 có nhãn D0–D4), 139 cặp bất đồng có nhãn mù của hai người, quy trình gán nhãn, và script chấm. Bộ script này tái lập được các con số chính của luận văn, trừ một số bảng tổng hợp còn tính bằng mã rời và một lượt gán đối chứng bằng mô hình chạy ngoài repo (mục 6.3.3); bản đồ tái lập đầy đủ ở docs/TAI_LAP.md."])
P("Việc dùng EEC (độ phủ bằng chứng độc lập, tức phần nhận định trọng yếu đã đủ bằng chứng độc lập) làm tín hiệu điều khiển vòng lặp đã được cài đặt và đo. Theo cơ chế này, truy vấn vòng sau nhắm vào nhánh chưa đủ bằng chứng độc lập, và vòng lặp dừng khi độ phủ EEC không tăng thêm. Trên tập test, điều kiện dừng theo EEC không hơn dừng ngẫu nhiên cùng chi phí. Phần đánh giá đầy đủ ở mục 6.6.")
H(2, "1.6. Cấu trúc luận văn")
P("Chương 2 tổng quan; Chương 3 kiến trúc hệ thống; Chương 4 đo lường độ độc lập của bằng chứng; Chương 5 bộ dữ liệu và bộ đánh giá; "
  "Chương 6 thực nghiệm và kết quả; Chương 7 kết luận.")
# ---------------------------------------------------------------- chương 2
H(1, "Chương 2. Tổng quan")
H(2, "2.1. Tác tử nghiên cứu sâu và các bộ đánh giá")
P("Huang và cộng sự (2025) phân loại các lựa chọn thiết kế của tác tử nghiên cứu sâu (lập kế hoạch, công cụ, truy hồi, tổng hợp, kiểm soát quá trình). Zhang và cộng sự (2025) và Xi và cộng sự (2025) bổ sung góc nhìn tối ưu và đánh giá. Nhu cầu kiểm soát trích dẫn xuất phát từ việc mô hình ngôn ngữ bịa hoặc ghi sai thông tin thư mục (Walters và Wilder, 2023). DeepResearch Bench (Du và cộng sự, 2025) gồm 100 tác vụ nghiên cứu trên 22 lĩnh vực. BrowseComp (Wei và cộng sự, 2025) đo khả năng tìm kiếm nhiều bước. BrowseComp-ZH (Zhou và cộng sự, 2025) mở rộng sang web tiếng Trung. Tiền lệ này cho thấy bộ đánh giá tiếng Anh không chuyển nguyên trạng sang ngôn ngữ khác. Deep Research Bench của FutureSearch (Bosse và cộng sự, 2025) lưu trữ ngoại tuyến web để kết quả ổn định. Luận văn kế thừa nguyên tắc này bằng cơ chế snapshot (mục 3.6). Chưa bộ đánh giá nào đo độ độc lập của bằng chứng hoặc được xây cho tiếng Việt.")
H(2, "2.2. Nền tảng lý thuyết về độc lập của bằng chứng")
P("Phần nền tảng lý thuyết trả lời hai câu hỏi: khi nhiều nguồn cùng dẫn chứng một điều thì niềm tin nên tăng bao nhiêu, và làm sao đếm được số bằng chứng thật sự độc lập.")
P("Bovens và Hartmann (2003) phân tích trường hợp nhiều nhân chứng cùng khẳng định một mệnh đề. Hai tác giả này cho thấy mức tăng xác suất của mệnh đề đó phụ thuộc mạnh vào việc các nhân chứng có độc lập với nhau hay không. Nếu các nhân chứng cùng dựa vào một nguồn tin, mức tăng này nhỏ hơn hẳn so với khi họ quan sát riêng.")
P("Fitelson (2001) phát biểu chính xác điều kiện để hai mẩu bằng chứng được coi là độc lập, tức là điều kiện xác định khi nào mẩu thứ hai còn mang thêm thông tin sau khi đã biết mẩu thứ nhất.")
P("Về câu hỏi thứ hai, Kish (1965) chỉ ra rằng khi mẫu được lấy theo cụm và các quan sát trong cùng cụm giống nhau, n quan sát không đáng giá bằng n quan sát độc lập; ông định nghĩa cỡ mẫu hiệu dụng là n chia cho 1 + (b − 1)·ρ, với b là kích thước cụm và ρ là mức tương quan trong cụm. Đây là cơ sở toán học trực tiếp của EEC, trong đó ρ được thay bằng trọng số phụ thuộc giữa các nguồn (mục 4.4).")
P("Hai công trình thực nghiệm cho thấy sao chép không phải là hiện tượng cá biệt. Simkin và Roychowdhury (2005) theo dấu lỗi in sai lan truyền giữa các bài báo, và kết luận rằng phần lớn trích dẫn được chép lại thay vì lấy từ bản gốc. Trong truy tìm sự thật trên dữ liệu web, Dong và cộng sự (2009) cho thấy phải mô hình hoá quan hệ sao chép giữa các nguồn thì việc hợp nhất dữ liệu mâu thuẫn mới cho kết quả đúng. Đây cùng là một ý với luận văn này, nhưng ở mức bản ghi cấu trúc.")
P("Năm công trình dẫn về một kết luận chung, rằng độ tin cậy của một nhận định không đo được bằng số nguồn quan sát được, mà cần một cách đếm biết chiết khấu phần phụ thuộc giữa các nguồn.")
H(2, "2.3. Dư thừa và số lượng hiệu dụng trong học máy và truy hồi")
P("Vendi Score (Friedman và Dieng, 2023) cho số phần tử thực sự khác biệt từ phổ của ma trận tương đồng; Vendi-RAG (Rezaei và Dieng, 2026) áp dụng vào RAG. RARE (Cho và Lee, 2026) đánh giá truy hồi có ý thức về dư thừa; "
  "RA-RAG (Hwang và cộng sự, 2025) ước lượng độ tin cậy nguồn bằng đối chiếu chéo. α-nDCG và Subtopic Recall (Clarke và cộng sự, 2008) phạt dư thừa về chủ đề. "
  "Khác biệt của EEC: dùng tín hiệu quan hệ nguồn gốc ngoài văn bản (trích dẫn có ghi nguồn, cùng văn bản gốc, siêu dữ liệu trích dẫn), xử lý riêng cặp xuyên ngữ, "
  "và diễn giải được như số nhân chứng độc lập. Vendi Score là baseline B4.")
H(2, "2.4. Phát hiện trùng lặp và tương đồng xuyên ngôn ngữ")
P("SemEval-2022 Task 8 (Chen và cộng sự, 2022) đặt bài toán độ tương đồng bài báo đa ngôn ngữ; thang D0–D4 của luận văn điều chỉnh từ thang đo này. MinHash (Broder, 1997) và SimHash (Charikar, 2002) "
  "là baseline trùng lặp gần. Với nhúng ngữ nghĩa, phân bố độ tương đồng của cặp xuyên ngữ dịch xuống so với cặp cùng ngôn ngữ, nên cần ngưỡng riêng được hiệu chuẩn bằng dữ liệu có nhãn.")
H(2, "2.5. Đặc thù tiếng Việt")
P("Tiếng Việt cần tách từ và chuẩn hoá dấu (VnCoreNLP: Vu và cộng sự, 2018; underthesea: underthesea contributors, 2017–2026). BGE-M3 (Chen và cộng sự, 2024) hỗ trợ so sánh Việt–Anh. PhoMT (Doan và cộng sự, 2021) và MTet (Ngo và cộng sự, 2022) "
  "cung cấp cặp dịch song song, chỉ là cặp dương, không có cặp âm khó. ViFactCheck (Tran và cộng sự, 2025) và ReINTEL (Le và cộng sự, 2020) là các nguồn nhận định có nhãn được thử cho TN3 (mục 6.5).")
H(2, "2.6. Khoảng trống nghiên cứu")
B(["Chưa có bộ đánh giá tác tử nghiên cứu sâu cho tiếng Việt.",
   "Các chỉ số số lượng hiệu dụng và dư thừa hiện có dựa trên tương đồng ngữ nghĩa thuần tuý, không dùng tín hiệu nguồn gốc (dấu vết cho biết một bài lấy thông tin từ bài nào) và không xử lý riêng xuyên ngữ.",
   "Chưa có công trình dùng số bằng chứng độc lập làm điều kiện dừng của vòng lặp nghiên cứu."])
H(2, "2.7. Mức độ trùng lặp trong dữ liệu thực nghiệm")
P("Đề cương dự kiến một khảo sát thí điểm riêng trên ~300 bài. Bản luận văn thay bằng số liệu đo trực tiếp trên toàn bộ dữ liệu thực nghiệm của đợt phat_lai50 (50 câu hỏi, 6.748 nguồn). Cách làm này có ưu điểm là phản ánh đúng tập nguồn mà tác tử thực sự dùng:")
B(["279/6.748 nguồn (4,1%) là URL trùng sau chuẩn hoá, trùng lặp hiển nhiên chỉ là phần nhỏ của vấn đề.",
   "737 nhận định trong báo cáo có từ 2 nguồn trở lên: **theo ước lượng của EEC**, trung bình **3,27 nguồn nhưng EEC chỉ 1,96**, tức 40,2% tổng số nguồn không mang thêm bằng chứng độc lập (31,1% nếu tính trung bình theo từng nhận định); 36,2% các nhận định này có EEC < 1,5.",
   "Hệ thống tìm được 4.143 cạnh phụ thuộc: cùng nguồn gốc 1.637; trùng gần cùng ngôn ngữ 1.302; **tương đương xuyên ngữ Việt–Anh 736**; trích dẫn có ghi nguồn 336; đăng lại 132."])
T(["Số nguồn của nhận định", "Số nhận định", "EEC trung bình"], [["2", "401", "1,60"], ["3", "146", "1,95"], ["4–5", "111", "2,44"], ["≥ 6", "79", "3,10"]],
  cap="Bảng 2.1. EEC theo số nguồn thô (phat_lai50, θ = 0,5)", widths=[5, 4, 4])
P("Các con số EEC trên phụ thuộc ngưỡng θ; hiệu chỉnh trên tập dev TN2 không cho bộ tham số nào tốt hơn, nên θ được giữ nguyên và đây là số cuối (mục 6.3).")

