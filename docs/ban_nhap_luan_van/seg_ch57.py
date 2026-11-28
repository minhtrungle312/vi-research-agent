# ---------------------------------------------------------------- chương 5
H(1, "Chương 5. Bộ dữ liệu và bộ đánh giá")
H(2, "5.1. Tập câu hỏi")
P("Câu hỏi được biên soạn theo ba tiêu chí: cần nhiều nhận định con, có nguồn tiếng Việt và tiếng Anh liên quan, và không trả lời được chỉ bằng một lần tìm kiếm. Tiền đề của từng câu, gồm số hiệu văn bản và ngày hiệu lực, được đối chiếu bằng tìm kiếm trước khi chạy.")
T(["Tập", "Số câu", "Phân bố", "Dùng cho"], [
    ["Phát triển (dev)", "50", "5 lĩnh vực × 10", "Phát triển agent; nguồn rút cặp TN2; TN4"],
    [", trong đó tn2_dev", "25", "5 câu/lĩnh vực", "Hiệu chuẩn θ, ngưỡng, cách kết hợp tín hiệu"],
    [", trong đó tn2_test", "25", "5 câu/lĩnh vực", "Báo cáo F1/MCC của TN2; đánh giá chính TN4"],
    ["Giữ riêng (held-out)", "25", "5 lĩnh vực × 5", "Chạy một lần với cấu hình đã khoá; kiểm tra quá khớp toàn hệ thống"],
], cap="Bảng 5.1. Các tập câu hỏi", widths=[4, 2, 4, 6.5])
P("Chia dev/test theo **câu hỏi** (phân tầng theo lĩnh vực, seed 20261111) để cặp nguồn của một câu không nằm ở cả hai phía. "
  "Cả 50 câu phát triển đã được dùng khi chỉnh agent (prompt, bộ lọc, quy tắc gộp), nên tập 25 câu giữ riêng là kiểm tra độc lập cho toàn hệ thống; "
  "báo cáo của tập này không được đọc trước khi khoá cấu hình.")
H(2, "5.2. Tập cặp nguồn có nhãn phụ thuộc (TN2)")
B(["Nguồn: cặp bằng chứng của các lần chạy phat_lai50. Kho ứng viên: 876 cặp xuyên ngữ và 3.088 cặp cùng ngôn ngữ cùng ủng hộ một nhận định; 4.267 + 13.422 cặp cùng chủ đề.",
   "Mẫu 400 cặp: 250 cặp Việt–Anh cùng nhận định; 120 cặp cùng ngôn ngữ cùng nhận định; 30 cặp cùng chủ đề có cosine ≥ 0,8 (ứng viên âm khó). Rút phân tầng theo câu hỏi và theo bậc cosine (seed 20261113); trải đủ 50 câu; cosine phân vị 5/50/95% = 0,66 / 0,78 / 0,95.",
   "Theo chia tập: 220 cặp dev, 180 cặp test.",
   "Nhãn D0–D4 (Bảng 4.1), gán mù: phiếu không hiển thị điểm tương đồng hay quyết định của hệ thống; đặc trưng và khoá để ở tệp riêng.",
   "Lượt gán đầu dùng phiếu có cột gợi ý nhãn của một mô hình suy luận (thu gọn, không xoá). Kiểm phiếu cho thấy nhãn người 1 trùng gợi ý 98,8% (TN2) và nhãn bất đồng của cả hai người trùng gợi ý 98,6%, nên các nhãn này được coi là 'gợi ý đã được người duyệt' và chỉ dùng cho tập dev TN2.",
   "Lượt gán mù (15/11/2026): phiếu mới xoá hẳn cột gợi ý, xáo thứ tự, chặn giá trị ngoài danh sách. Người 1 gán lại 180 cặp test; người 2 có 59 cặp test chung (29 cặp người 2 đã gán mù ở lượt đầu + 30 cặp mới). Nhãn người 1 lượt mù trùng gợi ý 36%.",
   "Các cặp hai người vênh ở mức nhị phân (phụ thuộc/độc lập) được hai người thống nhất; nhãn chốt = nhãn thống nhất, còn lại là nhãn người 1."])
P("Nhãn gợi ý của mô hình suy luận dùng ở lượt gán đầu lệch mạnh về một mức, với 329 trong 399 cặp được gợi ý D2, 48 cặp D1, 13 cặp D4, 8 cặp D0 và 1 cặp D3; phần lớn vì hai nguồn cùng trích một văn bản pháp quy. Một cặp thuộc tập dev (mã b6a5feec2942, câu GD-01) bị bỏ trống trong cả hai lượt gán nên tổng nhãn là 399 trên 400; cặp này không thuộc tập test nên không vào bất kỳ con số kết quả nào. Mức lệch này báo trước rủi ro mất cân bằng lớp khi đánh giá, nên ngoài F1, TN2 báo cáo thêm MCC, balanced accuracy và F1 của lớp độc lập, kèm baseline 'mọi cặp phụ thuộc'.")
P("So với đề cương, tập nhãn chưa đạt 30% cặp âm khó và chưa bổ sung cặp dương PhoMT/MTet; đây là giới hạn được ghi ở Chương 7.")
P("Độ đồng thuận giữa hai người gắn nhãn được đo bằng hệ số Cohen κ. Hệ số này được tính theo hai dạng, gồm dạng nhị phân (phụ thuộc hay độc lập) và dạng có trọng số bậc hai trên thang D0–D4. Ngưỡng chấp nhận được đặt ra là κ ≥ 0,60.")
P("Trên 59 cặp test mà cả hai người cùng gán nhãn, κ nhị phân đạt 0,07, trong khi hai người trùng nhau ở 69,5% số cặp. κ có trọng số bậc hai đạt 0,25. Cả hai giá trị này đều không đạt ngưỡng đã đặt ra. Hai con số này bị kéo xuống bởi chính tỷ lệ nền cao, hiện tượng quen gọi là nghịch lý kappa, khi đồng ý thô cao nhưng phân bố lề lệch mạnh thì κ vẫn thấp. Chỉ số PABAK, tính bằng 2 lần tỷ lệ đồng ý thô trừ 1, đạt 0,39 trên cùng 59 cặp; con số này vẫn dưới ngưỡng 0,60 nhưng mô tả mức đồng thuận thực sát hơn giá trị 0,07 đứng một mình.")
P("Sau đó, 18 cặp vênh ở mức nhị phân được hai người thống nhất lại. Nhãn chốt của tập test có 85,6% cặp phụ thuộc, tương ứng 154/180 cặp. Phân bố theo mức cụ thể như sau, D2 có 67 cặp, D3 có 57 cặp, D4 có 30 cặp, D1 có 23 cặp và D0 có 3 cặp.")
H(2, "5.3. Tập cặp bất đồng có nhãn")
P("Hệ thống phát hiện bất đồng đã xem xét 139 cặp trích dẫn từ phat_lai50. Trong đó, hệ thống giữ lại 95 cặp trong báo cáo, còn 44 cặp bị loại vì khác phạm vi hoặc chỉ mang tính chi tiết hơn. Các cặp này được xáo trộn và gán mù trước khi đánh giá.")
P("Nhãn sử dụng có năm loại: mâu thuẫn, thông tin đã cập nhật (kèm theo bên mới hơn), khác phạm vi, chỉ chi tiết hơn và không rõ.")
P("Các chỉ số đánh giá có bốn loại: precision của mục \"không thống nhất\", precision của mục \"đã thay đổi\", tỷ lệ bỏ sót trong các cặp bị loại và hệ số κ giữa hai người đánh giá.")
H(2, "5.4. Baseline")
T(["Mã", "Baseline", "Câu hỏi nó cô lập"], [
    ["B0", "Mọi cặp độc lập (EEC = N)", "Baseline dưới cùng"],
    ["B0′", "Mọi cặp phụ thuộc", "Baseline khi lớp phụ thuộc chiếm đa số (bổ sung so với đề cương)"],
    ["B1", "Chuẩn hoá URL và băm nội dung", "Trùng lặp hiển nhiên chiếm bao nhiêu"],
    ["B2", "MinHash, chỉ cùng ngôn ngữ", "Trùng lặp gần cổ điển đã đủ chưa"],
    ["B3", "Một ngưỡng cosine chung", "Có cần tách ngưỡng theo cặp ngôn ngữ (H2)"],
    ["B4", "Vendi Score trên ma trận tương đồng", "Chỉ đa dạng ngữ nghĩa, không tín hiệu nguồn gốc"],
    ["B5", "Hệ thống đề xuất (sáu tín hiệu, hai ngưỡng)", "Đóng góp thực tế"],
], cap="Bảng 5.2. Baseline", widths=[1.3, 6.5, 8.5])
P("Thí nghiệm cắt bỏ trên B5 có năm biến thể: bỏ từng tín hiệu riêng lẻ, thay phép lấy max bằng noisy-OR, thay EEC theo cụm bằng dạng toàn cục và EEC_cc, bỏ tín hiệu xuyên ngữ, và thay trọng số cosine thô bằng dạng co giãn.")
H(2, "5.5. Bộ chỉ số năm tầng")
T(["Tầng", "Đối tượng", "Chỉ số"], [
    ["1", "Phát hiện phụ thuộc", "Precision, Recall, F1, F-β (β > 1), MCC, F1 lớp độc lập; tách cùng ngôn ngữ / xuyên ngữ; khoảng tin cậy bootstrap"],
    ["2", "EEC/EIR", "MAE và tương quan Spearman giữa EEC tự động và EEC suy từ nhãn người; độ nhạy với θ, τ, k"],
    ["3", "Truy hồi", "Recall@k, α-nDCG@10, Subtopic Recall"],
    ["4", "Báo cáo", "Citation precision/recall theo AIS (Rashkin và cộng sự, 2023) và ALCE (Gao và cộng sự, 2023); tỷ lệ câu có số liệu không có trong trích dẫn; độ phủ nhánh; điểm mô hình chấm đã đối chiếu với người"],
    ["5", "Đầu cuối", "AUC của EEC so với số nguồn thô (ViFactCheck, tin giả ReINTEL, Le và cộng sự, 2020); mức thổi phồng số nguồn; chi phí truy vấn, lượt gọi, token, USD"],
], cap="Bảng 5.3. Chỉ số", widths=[1.3, 3.5, 11.5])

# ---------------------------------------------------------------- chương 6
H(1, "Chương 6. Thực nghiệm và kết quả")
H(2, "6.1. Thiết lập và chi phí")
T(["Đợt", "Nội dung", "Số câu", "Tìm kiếm Tavily", "Claude (USD)", "Thời gian"], [
    ["ghi50", "Ghi snapshot 50 câu dev (cấu hình trước các sửa đổi tháng 11)", "50", "972 truy vấn", "11,30", "13,7 giờ (16,5 phút/câu)"],
    ["phat_lai50", "Phát lại 50 câu từ snapshot với cấu hình hiện tại, **dữ liệu dev chính thức**", "50", "0", "10,46", "11,3 giờ (13,6 phút/câu)"],
    ["giu_rieng25", "Ghi snapshot 25 câu giữ riêng (đủ 3 vòng)", "25", "489 truy vấn", "6,08", "6,9 giờ (16,5 phút/câu)"],
    ["phat_lai50_du_vong", "Chạy bù đủ 3 vòng cho 8 câu dừng sớm (phục vụ TN4)", "8", "0", "1,55", "2,0 giờ (15,0 phút/câu)"],
    ["giu_rieng25_chot", "Phát lại 25 câu giữ riêng với cấu hình đã khoá, **kết quả kiểm tra độc lập**", "25", "0", "4,81", "5,8 giờ (13,6 phút/câu)"],
], cap="Bảng 6.1. Các đợt chạy", widths=[2.8, 6, 1.4, 2.4, 1.8, 3])
P("Bóc tách bằng Qwen3.8-Max tính theo gói token (ước tính khoảng 1% hạn mức gói mỗi câu hỏi; trung bình 43 lượt gọi/câu); Gemini trung bình 2,9 lượt/câu. Mỗi câu hỏi tốn trung bình khoảng $0,21 Claude ở chế độ phát lại. "
  "Các con số này là chi phí suy luận của chính những lần chạy được báo cáo, ở cấu hình đã khoá; tổng chi phí Claude của toàn bộ các đợt thực nghiệm "
  "là $35,73 cho 162 lượt chạy. Bảng 6.1 chỉ liệt kê năm đợt chính, cộng được 34,20 USD cho 158 lượt; phần chênh 1,53 USD của 4 lượt còn lại thuộc hai đợt kiểm nhỏ (kiem2_claude và kiem2_lai). Các con số này chưa tính các lượt thử nghiệm trong quá trình phát triển và phần token Qwen tính theo gói.")
H(2, "6.2. Vận hành của tác tử trên tập dev")
T(["Chỉ số (trung bình mỗi câu hỏi)", "ghi50", "phat_lai50"], [["Câu trong báo cáo", "32,5", "36,7"], ["Nhận định trong báo cáo / tổng nhận định", "30,2 / 106,9", "34,0 / 117,2"], ["Bằng chứng", "133,9", "162,3"], ["Nguồn thu thập / nguồn được trích", "141,4 / 20,7", "135,0 / 24,6"], ["EEC trung bình (nhận định trong báo cáo), số của hệ thống", "1,38", "1,41"], ["Tỷ lệ nhận định EEC ≥ 2 / Cov@EEC≥3", "24,3% / 6,3%", "25,6% / 6,9%"], ["Tỷ lệ nhận định đơn nguồn", "59,9%", "56,5%"], ["EIR có trọng số (ΣEEC/ΣN), ước lượng của hệ thống", "0,758", "0,731"], ["Trích dẫn bị loại (không nguyên văn)", "14,0", "7,4"], ["Câu có số liệu không có trong trích dẫn", "0,86 (43/1.626 câu = 2,6%)", "0,22 (11/1.837 câu = 0,6%)"], ["Nhánh chưa trả lời được (trên 6,5 nhánh)", "0,40", "0,42"]],
  cap="Bảng 6.2. Chỉ số vận hành (θ = 0,5, giữ sau hiệu chỉnh)", widths=[8, 4, 4.5])
P("phat_lai50 dùng cùng snapshot với ghi50 nhưng cấu hình hiện tại (loại nguồn mạng xã hội, prompt bóc tách chat2, kiểm phạm vi và gộp chủ đề cho bất đồng, tiêu đề mục tiếng Việt). "
  "Suất đọc trước đây dành cho mạng xã hội chuyển sang nguồn khác nên số bằng chứng tăng 21% và số nguồn được trích tăng 18% dù tổng nguồn thu thập giảm.")
T(["Lĩnh vực", "Câu/báo cáo", "Nguồn được trích", "EEC TB", "EEC ≥ 2", "EEC ≥ 3", "Đơn nguồn", "Nhánh chưa trả lời"],  [["Kinh tế và chính sách", "40,3", "24,5", "1,41", "24,4%", "6,2%", "58,7%", "0,20"], ["Thời sự xã hội", "39,7", "24,9", "1,31", "21,4%", "4,7%", "66,5%", "0,20"], ["Pháp luật", "40,2", "28,4", "1,62", "40,4%", "11,0%", "41,2%", "0,10"], ["Giáo dục", "26,8", "21,2", "1,32", "20,5%", "5,0%", "54,2%", "1,30"], ["Khoa học máy tính", "36,7", "24,0", "1,39", "21,5%", "7,4%", "62,2%", "0,30"]],
  cap="Bảng 6.3. Theo lĩnh vực (phat_lai50, 10 câu/lĩnh vực)", widths=[3.5, 1.8, 2, 1.5, 1.6, 1.6, 1.8, 2.2])
P("Phân bố loại nguồn được trích (phat_lai50): báo chí 27,6%; chính thức 20,8%; chưa phân loại 17,5%; cơ sở dữ liệu pháp luật 11,2%; tư vấn 7,6%; doanh nghiệp 6,5%; tạp chí ngành 4,0%; học thuật 3,3%; tổ chức quốc tế 1,4%.")
H(2, "6.3. RQ2: Phát hiện quan hệ phụ thuộc (TN2)")
T(["Phương pháp", "Tham số (chọn trên dev theo MCC)", "F1 test", "F1 cùng ngôn ngữ", "F1 xuyên ngữ", "MCC test", "F1 lớp độc lập"],
  [["B0", "—", "0,00 [0,00–0,00]", "0,00", "0,00", "0,00", "0,25"], ["B0′", "—", "0,92 [0,89–0,95]", "0,94", "0,91", "0,00", "0,00"], ["B1", "—", "0,01 [0,00–0,04]", "0,03", "0,00", "0,03", "0,25"], ["B2", "t=0,25", "0,05 [0,01–0,10]", "0,11", "0,00", "-0,03", "0,25"], ["B3", "t=0,57", "0,92 [0,89–0,95]", "0,94", "0,91", "0,00", "0,00"], ["B5", "theta=0,5, t_cung=0,7, t_xuyen=0,6", "0,92 [0,88–0,95]", "0,94", "0,90", "-0,03", "0,00"]],
  cap="Bảng 6.4. Kết quả TN2 trên 180 cặp test (nhãn chốt, 86% phụ thuộc)", widths=[1.8, 3.4, 1.8, 2.2, 2, 1.8, 2.2])
P("Cột tham số ghi giá trị lưới hiệu chỉnh chọn trên tập dev theo MCC, với B5 là t_cung = 0,7 và t_xuyen = 0,6. Cấu hình vận hành của tác tử vẫn giữ 0,90 và 0,70 như trước, vì chênh lệch trên dev không có ý nghĩa và θ cùng các ngưỡng đã được khoá (mục 6.4.2).")
P("Chỉ số ít bị méo nhất bởi mất cân bằng lớp là AUC của điểm tương đồng, đạt 0,590 ở ngưỡng D2+ và 0,641 ở ngưỡng D3+ trên cùng 180 cặp (Bảng 6.8). Đây là phát biểu sạch nhất về chất lượng bộ phát hiện, vì AUC không phụ thuộc vào điểm cắt và không bị tỷ lệ nền 86% đẩy lên như F1. Cả hai giá trị đều gần mức ngẫu nhiên 0,5, nên kết luận âm của TN2 không phải là hệ quả của việc chọn sai điểm cắt.")
P("Kiểm định H2, tức so hai ngưỡng với một ngưỡng trên nhóm xuyên ngữ, cho kết quả **không ủng hộ**, với F1 xuyên ngữ của B5 là 0,90 so với 0,91 của B3, MCC lần lượt -0,04 và 0,00. Thí nghiệm cắt bỏ từng tín hiệu không đo được đóng góp của chúng, vì không cấu hình nào vượt dự đoán hằng B0′ (MCC ≈ 0). Với 86% cặp là phụ thuộc, mọi phương pháp dựa trên ngưỡng tương đồng đều hội tụ về cách đoán 'mọi cặp đều phụ thuộc'.")
P("Đồng thuận giữa hai người gán trên 59 cặp test chung được đo trước khi thống nhất. Kết quả cho thấy κ nhị phân đạt 0,07 và κ trọng số bậc hai trên thang D0–D4 đạt 0,25. Cả hai giá trị này đều dưới ngưỡng 0,60. Sau đó, 18 cặp vênh đã được thống nhất.")
P("Kết luận cho RQ2 ở mức từng cặp là **âm**, vì trên mẫu này hệ thống không tách được cặp độc lập khỏi cặp phụ thuộc. Nguyên nhân gồm ba phần. Một là bộ phát hiện còn yếu, với độ nhạy 0,61 và độ đặc hiệu 0,42 (mục 6.3.1). Hai là mẫu thiếu cặp độc lập (14%). Ba là phiếu gán nhãn không đủ thông tin để phân biệt D1 với D2, thể hiện ở κ thấp (mục 6.3.3).")
P("Dự báo từ lần chạy thử trên nhãn có gợi ý đã được xác nhận trên nhãn mù. F1 lớp dương cao (0,92) chỉ phản ánh mất cân bằng lớp. Vì vậy, MCC và F1 lớp độc lập mới là chỉ số quyết định. Ở mức nhận định (mục 6.4), EEC sai ít hơn số nguồn thô, nhưng cũng không vượt được baseline hằng số. Do đó, kết luận cho RQ2 là âm ở cả hai mức.")
H(3, "6.3.1. Độ nhạy của bộ phát hiện theo mức và theo nhóm")
P("Bảng 6.4 đo F1 và MCC. Phần này đặt ra câu hỏi khác, rằng trong các quan hệ phụ thuộc mà người gán xác nhận, hệ thống bắt được bao nhiêu. Mỗi cặp được coi là \"bắt được\" nếu đồ thị phụ thuộc của chính lần chạy đó có ít nhất một cạnh nối hai nguồn đó.")
T(["Chỉ số", "Giá trị", "KTC 95%"],
  [["Độ nhạy (recall) trên 154 cặp phụ thuộc", "94/154 = 61,0%", "[0,532; 0,684]"],
   ["Độ chính xác (precision) trên 109 cặp có cạnh", "94/109 = 86,2%", "[0,785; 0,915]"],
   ["Tỷ lệ nền (cặp phụ thuộc trong mẫu)", "154/180 = 85,6%", "—"],
   ["Theo mức, D2 (cùng nguồn sơ cấp)", "40/67 = 59,7%", "—"],
   ["Theo mức, D3 (dẫn lại có ghi nguồn)", "31/57 = 54,4%", "—"],
   ["Theo mức, D4 (đăng lại, dịch nguyên văn)", "23/30 = 76,7%", "—"],
   ["Theo nhóm, cặp cùng ủng hộ một nhận định", "94/142 = 66,2%", "—"],
   ["Theo nhóm, cặp chỉ cùng chủ đề", "0/12 = 0%", "—"]],
  cap="Bảng 6.5. Độ nhạy và độ chính xác của bộ phát hiện phụ thuộc trên 180 cặp test (sinh bằng scripts/tn2_do_phu.py) (nhãn chốt sau lượt gán mù; nhãn mù của người 1 cho 156/180 cặp phụ thuộc thay vì 154)", widths=[7.5, 3.5, 3])
P("Kết quả cho thấy ba điều đáng chú ý. Thứ nhất, độ chính xác 86,2% xấp xỉ tỷ lệ nền 85,6%, nghĩa là biết một cặp có cạnh gần như không cho thêm thông tin gì so với việc đoán mù rằng mọi cặp đều phụ thuộc. Đây là cách diễn đạt khác của kết luận MCC ≈ 0 ở Bảng 6.4.")
P("Thứ hai, độ nhạy thấp nhất ở mức D3, nơi lẽ ra dễ phát hiện nhất nếu hệ thống đọc được phần ghi nguồn của bài báo. Ý này phải đọc kèm giới hạn ở mục 7.2, vì chính nhãn D3 cũng được gán mà không có bằng chứng dẫn nguồn trong phiếu.")
P("Thứ ba, hệ thống không bắt được cặp nào trong nhóm \"chỉ cùng chủ đề\", vì bộ chọn cặp ứng viên chỉ xét các nguồn cùng ủng hộ một nhận định.")
T(["Tín hiệu (tên trong Bảng 4.2)", "Số cặp kích hoạt", "Tỷ lệ đúng (là phụ thuộc)"],
  [["Cùng nguồn gốc, common_source (hai nguồn quy về một cụm gốc)", "33", "31/33 = 93,9%"],
   ["Trùng lặp gần, cùng ngôn ngữ, near_duplicate_same_language", "27", "24/27 = 88,9%"],
   ["Tương đương xuyên ngữ, cross_lingual_equivalence", "65", "54/65 = 83,1%"],
   ["Trích dẫn lại, citation_or_quote", "2", "2/2"],
   ["Đăng lại, phát hành lại, republish_or_syndication", "1", "1/1"]],
  cap="Bảng 6.6. Độ chính xác theo từng tín hiệu phụ thuộc (tỷ lệ nền 85,6%)", widths=[6.5, 3.5, 4])
P("Tín hiệu **xuyên ngữ có độ chính xác 83,1%, thấp hơn tỷ lệ nền 85,6%**; chênh lệch này trên 65 cặp không có ý nghĩa thống kê, "
  "nhưng cho thấy tín hiệu kích hoạt nhiều nhất (65 cặp) cũng là tín hiệu **không mang thêm thông tin** so với việc đoán mù. Hai tín hiệu đúng nhất, dẫn lại và đăng lại, gần như không bao giờ "
  "kích hoạt (3 cặp trên 180), nên không ước lượng được độ chính xác.")

H(3, "6.3.2. Ba tín hiệu dựa trên nguồn gốc")
P("Các cặp đưa vào đo đều cùng ủng hộ một nhận định. Vì vậy, mọi tín hiệu bề mặt (tương đồng ngữ nghĩa, trùng con số, trùng chủ đề) đều xuất hiện ở cả cặp phụ thuộc lẫn cặp độc lập. Luận văn vì vậy cài thêm ba tín hiệu hỏi một câu khác, *hai bài có cùng một đường đi của thông tin hay không* (mục 4.2, bổ sung 15/11/2026). Một là trùng nguyên văn, đo bằng tỷ lệ cụm 8 từ chung giữa hai bài. Hai là dẫn nguồn, tức là liên kết sang miền bên kia, hoặc tên toà soạn bên kia xuất hiện trong ngữ cảnh dẫn nguồn. Ba là cùng văn bản gốc, tức là cùng số hiệu văn bản pháp quy, có chuẩn hoá để khớp được với bản tiếng Anh.")
P("Ba tín hiệu này đo trên toàn văn, trong khi tác tử chỉ lưu phần văn bản mà API tìm kiếm trả về. Vì vậy 201 nguồn trong phiếu gán nhãn có phần văn bản lưu được ngắn hơn 3.000 ký tự đã được tải lại trước khi đo. 155 nguồn trả về nội dung, 46 nguồn không, gồm 35 lỗi HTTP (riêng thuvienphapluat.vn 25 trang), 6 trang bị robots.txt chặn, 4 tệp PDF và 1 lần đứt kết nối.")
P("Trong 155 nguồn tải được, 16 nguồn vẫn dưới 200 ký tự vì trang dựng bằng JavaScript, còn 1 tệp PDF trong nhóm lỗi lại trích được chữ, nên số nguồn thật sự dùng được là 140/201 (139 + 1).")
T(["Tín hiệu", "Độ nhạy", "Độ đặc hiệu", "Cặp đối chứng âm bị gắn cờ"],
  [["Hệ thống hiện tại (tương đồng ngữ nghĩa)", "0,610", "0,423", "0/400*"],
   ["Trùng nguyên văn", "0,175", "0,885", "7/400"],
   ["Dẫn nguồn", "0,032", "0,962", "6/400"],
   ["Cùng văn bản gốc", "0,234", "0,808", "1/400"],
   ["Gộp ba tín hiệu nguồn gốc", "0,357", "0,654", "10/400"],
   ["Hệ thống hiện tại + ba tín hiệu", "0,701", "0,308", "10/400"]],
  cap="Bảng 6.7. Ba tín hiệu nguồn gốc trên 180 cặp test; ngưỡng chọn trên tập dev. Độ nhạy tính trên 154 cặp phụ thuộc, độ đặc hiệu tính trên 26 cặp độc lập, nên độ đặc hiệu có khoảng tin cậy rất rộng: với hệ thống hiện tại, Wilson 95% là [0,255; 0,611] cho độ đặc hiệu và [0,532; 0,684] cho độ nhạy. Cột cuối là 400 cặp đối chứng âm dựng tự động (ghép nguồn của hai câu hỏi khác nhau, độc lập theo cấu trúc). (*) Hệ thống hiện tại không gắn cờ cặp nào trong số này là **do cấu trúc**: đồ thị phụ thuộc chỉ có cạnh trong phạm vi một lần chạy, mà không lần chạy nào chứa đồng thời hai nguồn của một cặp đối chứng, con số 0/400 vì vậy không phải bằng chứng về độ đặc hiệu", widths=[6, 2.5, 2.5, 3])
P("Ba tín hiệu này sạch nhưng thưa. Chúng chỉ gắn cờ 2,5% số cặp đối chứng âm, nhưng cũng chỉ bắt được 35,7% số cặp phụ thuộc.")
P("Nguyên nhân mang tính cấu trúc, vì 89 trong 154 cặp phụ thuộc là cặp xuyên ngữ, nơi tín hiệu trùng nguyên văn không thể kích hoạt (0/89). Nếu bắt trọn nhóm cùng ngôn ngữ mà nhóm xuyên ngữ giữ nguyên thì trần của ba tín hiệu vẫn chỉ là (65+18)/154 = 0,54.")
P("Ngược lại, tín hiệu tương đồng ngữ nghĩa bắt cặp xuyên ngữ (0,640) tốt hơn cặp cùng ngôn ngữ (0,569), nên điểm yếu của hệ thống gộp không nằm ở độ nhạy mà ở độ đặc hiệu. Riêng tín hiệu dẫn nguồn gần như là nhiễu, với 5 lần kích hoạt đúng trên tập test đổi lại 6 lần báo nhầm trên 400 cặp đối chứng, nên nó được giữ lại như tuỳ chọn và không bật trong cấu hình vận hành.")
H(3, "6.3.3. Phân tích độ nhạy theo ngưỡng nhãn (khám phá)")
P("Đề cương (mục 10.3) dự trù rằng nếu κ thấp thì gộp D1 với D2 thành một mức rồi gán lại, nhưng không nói mức gộp đó được tính là phụ thuộc hay độc lập. Mục này chọn cách diễn giải rằng mức gộp là độc lập, tức chỉ D3 và D4 là phụ thuộc. Cách chọn đó cho phép tính lại ngay trên nhãn đã có mà không cần gán thêm. Kết quả dưới đây là phân tích độ nhạy khám phá, theo đó ngưỡng D3+ được xét SAU khi đã thấy kết quả ở D2+, nên không thay kết quả chính.")
T(["Chỉ số", "D2+ (kết quả chính)", "D3+ (khám phá)"],
  [["κ nhị phân giữa hai người gán (59 cặp)", "0,073", "0,295"],
   ["AUC của điểm tương đồng (180 cặp)", "0,590", "0,641"],
   ["Tỷ lệ cặp phụ thuộc", "154/180 = 85,6%", "87/180 = 48,3%"],
   ["Nhận định hai nguồn thực chất một nguồn (33 nhận định)", "26/33", "17/33"],
   ["MAE, dự đoán hằng số", "0,212", "0,485"],
   ["MAE, EEC", "0,417", "0,528"],
   ["MAE, số nguồn thô", "0,788", "0,515"],
   ["EEC trừ hằng số (bootstrap 95%)", "+0,205 [+0,050; +0,368]", "+0,043 [−0,119; +0,219]"]],
  cap="Bảng 6.8. Kết quả thay đổi thế nào nếu chỉ coi D3–D4 là phụ thuộc (các hàng MAE và bootstrap sinh bằng scripts/tn2_danh_gia.py --nguong-nhan D3 --chi-test)", widths=[6.5, 3.5, 3.5])
P("Đổi ngưỡng không cải thiện được EEC. Ở ngưỡng D3+, EEC vẫn không tốt hơn dự đoán hằng số, chỉ khác ở chỗ chênh lệch không còn có ý nghĩa thống kê. Lý do là ở ngưỡng này giá trị thật phân tán hơn. Do đó, với cỡ mẫu 33, mọi phương pháp đều sai gần bằng nhau.")
P("Giá trị thật của phép này nằm ở dòng đầu, nhưng phải đọc cho đúng. Tính κ cho mọi cách chia thang nhãn thành hai nhóm phụ thuộc và độc lập, trên cùng 59 cặp, được các giá trị sau: thang năm mức 0,120; D1+ (chỉ D0 là độc lập) −0,026; D2+ 0,073; **D3+ 0,295**; chỉ D4 0,111; và bốn mức sau khi gộp D1 với D2 là 0,157.")
P("Nghĩa là bản thân phép gộp D1–D2 gần như không giúp gì. Chỉ đúng ngưỡng D3+, tách \"có dấu vết nguồn gốc quan sát được\" khỏi \"suy ra từ nội dung\", mới cho đồng thuận đáng kể nhất, dù vẫn dưới ngưỡng 0,60.")
P("Điều này khớp với giới hạn nêu ở mục 7.2, vì phiếu gán nhãn chỉ có trích dẫn và phần đầu trang nên người gán không có bằng chứng để phân biệt D1 với D2. Ngưỡng D3+ đúng là ngưỡng mà bằng chứng trong phiếu đủ để trả lời.")
P("Một phép kiểm phụ cung cấp thêm bằng chứng cho câu hỏi liệu nhãn lệch có phải do người gán cẩu thả hay không. Mô hình được cho gán nhãn độc lập trên đúng 59 cặp ấy, với cùng hướng dẫn và cùng lượng thông tin như phiếu. Lượng thông tin này gồm ba phần: nhận định chung, tiêu đề và trích dẫn hai bên. Phép gán được lặp với hai mô hình khác nhau.")
P("Mô hình chấm điểm của hệ thống (Gemini, lượt 21/11/2026) xếp 53/59 cặp vào D2, 3 cặp vào D0, 2 cặp vào D1 và đúng 1 cặp vào D3. Lượt thứ hai dùng một mô hình suy luận khác, chạy ngoài repo ngày 19/11/2026 nên không tái lập được bằng script, xếp 51/59 cặp vào D2 và không dùng tới D3 hay D4.")
P("Hai lượt đồng ý tuyệt đối với nhau ở 51/59 cặp (κ nhị phân 0,57), trong khi κ của chúng với người gán chỉ từ −0,17 đến +0,20. Đáng chú ý hơn cả là người gán chốt nhãn D2 cho 13/59 cặp, còn mô hình gán D2 cho 53/59 cặp.")
P("Phép kiểm này phải đọc như sau. Với lượng thông tin của phiếu, D2 là câu trả lời mặc định mà mô hình rơi vào. Hai mô hình độc lập cùng rơi vào đó, giống nhau hơn hẳn so với giống người.")
P("Đây không phải bằng chứng rằng ranh giới D1/D2 khó, mà là bằng chứng rằng dữ kiện trong phiếu không đủ để quyết định ranh giới ấy, nên cả người lẫn máy đều phải đoán, mỗi bên đoán một kiểu. Vì mô hình gần như không dùng hai mức cao nhất, κ ở ngưỡng D3+ của chúng bằng 0 theo định nghĩa của bộ đoán hằng và không được dùng để kết luận gì.")
P("Mã và prompt nằm ở scripts/tn2_gan_mo_hinh.py, nhãn ở ket_qua/tn2/nhan_mo_hinh_gemini.json và ket_qua/tn2/nhan_mo_hinh_59cap.json.")
H(2, "6.4. EEC")
H(3, "6.4.1. Thống kê mô tả")
P("Mục này đánh giá EEC. EIR được tính và hiển thị ở Bảng 6.2 và Bảng 6.19, nhưng đại lượng này không được đánh giá riêng. Nguyên nhân là EIR là tỷ lệ giữa EEC và N, nên mọi sai số của EIR đều là sai số của EEC được đo ở đây. RQ3 nêu ra cả hai đại lượng này. Phần sai khác giữa chúng được ghi ở Phụ lục B. Số liệu mô tả nằm ở mục 2.7 và Bảng 6.2.")
P("Phép đo trực tiếp nhất cho EEC là so với EEC suy từ nhãn người, trên 33 nhận định của tập test có đủ nhãn mù cho mọi cặp nguồn. Cả 33 nhận định đều có đúng 2 nguồn, và nhãn người cho EEC = 1,0 ở 26/33 nhận định (78,8%). Vì vậy bảng dưới đây đưa thêm một baseline hằng số, luôn đoán 1,0 bất kể số nguồn, làm baseline sàn.")
T(["Cách ước lượng số bằng chứng độc lập", "MAE", "KTC 95% (bootstrap theo nhận định)"], [
    ["Hằng số: luôn 1,0", "0,21", "[0,09; 0,33]"],
    ["Vendi Score", "0,41", "[0,34; 0,49]"],
    ["EEC (hệ thống, θ = 0,5)", "0,42", "[0,27; 0,57]"],
    ["Số nguồn thô", "0,79", "[0,67; 0,91]"],
], cap="Bảng 6.9. Sai số so với EEC theo nhãn người (33 nhận định test, đều 2 nguồn; sinh bằng scripts/tn2_danh_gia.py --chi-test)", widths=[6.5, 2.5, 5])
B(["EEC sai ít hơn số nguồn thô: chênh −0,37 [−0,62; −0,12], khoảng tin cậy nằm trọn dưới 0.",
   "EEC không khác Vendi: chênh 0,00 [−0,11; +0,12].",
   "**EEC không vượt được baseline hằng số**: hằng 1,0 cho MAE 0,21, thấp hơn EEC 0,42. Trên mẫu này, lợi thế của EEC so với số nguồn thô đến từ việc nó đoán thấp hơn 2, chứ không từ khả năng phân biệt nhận định nào thật sự có hai nguồn độc lập.",
   "Khả năng phân biệt đo riêng cũng bằng không: Spearman giữa EEC và EEC theo nhãn là 0,06 (Vendi −0,04)."])
P("Kết luận cho RQ2 ở mức nhận định cũng là âm. H2 nói riêng về hai ngưỡng so với một ngưỡng và đã được kiểm ở mục 6.3. Phép đo ở đây trả lời phần còn lại của RQ2, tức là liệu EEC có ước lượng đúng số bằng chứng độc lập hay không. Con số 0,42 so với 0,79 vẫn đúng và vẫn đáng báo cáo. Tuy nhiên, các con số này chỉ cho thấy đếm số nguồn là ước lượng tồi, chứ không chứng minh được EEC là ước lượng tốt. Phép đo này có giới hạn. Cả 33 nhận định đều chỉ có 2 nguồn, nên dải giá trị quá hẹp để phân biệt các phương pháp. Trường hợp nhiều nguồn (nơi EEC khác số nguồn thô nhiều nhất), chưa được nhãn người phủ. Trên tập dev (52 nhận định, nhãn có hỗ trợ gợi ý), hình ảnh tương tự: EEC đạt 0,44 so với số nguồn thô đạt 0,90, và nhãn cho EEC bằng 1,0 ở 47/52 nhận định.")
H(3, "6.4.2. Độ nhạy với ngưỡng")
P("Dời cả hai ngưỡng nhúng ±0,01 trên 15 câu thuộc tn2_dev (2.142 nhận định, gồm cả nhận định không vào báo cáo):")
T(["Trọng số cạnh nhúng", "|ΔEEC| trung bình", "Nhận định có |ΔEEC| > 0,25", "EEC TB", "EEC ≥ 2"], [
    ["Cosine thô (mặc định)", "0,015", "1,7%", "1,12", "7,6%"],
    ["Co giãn (cos − τ)/(1 − τ)", "0,004", "0,6%", "1,18", "10,1%"],
], cap="Bảng 6.10. Độ nhạy EEC với ngưỡng", widths=[4.5, 3, 4, 2, 2])
P("Dạng co giãn làm EEC nhạy với ngưỡng ít hơn khoảng 3–4 lần, nhưng làm EEC hơi cao hơn. Lựa chọn cuối cùng là giữ dạng thô (cosine_tho), vì hai lý do. Một là hiệu chỉnh trên tn2_dev không cho tín hiệu phân biệt được hai dạng. Hai là dạng thô giữ được tính so sánh với mọi lần chạy đã báo cáo.")
H(2, "6.5. RQ3: Giá trị dự báo của EEC (TN3)")
P("TN3 đặt câu hỏi rằng khi phân biệt nhận định đúng với nhận định sai, việc đếm số bằng chứng độc lập (EEC) có tốt hơn việc đếm số nguồn thô hay không.")
P("Kết quả gồm hai phần, một là thử nghiệm phân biệt đúng/sai cho kết quả âm kèm lý giải rõ ràng (6.5.1–6.5.2), hai là phép đo mức thổi phồng số nguồn trên các lần chạy thật, cho thấy EEC tác động ở đâu (6.5.3).")
H(3, "6.5.1. Thử nghiệm phân biệt đúng/sai")
P("Mỗi nhận định được tìm bằng một lượt Tavily (truy vấn là chính nhận định, 10 kết quả, loại nguồn mạng xã hội như trong tác tử). Với mỗi nguồn, hai đoạn gần nhận định nhất (BGE-M3) được đưa cho mô hình bóc tách để xếp ủng hộ / bác bỏ / không rõ kèm trích dẫn nguyên văn; trích dẫn không khớp văn bản nguồn bị loại. Trích dẫn ủng hộ đi qua đúng bước 4–5 của tác tử để ra EEC. Chỉ số chính là AUC phân biệt đúng/sai của EEC phía ủng hộ so với số nguồn ủng hộ thô, bootstrap ghép cặp theo nhận định.")
P("Ba lần chạy thử 20 nhận định (10 đúng, 10 sai) được thực hiện trước đợt chính, mỗi lần sửa một vấn đề của lần trước: (1) ViFactCheck với cả 9 báo gốc bị chặn như đề cương; (2) ViFactCheck chỉ chặn đúng bài gốc và các bản chép đoạn bằng chứng vàng, prompt lập trường yêu cầu xác định cùng sự việc trước; (3) tin giả có thật, bài Facebook quý 1–2/2020 từ ReINTEL (Le và cộng sự, 2020) mà nhận định đã bị bác bỏ, đối chứng với tin đúng cùng thời kỳ; prompt xử lý bài nhắc lại tin đồn để bác bỏ. Mẫu của lần (3) chưa qua người duyệt.")
T(["Lần chạy thử", "Đúng: có ≥ 1 nguồn ủng hộ", "Đúng: ≥ 2", "Sai: có ≥ 1 nguồn ủng hộ", "Sai: ≥ 2", "AUC số nguồn", "AUC EEC", "Δ AUC"], [
    ["ViFactCheck, chặn cả 9 báo, prompt v1", "4/10", "1/10", "1/10", "0/10", "0,655", "0,655", "0,000"],
    ["ViFactCheck, chặn theo bài gốc, prompt v2", "4/10", "2/10", "0/10", "0/10", "0,700", "0,700", "0,000"],
    ["Tin giả có thật (ReINTEL), prompt v3", "6/10", "4/10", "2/10", "0/10", "0,740", "0,740", "0,000"]
], cap="Bảng 6.11. Ba lần chạy thử TN3 (20 nhận định mỗi lần)", widths=[4.6, 2, 1.3, 2, 1.3, 1.6, 1.6, 1.4])
P("Ở cả ba lần, phía sai không có nhận định nào nhận được sự ủng hộ từ hai nguồn. Các nguồn \"ủng hộ\" hiếm hoi của phía sai gồm ba trường hợp. Một là một lập trường bị xếp nhầm (lần 1). Hai là một nhãn sai của mẫu chưa duyệt, trong đó người phát ngôn Trung Quốc đúng là đã tuyên bố điều được nêu. Ba là một trường hợp thật, khi trang tạp chí của một hãng hàng không chép lại tin đồn \"virus sống trên vải 6–12 giờ\" (lần 3).")
H(3, "6.5.2. Vì sao EEC và số nguồn thô cho cùng thứ hạng")
P("Các nhận định sai hầu như chỉ có 0 nguồn ủng hộ, nên mọi nhận định có ít nhất một nguồn đều xếp trên chúng, bất kể số đếm có được chiết khấu hay không.")
P("EEC chỉ làm giảm số đếm ở phía nhận định đúng. Ví dụ ca COVID-19 số 34 có ba nguồn ủng hộ nhưng hai trong ba nguồn đăng lại cùng một bản tin, nên EEC bằng 2,0. Vì phép chiết khấu chỉ tác động lên một phía, thứ hạng giữa hai phía không đổi và Δ AUC = 0 theo cấu trúc dữ liệu, không phải do mẫu nhỏ.")
P("Nguyên nhân khác nhau theo bộ dữ liệu nhưng cùng dẫn đến một hệ quả. Với ViFactCheck, nhận định sai là bản do người gán nhãn sửa một chi tiết của câu đúng, nên chưa từng được đăng ở đâu. Với tin giả có thật, nơi tin đồn lan truyền và được chép lại là mạng xã hội (đúng loại nguồn mà tác tử loại bỏ theo thiết kế). Trang web chép tin đồn năm 2020 phần lớn đã bị gỡ. Kết quả tìm kiếm chủ yếu là bài bác bỏ hoặc bài lạc đề.")
P("Do đó đợt chính 300 nhận định không được chạy, vì nó chỉ thu hẹp khoảng tin cậy quanh một kết quả đã được xác định bởi cấu trúc dữ liệu. Kết luận cho RQ3 là trong bối cảnh tác tử loại nguồn mạng xã hội, EEC không cải thiện khả năng phân biệt đúng/sai so với số nguồn thô. Giá trị của nó nằm ở chỗ ước lượng có xu hướng thận trọng với các nhận định được nhiều nguồn ủng hộ. Phép thử phân biệt đúng/sai có ý nghĩa đòi hỏi một bộ nhận định sai được nhiều nguồn web phụ thuộc lẫn nhau ủng hộ, hiện chưa có cho tiếng Việt.")
H(3, "6.5.3. Ước lượng của hệ thống về mức thổi phồng số nguồn")
P("Các con số trong mục này là ước lượng của hệ thống, tính từ đồ thị phụ thuộc do chính hệ thống dựng lên, không phải số đo độc lập. Độ chính xác của ước lượng này được đánh giá ở mục 6.4.1. Phần định lượng của RQ3 vì vậy đo mức chênh lệch giữa số nguồn thô và số bằng chứng độc lập trên các lần chạy thực tế. Đây chính là con số mà người đọc sẽ thấy nếu báo cáo chỉ ghi 'N nguồn'. Phần định lượng này được tính trên các nhận định xuất hiện trong báo cáo và có từ hai nguồn trở lên, với ngưỡng θ = 0,5, là những nhận định được giữ lại sau khi hiệu chỉnh. Mức thổi phồng được báo cáo theo hai cách. Một là theo tổng, tức là 1 − ΣEEC / Σsố nguồn, cho biết phần số nguồn trong toàn bộ báo cáo không mang thêm bằng chứng độc lập. Hai là theo nhận định, tức là 1 − EIR trung bình, cho biết một nhận định điển hình mất bao nhiêu phần số nguồn của nó. Cách theo tổng cho kết quả cao hơn, vì các nhận định có nhiều nguồn bị chiết khấu mạnh hơn.")
T(["Đợt", "Nhận định ≥ 2 nguồn", "Số nguồn TB", "EEC TB", "Không độc lập (theo tổng)", "Không độc lập (theo nhận định)", "EEC < 1,5", "Có ≥ 1 cạnh phụ thuộc"], [
    ["phat_lai50 (50 câu, dev)", "737", "3,27", "1,96", "40,2%", "31,1%", "36,2%", "60,7%"],
    ["giu_rieng25_chot (25 câu giữ riêng)", "327", "3,70", "1,96", "47,1%", "36,1%", "42,5%", "65,4%"],
], cap="Bảng 6.12. Số nguồn thô so với EEC (nhận định trong báo cáo; cột EEC và các cột dẫn xuất là ước lượng của hệ thống)", widths=[3.4, 1.8, 1.5, 1.3, 2, 2.2, 1.5, 1.9])
P("Trên phat_lai50, **theo ước lượng của EEC**, 40,2% tổng số nguồn dẫn chứng không mang thêm bằng chứng độc lập (31,1% tính trung bình theo nhận định), và 36,2% nhận định được 'nhiều nguồn' ủng hộ thực chất chỉ tương đương khoảng một nguồn (EEC < 1,5). Tập giữ riêng chạy với cấu hình đã khoá cho kết quả cùng chiều và cao hơn (47,1% theo tổng). "
  "Theo lĩnh vực, mức thổi phồng theo tổng cao nhất ở giáo dục (54,2%) và thấp nhất ở xã hội (31,7%). "
  "Theo loại phụ thuộc, tỷ lệ nhận định có ít nhất một cạnh của từng loại: trùng gần nguyên văn cùng ngôn ngữ 38,6%; cùng nguồn sơ cấp 28,7%; tương đương xuyên ngữ 22,4%; trích dẫn / dẫn lại 19,3%; đăng lại / phân phối lại 8,2%, trùng gần nguyên văn và cùng nguồn sơ cấp chiếm phần lớn.")
FIG("tn3_eec_theo_so_nguon.png", "Hình 6.1. EEC theo số nguồn thô của từng nhận định trong báo cáo (phat_lai50, 737 nhận định; nhóm ≥ 8 gộp các nhận định từ 8 nguồn trở lên)")
P("EEC tăng chậm hơn hẳn so với số nguồn. Có ba mức ứng với số nguồn khác nhau. Một là hai nguồn tương đương trung bình 1,60 bằng chứng độc lập. Hai là ba nguồn tương đương trung bình 1,95. Ba là từ tám nguồn trở lên tương đương trung bình 3,40.")
P("Các con số này phụ thuộc vào θ. Sau hiệu chỉnh, θ được giữ nguyên (mục 6.3). Do đó, bảng và hình là số cuối.")
P("Chiều lệch của ước lượng. Trên chính mẫu duy nhất có nhãn người (33 nhận định hai nguồn), hệ thống ước lượng EEC **cao hơn** nhãn "
  "người (1,30 so với 1,21; 22 nhận định cao hơn, 6 thấp hơn), tức mức thổi phồng theo hệ thống (34,8%) thấp hơn theo nhãn người (39,4%). "
  "Nếu chiều lệch này đúng cho cả tập thì con số 40,2% là ước lượng thận trọng; nhưng chiều lệch **chưa kiểm được cho nhận định từ ba nguồn "
  "trở lên**, và mức chênh trung bình (+0,09) nhỏ hơn nhiều so với sai số từng nhận định (MAE 0,42), nên nó chỉ đúng khi cộng gộp.")
P("Giả thuyết H3, cho rằng AUC của EEC cao hơn AUC của số nguồn thô, **không kiểm định được bằng dữ liệu hiện có**. Trên cả ba lần chạy thử, Δ AUC = 0. Nguyên nhân không phải do mẫu nhỏ mà do cấu trúc dữ liệu. Các nhận định sai hầu như không có nguồn web nào ủng hộ, do đó EEC chỉ chiết khấu phía đúng, trong khi thứ hạng giữa hai phía không đổi. Phép đo thay thế được trình bày ở Bảng 6.12 và Hình 6.1 là mức độ thổi phồng của số nguồn thô, trong đó EEC cho một ước lượng có xu hướng thận trọng, với độ chính xác bị giới hạn theo như mục 6.4.1 đã đo.")

H(2, "6.6. RQ4: EEC làm điều kiện dừng (TN4)")
H(3, "6.6.1. Mô phỏng offline")
P("Nguồn và bằng chứng được nối thêm theo từng vòng, và nhật ký vòng ghi số nguồn, số bằng chứng mới mỗi vòng (khớp tổng ở cả 50/50 câu), "
  "nên trạng thái sau vòng r dựng lại được từ một lần chạy đủ vòng. Mỗi điều kiện dừng chỉ quyết định dừng ở vòng nào; độ phủ EEC và chi phí tính trên trạng thái của vòng đó. "
  "Độ phủ dựng lại khớp giá trị tác tử ghi lúc chạy. Cách này thay cho khoảng 375 lần chạy lại của thiết kế ban đầu. 42 câu lấy từ phat_lai50; 8 câu đã dừng ở vòng 2 khi phát lại "
  "được chạy bù đủ 3 vòng trên cùng snapshot (đợt phat_lai50_du_vong, 0 truy vấn thiếu snapshot).")
T(["Điều kiện dừng", "Vòng TB", "Độ phủ EEC", "Nhánh có EEC ≥ 2", "Truy vấn", "Lượt bóc tách", "Nhận định"], [
    ["Cố định 1 vòng", "1,00", "0,321", "29,7%", "6,5", "23,9", "45,9"],
    ["Cố định 2 vòng", "2,00", "0,429", "49,7%", "13,0", "35,9", "89,2"],
    ["Cố định 3 vòng (trần)", "3,00", "0,474", "56,3%", "19,4", "45,0", "123,1"],
    ["Đủ nguồn mỗi nhánh", "2,28", "0,441", "48,0%", "14,9", "37,7", "96,2"],
    ["Độ liên quan giảm (0,5)", "3,00", "0,474", "56,3%", "19,4", "45,0", "123,1"],
    ["Bão hoà EEC, ngưỡng 0,05 (mặc định)", "2,88", "0,464", "54,4%", "18,7", "43,9", "119,1"],
    ["**EEC chọn nhánh + dừng khi mọi nhánh đủ nguồn, từ vòng 2 (đề xuất)**", "2,50", "0,457", "53,7%", "16,3", "40,4", "106,7"],
], cap="Bảng 6.13. TN4: 50 câu dev, trần 3 vòng (θ = 0,5, giữ sau hiệu chỉnh)", widths=[4.4, 1.5, 1.8, 2.4, 1.6, 2, 1.8])
B(["Độ phủ EEC tăng trung bình +0,108 ở vòng 2 và +0,044 ở vòng 3. Vòng 3 tốn thêm 50% truy vấn và 25% lượt bóc tách so với dừng ở vòng 2.",
   "Với ngưỡng mặc định 0,05, bão hoà EEC dừng ở vòng 2 với 6/50 câu và tiết kiệm 3,9% truy vấn. 'Đủ nguồn' dừng ở vòng 1 với 11 câu và ở vòng 2 với 14 câu. Tiêu chí độ liên quan không lần nào kích hoạt."])
H(3, "6.6.2. So với dừng ngẫu nhiên cùng chi phí")
P("Dừng sớm hơn thì chi phí giảm nhưng độ phủ EEC cũng luôn giảm, nên câu hỏi của RQ4 không phải là dừng sớm có rẻ hơn không, mà là điều kiện dừng có chọn đúng câu để dừng hay không.")
P("Mỗi điều kiện vì vậy được so với hai baseline cùng chi phí. Baseline thứ nhất là dừng ngẫu nhiên ở vòng 2 hoặc vòng 3 sao cho số truy vấn trung bình bằng nhau, tính bằng nội suy tuyến tính giữa 'cố định 2 vòng' và 'cố định 3 vòng'. Baseline thứ hai là cận trên oracle, tức một điều kiện biết trước câu nào được lợi ít nhất từ vòng 3. Ngưỡng bão hoà được quét từ 0,02 đến 0,20 (Hình 6.2).")
FIG("tn4_chi_phi_do_phu.png", "Hình 6.2. Đánh đổi giữa chi phí và độ phủ EEC của các điều kiện dừng sau vòng 2 (50 câu dev). "
    "Baseline cố định 1 vòng (6,5 truy vấn; độ phủ EEC 0,321) nằm ngoài khung hình.")
T(["Quy tắc", "Câu dừng ở vòng 2", "Tiết kiệm truy vấn", "Độ phủ − ngẫu nhiên cùng chi phí (KTC 95%)"], [
    ["Bão hoà EEC, ngưỡng 0,05, cả 50 câu", "6/50", "3,9%", "−0,0043 [−0,0093; −0,0004]"],
    ["Bão hoà EEC, ngưỡng 0,05, tập test", "4/25", "5,2%", "−0,0016 [−0,0050; 0,0014]"],
    ["Đề xuất (EEC chọn nhánh, dừng khi đủ nguồn từ vòng 2), cả 50 câu", "25/50", "16,2%", "+0,0048 [0,0002; 0,0091]"],
    ["Đề xuất, tập test", "16/25", "20,7%", "+0,0029 [−0,0014; 0,0072]"],
    ["Đủ nguồn, cho dừng cả sau vòng 1 (tiêu chí so_nguon cũ), tập test", "6 dừng ở vòng 1, 10 ở vòng 2", "28,2%", "−0,0022 [−0,0140; 0,0096]"],
    ["Đề xuất − bão hoà EEC (ghép cặp), cả 50 câu / tập test", "—", "—", "+0,0093 [0,0020; 0,0174] / +0,0044 [−0,0010; 0,0102]"],
], cap="Bảng 6.14. Lợi ích so với dừng ngẫu nhiên cùng chi phí (bootstrap 2.000 lần theo câu hỏi)", widths=[6, 2.4, 2.4, 5])
B(["**Bão hoà EEC không tốt hơn dừng ngẫu nhiên** ở mọi ngưỡng từ 0,02 đến 0,20 (lợi ích từ −0,007 đến −0,003 trên tập dev); trên cả 50 câu, khoảng tin cậy nằm hẳn dưới 0.",
   "Nguyên nhân: mức tăng độ phủ ở vòng 2 không dự báo mức tăng ở vòng 3 (Spearman ρ = −0,16, p = 0,28). Sáu câu bị dừng vì 'đã bão hoà' lại được lợi từ vòng 3 trung bình +0,080, gấp đôi các câu còn lại (+0,039).",
   "Trong các đặc trưng sau vòng 2, chỉ **tỷ lệ nhánh còn thiếu nguồn** tương quan nhất quán với lợi ích vòng 3 trên cả hai tập (ρ = 0,32 dev; 0,34 test); tỷ lệ nhánh chưa có nhận định EEC ≥ 2 thì không.",
   "Độ lớn của mọi khác biệt đều nhỏ (dưới 0,01 trên thang độ phủ ~0,45), trong khi oracle cho thấy dư địa tối đa chỉ khoảng 0,007–0,013 với trần 3 vòng."])
H(3, "6.6.3. Quy tắc dừng thay thế (khám phá)")
P("Phần này thử tách đôi vai trò của EEC trong vòng lặp. EEC tiếp tục đảm nhiệm việc chọn nhánh cần tìm tiếp và định hướng truy vấn, cụ thể là nhắm vào nguồn độc lập. Quyết định dừng thì dựa trên việc mọi nhánh đã có ít nhất 2 nguồn, và chỉ được xét từ vòng 2 trở đi.")
P("Quy tắc dừng được chọn trên tập dev theo một tiêu chí đặt trước, đó là tối đa lợi ích so với dừng ngẫu nhiên ở cùng mức chi phí, với điều kiện độ phủ phải đạt từ 95% trở lên so với mức cố định 3 vòng. Việc tìm quy tắc được thực hiện trên một lưới gồm hai đặc trưng, một là tỷ lệ nhánh thiếu nguồn, hai là tỷ lệ nhánh chưa có EEC từ 2 trở lên, kết hợp với 8 ngưỡng và vòng tối thiểu là 1 hoặc 2.")
P("Quy tắc thắng là \"không còn nhánh thiếu nguồn, từ vòng 2\". Hai biến thể dựa trên EEC xếp sau quy tắc này.")
B(["Trên tập test, quy tắc đề xuất tiết kiệm 20,7% truy vấn, giữ 95,1% độ phủ của chạy cố định 3 vòng, và hơn dừng ngẫu nhiên +0,0029 (KTC 95% [−0,0014; 0,0072]), cùng chiều với tập dev nhưng chưa có ý nghĩa thống kê trên 25 câu.",
   "Trên cả 50 câu, lợi ích +0,0048 có KTC nằm trên 0, và hơn bão hoà EEC +0,0093 (KTC [0,0020; 0,0174]). Con số trên 50 câu có phần dev đã dùng để chọn quy tắc nên chỉ là tham khảo.",
   "Điều kiện 'từ vòng 2' là then chốt: cùng tín hiệu nhưng cho dừng ngay sau vòng 1 (tiêu chí so_nguon cũ) thì không tốt hơn ngẫu nhiên.",
   "Quy tắc được cài vào tác tử dưới dạng tuỳ chọn (tieu_chi_dung: eec_nhanh_nguon, so_vong_toi_thieu_dung: 2). Theo tiêu chí đặt trước (chỉ đổi mặc định khi cải thiện rõ rệt), cấu hình chính thức **giữ bão hoà EEC**, vì trên tập test khoảng tin cậy còn chứa 0.",
   "Hệ quả thực tế của lựa chọn này: với ngưỡng 0,05, bão hoà EEC chỉ dừng sớm 6/50 câu, nên cấu hình chính thức gần với chạy cố định 3 vòng, tốn hơn khoảng 4% truy vấn so với tối đa nhưng không mất độ phủ đáng kể."])
H(3, "6.6.4. Diễn giải và giới hạn")
P("Với trần 3 vòng (θ giữ nguyên sau khi hiệu chỉnh), giả thuyết H4 ở dạng ban đầu không được ủng hộ, vì tiêu chí bão hoà là một tín hiệu nhìn lại (vòng vừa rồi mang lại lợi ích ít). Trong khi đó, lợi ích của vòng sau lại phụ thuộc vào việc còn nhánh nào thiếu nguồn để truy vấn nhắm vào.")
P("Ở dạng điều chỉnh, trong đó EEC chọn nhánh và việc dừng được thực hiện theo từng nhánh đủ nguồn, kết quả có cải thiện nhỏ. Mức cải thiện này cùng chiều trên cả dev và test, nhưng chưa đủ rõ để đổi cấu hình.")
P("Cần lưu ý rằng tín hiệu dừng đếm nguồn thô nên về nguyên tắc vẫn bị đánh lừa bởi bài đăng lại. EEC đóng vai trò ở khâu chọn nhánh và ở thước đo kết quả.")
B(["Chỉ có một điểm quyết định thực sự (sau vòng 2), nên quy tắc nào cũng chỉ khác nhau ở tập câu dừng sớm.",
   "Đại lượng kết quả (độ phủ EEC) cũng là tín hiệu tác tử dùng để dừng; chưa đo chất lượng báo cáo theo từng điều kiện vì bước 6 chỉ chạy một lần.",
   "Mỗi câu một bản ghi. Phát lại cùng snapshot không hoàn toàn tất định ở bước bóc tách: khi chạy trực tiếp, 8 câu bão hoà ở vòng 2; mô phỏng trên bản chạy bù cho 6 câu.",
   "Kết quả trên 25 câu giữ riêng (mô phỏng trên lần ghi đủ 3 vòng giu_rieng25; θ không đổi nên không cần ghi lại): cố định 2 vòng giữ 90,6% độ phủ của 3 vòng với 66,8% số truy vấn. Bão hoà EEC dừng sớm 6/25 câu, tiết kiệm 8,0% truy vấn, giữ 97,1% độ phủ, so với dừng ngẫu nhiên cùng chi phí −0,0026 (KTC 95% [−0,0111; 0,0055]); quy tắc nhánh đủ nguồn dừng sớm 8/25 câu, tiết kiệm 10,0%, giữ 98,0%, +0,0038 ([−0,0029; 0,0102]). Kết luận trên tập dev được tái lập: cùng thứ tự, cùng chiều, không quy tắc nào hơn ngẫu nhiên có ý nghĩa thống kê."])
H(2, "6.7. Phát hiện bất đồng giữa nguồn")
P("Trên phat_lai50, mỗi báo cáo trung bình có 0,72 mục 'các nguồn không thống nhất' và 0,62 mục 'thông tin đã thay đổi theo thời gian'. "
  "Đánh giá trên 139 cặp với nhãn người gán mù (hai người, κ 5 nhãn 0,21, có ích/không 0,32; 71 cặp vênh theo thang 5 nhãn, trong đó 46 cặp vênh ở trục có ích/không, 50 cặp gồm trọn 46 cặp này được đưa ra thống nhất, số còn lại giữ nhãn người 1). Một cặp là **có ích** khi nhãn chốt là mâu thuẫn hoặc thông tin đã cập nhật.")
T(["Nhóm của hệ thống", "Số cặp", "Có ích", "Đúng là mâu thuẫn"], [
    ["Mục 'các nguồn không thống nhất'", "51", "49,0% [35,3–62,7]", "43,1% [29,4–56,9]"],
    ["Mục 'thông tin đã thay đổi theo thời gian'", "44", "43,2% [29,5–56,8]", "40,9% [27,3–54,5] (đúng là cập nhật: 1/44)"],
    ["Bị lượt kiểm phạm vi loại", "44", "45,5% [31,8–59,1]", "40,9% [27,3–54,5]"],
], cap="Bảng 6.15. Bất đồng theo nhãn người (phat_lai50)", widths=[6, 1.6, 3.6, 4.6])
P("Ba kết luận, giống nhau khi chấm riêng theo từng người gán. (1) Khoảng **46%** số cặp được in là đáng báo cho người đọc, thấp hơn nhiều so với 83% nếu dùng nhãn có hỗ trợ gợi ý của mô hình, cho thấy nhãn có gợi ý làm kết quả trông tốt gần gấp đôi. "
  "(2) **Lượt kiểm phạm vi không phân biệt được**: cặp bị loại có ích 45,5%, cặp giữ lại 46,3%; tắt lượt này giữ nguyên độ chính xác (46,0%) và in thêm 20 cặp có ích. "
  "(3) Người gán gần như không thấy cặp nào là 'thông tin đã cập nhật' (người 1 dùng nhãn này 2 lần, người 2 dùng 6 lần); 18/44 cặp hệ thống xếp vào mục này là mâu thuẫn thật. "
  "Cấu hình chính thức vì vậy **tắt lượt kiểm phạm vi** và **gộp hai mục** (vẫn ghi loại và bên mới hơn trong mục chung); cả hai giữ dạng tuỳ chọn cấu hình.")
H(2, "6.8. Kiểm số liệu của câu báo cáo")
P("Phép đo này được lặp lại ba lần trên cùng đợt phat_lai50, nên các con số dưới đây phải đọc theo đúng thứ tự thời gian. **Lần đầu** (bộ kiểm trước khi sửa): 25/1.837 câu (1,4%) chứa số không có trong trích dẫn của câu; đọc tay 27 cờ của 25 câu này cho bảng sau.")
T(["Loại", "Số cờ", "Ví dụ"], [
    ["Báo nhầm (số viết bằng chữ trong trích dẫn tiếng Anh, chú thích dính vào số)", "6", "'nine-day' → 9 ngày; 'fourth quarter' → quý 4"],
    ["Thêm ngữ cảnh không có trong trích dẫn (số hiệu văn bản, tháng phát hành, năm tầm nhìn)", "10", "'Nghị định 52/2013'; 'tầm nhìn 2045'"],
    ["Số liệu không có căn cứ", "9", "Biểu thuế '5%, 10%, 20%, 28%, 35%'; '4 tội danh'"],
    ["Không xác định (câu tóm tắt)", "2", "—"],
], cap="Bảng 6.16. Phân loại cờ số liệu", widths=[8, 1.5, 7])
P("Cả 9 trường hợp không có căn cứ đều là câu thuật lại bất đồng, tức là câu chỉ trích bằng chứng của một bên rồi lấy số của bên kia từ mô tả bất đồng. Bộ kiểm đã được sửa để nhận số viết bằng chữ tiếng Anh.")
P("**Sửa: câu thuật lại bất đồng trích cả hai bên** (report.bat_dong_trich_hai_ben). Nguyên nhân gốc là khối bất đồng trong prompt chỉ in mô tả, còn bộ lọc câu chỉ chấp nhận id bằng chứng của chính mục (bằng chứng bên kia thường thuộc mục khác nên câu không thể trích được nó). Bản sửa có hai lớp. Lớp (1) là hậu kiểm tất định, theo đó câu trích một bên của bất đồng mà chứa con số chỉ có trong trích dẫn bên kia thì được thêm id bên kia, không sửa chữ. Lớp (2) là khối bất đồng in id và trích dẫn của cả hai bên, và cho phép trích chúng. **Lần hai** (sau khi bộ kiểm được sửa để nhận số viết bằng chữ tiếng Anh, trước khi áp bản sửa): 21/1.837 câu.")
P("Ở lần thứ ba, lớp (1) được áp dụng offline lên các lần chạy đã lưu. Trên phat_lai50, 12 câu được bổ sung trích dẫn, nên số câu bị cờ còn 11/1.837 (0,6%). Trên giu_rieng25, số cờ giảm từ 6 xuống 4 (3 câu). Không có câu nào bị bỏ. Bảng 6.2 và Bảng 6.19 ghi con số của trạng thái hiện tại (11 câu). Bảng 6.16 phân loại 27 cờ của lần đo đầu. Lớp (2) chỉ có tác dụng ở lần chạy mới. Trên đợt chốt giu_rieng25_chot (cả hai lớp, bước 6 viết mới), có 8/827 câu thân bài (1,0%) bị cờ, trong đó chỉ 2 câu thuật lại bất đồng. Con số này thấp hơn so với 9/27 cờ của phat_lai50 trước khi sửa, vốn là câu bất đồng.")
P("Tổng số cờ không giảm so với 4/862 sau lớp (1) offline; với số đếm nhỏ như vậy khác biệt nằm trong dao động giữa hai lần viết. Sáu câu còn lại lấy số ngoài trích dẫn từ tiêu đề nguồn hoặc kiến thức chung ('15 nhóm ngành nghề', 'năm 2030', mức phạt của CRA), là loại lỗi bản sửa không nhắm tới.")

H(2, "6.9. Báo cáo song ngữ")
P("Mỗi câu của báo cáo được viết song song hai bản Việt và Anh trong cùng một lượt gọi mô hình, dùng chung danh sách id bằng chứng. Ba phép đo offline được thực hiện trên toàn bộ câu của hai đợt (danh_gia/song_ngu.py):")
B(["**Bảo toàn trích dẫn**, dấu trích dẫn của bản Việt và bản Anh của từng câu trong tệp Markdown xuất ra.",
   "**Bảo toàn số liệu**, mọi con số của bản này phải có ở bản kia, sau chuẩn hoá (hai quy ước dấu thập phân, ngày tháng, tên tháng và số bằng chữ tiếng Anh, quy đổi nghìn/triệu/tỷ). Mọi cặp lệch được đọc tay.",
   "**Bám bảng thuật ngữ**, mỗi lần một thuật ngữ trong bảng (45 thuật ngữ phương pháp và 1.002 thuật ngữ lĩnh vực được phép vào prompt) xuất hiện ở bản Việt, bản Anh của cùng câu có dùng từ tương ứng không (từ chính, từ thay thế hoặc chữ viết tắt; so sau khi đưa về gốc từ). Các lần không khớp được lấy mẫu và phân loại bằng mô hình suy luận; tác giả đọc kiểm 32 nhãn, đồng ý 25/31 (một ca không kết luận được), và sửa 6 nhãn lỗi mô hình gắn quá tay."])
T(["Phép đo", "phat_lai50", "giu_rieng25"], [
    ["Câu (cặp Việt–Anh)", "1,837".replace(",", "."), "862"],
    ["Trích dẫn khớp giữa hai bản", "1,837/1,837 (100%)".replace(",", "."), "862/862 (100%)"],
    ["Câu có số; số khớp hai chiều (tự động)", "1,210/1,237 (97,8%)".replace(",", ".", 2), "537/547 (98,2%)"],
    ["Cặp lệch số sau đọc tay: lệch thật / tương đương / bộ đo báo nhầm", "5 / 1 / 21", "1 / 5 / 4"],
    ["Lần xuất hiện thuật ngữ; khớp bảng tự động", "8.570; 80,6%", "3.995; 76,9%"],
    ["Mẫu lần không khớp: tương đương / bảng sai nghĩa / bỏ sót hoặc dịch sai", "75,7% / 24,3% / 0,0% (n = 144)", "62,0% / 36,0% / 2,0% (n = 50)"],
], cap="Bảng 6.17. Nhất quán song ngữ của thân báo cáo", widths=[7.5, 4.2, 4.2])
P("**Trích dẫn** được bảo toàn hoàn toàn nhờ cách dựng báo cáo, vì hai bản dùng chung id bằng chứng nên mỗi trích dẫn ở bản Anh trỏ về đúng mẩu bằng chứng của bản Việt.")
P("Về số lệch, bộ đo tự động báo nhầm một số cách viết số (số La Mã 'khóa XV' thành '15th', '1 lần/năm' thành 'once', '2/3' thành 'two-thirds', ngày dạng '29.6'). Loại các ca này ra, chỉ còn 5 câu trên phat_lai50 và 1 câu trên giu_rieng25 lệch thật. Phần lớn là bản Anh lược một số hiệu văn bản hoặc mốc thời gian ('Nghị định 52/2013', 'tháng 12/2027'), thêm một ca bản Anh ghi ngày ban hành không có ở bản Việt. Riêng phần tóm tắt có một ca bản Anh thêm chi tiết ('RSA-2048').")
P("Tỷ lệ khớp bảng thuật ngữ tự động là 80,6%, nhưng con số này đánh giá thấp chất lượng thực. Trong mẫu 144 lần không khớp của đợt phat_lai50, không có lần nào là dịch sai hay bỏ sót. Khoảng ba phần tư số lần là cách dịch tương đương ('impact' cho 'tác động', 'took effect' cho 'có hiệu lực thi hành').")
P("Khoảng một phần tư còn lại là những lần bảng thuật ngữ chọn sai nghĩa cho ngữ cảnh, trong khi bản tiếng Anh dịch đúng. Chẳng hạn, bảng ghi 'reform' cho 'đổi mới [sáng tạo]', trong khi nghĩa đúng là innovation. Một ví dụ khác là bảng ghi 'loophole' cho 'lỗ hổng', đúng ra phải là vulnerability. Tương tự, bảng ghi 'retrieve' cho 'truy xuất [nguồn gốc]', đúng ra phải là traceability. Ngoài ra còn có trường hợp ghi 'suspect' cho 'đối tượng', và 'quota' cho 'chỉ tiêu'. Ước tính khoảng 4,7% số lần xuất hiện thuật ngữ trên phat_lai50 rơi vào trường hợp này.")
P("Bảng thuật ngữ được chèn thẳng vào prompt, nên một mục sai nghĩa có thể kéo bản dịch sai theo. Trong mẫu đã kiểm, mô hình đều bỏ qua các mục sai nghĩa và dịch đúng, nhưng vẫn cần kiểm tra để bảo đảm lỗi này không lặp lại ở các câu khác.")
P("Bảng thuật ngữ đã được sửa thành bản v2 (data/glossary/thuat_ngu_linh_vuc_v2.json, bản cũ giữ nguyên). 82 thuật ngữ mà bản Anh dùng từ của bảng dưới một nửa số lần được đem ra phân loại và duyệt lại, kết quả là ba việc. Một là sửa nghĩa 26 mục, trong đó 3 mục dịch sai hẳn (bảng ghi 'Giảm phát' là Inflation, 'Luật hình sự' là Civil law, 'Tòa dân sự' là Criminal court). Hai là bỏ khỏi prompt 22 mục đa nghĩa. Ba là thêm hoặc sửa 20 cụm cố định ('đổi mới sáng tạo' = innovation, 'có hiệu lực thi hành' = take effect).")
P("Cách khớp cũng được sửa theo hai điểm. Một là chỉ giữ cụm dài nhất, theo đó 'thị trường quốc tế' không còn kéo theo cách hiểu 'trường quốc tế' nghĩa là international school. Hai là 'Điều/Điểm/Khoản' chỉ khớp khi có số hiệu, theo đó 'điều kiện' không còn bị chú thích là 'Article'.")
P("Trên câu tiếng Việt của hai đợt, số dòng thuật ngữ chèn vào prompt giảm từ 14.987 xuống 13.362.")
P("Bảng v2 dùng cho các lần chạy từ đợt giu_rieng25_chot.")
P("**Đối chiếu điểm mô hình chấm dịch với điểm người.** Mẫu cố định (data/nhan/cham_dich_mau.json): 10 câu hỏi phat_lai50 (20%, 2 câu/lĩnh vực), mỗi câu hỏi 5 câu ngẫu nhiên và đoạn tóm tắt, cộng 5 câu lệch số thật đã biết để thang điểm có phương sai (báo cáo tách riêng), 65 mục. Người và mô hình chấm (Gemini, khác hãng với mô hình viết) dùng chung thang: đúng nghĩa 1–5, tự nhiên 1–5, một nhãn lỗi chính; người chấm mù. Chỉ số: Spearman (KTC bootstrap), κ trọng số bậc hai, tỷ lệ lệch ≤ 1 điểm, độ lệch trung bình mô hình − người, và mức trùng khi phát hiện lỗi đáng kể (đúng nghĩa ≤ 3). Kết quả dưới đây (một người chấm; mô hình gemini-3.8-flash, 65 lượt, 40,6 nghìn token vào).")
T(["Chỉ số", "Đúng nghĩa, 65 mục", "Đúng nghĩa, 60 mục ngẫu nhiên", "Tự nhiên, 65 mục", "Tự nhiên, 60 mục ngẫu nhiên"], [
    ["Spearman ρ [KTC 95%]", "0,68 [0,48; 0,82]", "0,55 [0,29; 0,74]", "0,33 [0,11; 0,53]", "0,33 [0,06; 0,56]"],
    ["κ trọng số bậc hai", "0,65", "0,45", "0,17", "0,16"],
    ["Trùng điểm / lệch ≤ 1 điểm", "71% / 95%", "70% / 95%", "37% / 94%", "32% / 93%"],
    ["Điểm TB người / mô hình", "4,38 / 4,69", "4,52 / 4,83", "4,11 / 4,77", "4,08 / 4,80"],
], cap="Bảng 6.18. Điểm mô hình chấm dịch so với điểm người", widths=[4.2, 3.2, 3.6, 3.0, 3.4])
P("Về **đúng nghĩa**, mô hình chấm khớp người ở mức vừa (κ bậc hai 0,65; 0,45 khi bỏ 5 câu lệch số đã biết) và gần như không lệch quá 1 điểm, nhưng **dễ dãi hơn** có hệ thống. Người thấy lỗi đáng kể (đúng nghĩa ≤ 3) ở 12 mục, mô hình chỉ thấy 6, đều nằm trong số người đã thấy; cả hai đều bắt được 5 câu lệch số đã biết (điểm TB 2,8 và 3,0).")
P("Phần bỏ sót tập trung ở **đoạn tóm tắt**: điểm TB của người 3,70 so với mô hình 4,70; 4/6 mục mô hình bỏ sót là tóm tắt, chủ yếu bản Anh **thêm chi tiết** không có ở bản Việt (thêm chủ thể 'the Party's', thêm mốc 'in the first nine months', thêm 'independent oversight') hoặc thu hẹp nghĩa; hai mục còn lại là câu mất tên riêng ('Theo ADB' → 'the bank') và thuật ngữ dễ hiểu sai ('chủ quản nền tảng' → 'platform managing agency').")
P("Về **tự nhiên**, mô hình gần như không phân biệt (κ 0,17; không mục nào dưới 4 điểm, trong khi người cho 9 mục ≤ 3). Hệ quả: điểm mô hình chấm dịch chỉ dùng được như **bộ lọc thô ở mức câu**, mục mô hình chấm thấp gần như chắc có lỗi, nhưng mục mô hình chấm cao chưa chắc đúng; không dùng được cho đoạn tóm tắt hay độ tự nhiên.")
P("Vì vậy luận văn không báo cáo điểm dịch do mô hình chấm trên toàn bộ báo cáo; số liệu song ngữ chính là các phép đo tự động ở Bảng 6.17 (trích dẫn, số liệu, thuật ngữ). Phát hiện phụ (bản Anh của tóm tắt có xu hướng thêm chi tiết), được ghi vào hướng phát triển.")

H(2, "6.10. Kết quả trên tập giữ riêng")
P("Cả 25 câu đã được ghi đủ 3 vòng vào snapshot riêng (đợt giu_rieng25) trước khi khoá cấu hình, rồi chỉ được chạy lại một lần với cấu hình đã khoá (đợt giu_rieng25_chot). Cấu hình đó gồm θ = 0,5, lọc phần thừa, khôi phục chữ â, bảng thuật ngữ v2, câu bất đồng trích hai bên, tắt lượt kiểm phạm vi và gộp mục bất đồng.")
P("Báo cáo của tập này không được đọc trong lúc phát triển, nên dưới đây chỉ là số tổng hợp. Cột dev được tính lại bằng cùng một hàm trên trạng thái hiện tại của phat_lai50, tức sau khi đã áp các sửa offline.")
T(["Chỉ số (trung bình mỗi câu hỏi)", "phat_lai50 (dev)", "giu_rieng25_chot"], [["Câu trong báo cáo", "36,7", "33,1"], ["Nhận định trong báo cáo / tổng nhận định", "34,0 / 117,2", "30,8 / 100,4"], ["Bằng chứng", "162,3", "148,3"], ["Nguồn thu thập / nguồn được trích", "135,0 / 24,6", "127,1 / 21,9"], ["EEC trung bình (nhận định trong báo cáo), số của hệ thống", "1,41", "1,39"], ["Tỷ lệ nhận định EEC ≥ 2 / Cov@EEC≥3", "25,6% / 6,9%", "21,6% / 5,8%"], ["Tỷ lệ nhận định đơn nguồn", "56,5%", "56,8%"], ["EIR có trọng số (ΣEEC/ΣN), ước lượng của hệ thống", "0,731", "0,683"], ["Nguồn không mang thêm bằng chứng độc lập (nhận định ≥ 2 nguồn trong báo cáo)", "40,2%", "47,1%"], ["Trích dẫn bị loại (không nguyên văn)", "7,4", "8,6"], ["Câu có số liệu không có trong trích dẫn", "11/1.837 (0,6%)", "8/827 (1,0%)"], ["Nhánh chưa trả lời được", "0,42", "0,64"], ["Cặp bất đồng in ra", "1,90", "1,96"], ["Số vòng tìm kiếm", "2,84 (8 câu dừng ở vòng 2)", "2,64 (9 câu dừng ở vòng 2)"], ["Claude (USD) / thời gian (phút)", "0,209 / 13,6", "0,193 / 13,6"]], cap="Bảng 6.19. Tập giữ riêng so với tập dev", widths=[7.2, 4.3, 4.3])
P("Trên tập giữ riêng, các chỉ số chính giữ ở cùng mức với tập dev. Một là EEC trung bình đạt 1,39, trong khi tập dev đạt 1,41. Hai là tỷ lệ đơn nguồn đạt 56,8%, trong khi tập dev đạt 56,5%. Ba là chi phí và thời gian xử lý mỗi câu ở mức tương đương giữa hai tập. Không có dấu hiệu cho thấy tác tử chỉ hoạt động tốt trên các câu đã được dùng để chỉnh.")
P("Mức thổi phồng số nguồn theo ước lượng của hệ thống lại cao hơn trên tập giữ riêng, với 47,1% số nguồn của nhận định nhiều nguồn không mang thêm bằng chứng độc lập so với 40,2% ở dev. Điều này phù hợp với động cơ của luận văn, vì chủ đề của tập giữ riêng là văn bản pháp quy và chính sách mới ban hành, loại nội dung được nhiều trang đăng lại.")
P("Hai chỉ số kém hơn so với tập dev. Một là số nhánh chưa trả lời được, với tỷ lệ 0,64 nhánh mỗi câu so với 0,42 nhánh mỗi câu của dev. Hai là tổng số nhận định thấp hơn khoảng 14%, một phần vì có 9/25 câu dừng ở vòng 2.")
P("Tỷ lệ câu lệch số tăng từ 0,6% lên 1,0%. Tuy nhiên, mức tăng này chỉ dựa trên 8 câu bị cờ trong tổng số 827 câu thân bài, nên chưa đủ để kết luận có khác biệt thật (mục 6.8).")
H(2, "6.11. Phân tích lỗi")
P("Bảng 6.20 xếp các lỗi quan sát được trên phat_lai50 theo bước của tác tử. Các con số lấy từ những mục trước và từ nhật ký sự cố (docs/NHAT_KY_SU_CO.md).")
T(["Bước", "Lỗi", "Quy mô (phat_lai50)", "Đã xử lý"], [
    ["Tìm kiếm", "Nhánh không tìm được nguồn trả lời; truy vấn con tiếng Anh cho chính sách Việt Nam hầu như không có kết quả", "21/326 nhánh (6,4%); Giáo dục 1,3 nhánh/câu", "Chưa"],
    ["Văn bản nguồn", "API tìm kiếm trả văn bản tiếng Việt mất chữ â/Â ('tư nhn', 'ngn sách')", "442 nguồn có bằng chứng bị lỗi; tải lại sửa được 275 (62%); 476/3.230 bằng chứng trong báo cáo (14,7%) vẫn mang lỗi", "Tải lại + khôi phục trên văn bản: còn 1/3.230 (mục 3.1)"],
    ["Bóc tách", "Trích dẫn không đúng nguyên văn bị loại", "7,4 trích dẫn/câu hỏi (Bảng 6.2)", "Prompt chat2 + so khớp nới lỏng"],
    ["Bất đồng", "Cặp 'không thống nhất' thật ra là thông tin đã cập nhật, khác phạm vi hoặc hai sự kiện khác nhau", "Theo nhãn người, 46% cặp in ra là có ích (mục 6.7)", "Chưa: gộp chủ đề giảm số mục trùng, nhưng lượt kiểm phạm vi không phân biệt được nên đã tắt"],
    ["Viết báo cáo", "Câu chứa số không có trong trích dẫn", "25/1.837 câu lúc đo đầu; 11/1.837 (0,6%) ở trạng thái hiện tại sau khi câu bất đồng trích cả hai bên", "Một phần (mục 6.8)"],
    ["Song ngữ", "Bản Anh lược số hiệu văn bản hoặc mốc thời gian", "5 câu", "Chưa"],
    ["Song ngữ", "Bảng thuật ngữ lĩnh vực chọn sai nghĩa (3 mục dịch sai hẳn: Giảm phát = Inflation, Luật hình sự = Civil law, Tòa dân sự = Criminal court)", "≈ 4,7% lần xuất hiện thuật ngữ", "Bảng v2 (mục 6.9)"],
    ["Đánh giá", "Phát lại cùng snapshot không hoàn toàn tất định ở bước bóc tách", "Số câu dừng ở vòng 2: 8 khi phát lại, 6 khi mô phỏng trên bản chạy bù", "Ghi thành giới hạn"],
], cap="Bảng 6.20. Lỗi theo bước của tác tử", widths=[2.2, 6.2, 4.6, 3.2])
P("Có ba quan sát được rút ra từ bảng.")
P("Thứ nhất, lỗi có ảnh hưởng rộng nhất tới người đọc không nằm ở phần suy luận mà ở chất lượng văn bản đầu vào. Trước khi có bộ khôi phục, 14,7% bằng chứng được trích hiển thị chữ bị mất dấu, do nhiều trang không tải lại được. Khôi phục trực tiếp trên văn bản đưa con số này về gần 0.")
P("Thứ hai, các lỗi của bước viết báo cáo đều khu trú và dò được. Bộ kiểm số liệu bắt được câu lệch. Gần một nửa số câu lệch này có chung một nguyên nhân cấu trúc (câu thuật lại bất đồng không được phép trích bằng chứng bên kia), và các câu này đã được sửa.")
P("Thứ ba, các thành phần dựng sẵn (bảng thuật ngữ, danh sách miền) cũng cần được đánh giá như mọi thành phần khác. Bảng thuật ngữ đã duyệt vẫn chứa mục sai nghĩa, lỗi này chỉ lộ ra khi so với cách dịch thực tế.")
P("Theo nhãn người, phần đánh giá bằng chứng có hai lỗi lớn nhất. Một là phát hiện phụ thuộc ở mức cặp không vượt dự đoán hằng, với MCC ≈ 0 (mục 6.3). Dù vậy, EEC vẫn đúng hơn số nguồn thô ở mức nhận định, chủ yếu vì nó đoán thấp hơn số nguồn thô (mục 6.4.1). Hai là hơn một nửa số cặp bất đồng được in không phải mâu thuẫn thật, chủ yếu thuộc hai loại 'chỉ chi tiết hơn' và 'khác phạm vi'. Lượt kiểm phạm vi bằng mô hình không lọc được các cặp này (mục 6.7). Cả hai lỗi này là hướng cải thiện chính của tác tử.")

# ---------------------------------------------------------------- chương 7
H(1, "Chương 7. Kết luận")
H(2, "7.1. Tổng kết")
P("Luận văn xây dựng một tác tử nghiên cứu sâu tiếng Việt, chạy từ đầu đến cuối trên 75 câu hỏi thuộc 5 lĩnh vực. Snapshot được đóng băng, cho phép phát lại toàn bộ thực nghiệm.")
P("Nhãn người xác nhận vấn đề đặt ra, độc lập với bộ phát hiện của hệ thống. Trong các cặp nguồn mà tác tử dùng làm bằng chứng, 85,6% là phụ thuộc (154/180 cặp test). Bên cạnh đó, 78,8% nhận định được dẫn hai nguồn thực chất chỉ tương đương một nguồn (26/33).")
P("Theo số liệu của hệ thống, 40,2% tổng số nguồn không mang thêm bằng chứng độc lập trên tập dev, và con số này là 47,1% trên tập giữ riêng chạy một lần với cấu hình đã khoá, nơi các chỉ số vận hành chính giữ ở cùng mức với dev.")
P("Về RQ4, với trần 3 vòng, dừng theo bão hoà EEC không tốt hơn dừng ngẫu nhiên cùng chi phí. Khi tách vai trò, EEC chọn nhánh, còn việc dừng được thực hiện khi mọi nhánh đủ nguồn từ vòng 2, cách làm này tiết kiệm khoảng 20% truy vấn. Lợi ích thu được là nhỏ, cùng chiều trên cả dev và test, nhưng không có ý nghĩa thống kê. Vì vậy cấu hình chính thức không đổi.")
P("Đối với RQ3, EEC không phân biệt đúng/sai tốt hơn số nguồn thô khi nguồn mạng xã hội bị loại. Nguyên nhân là nhận định sai hầu như không có nguồn web ủng hộ. Phần dùng được của EEC là một ước lượng có xu hướng thận trọng về mức thổi phồng số nguồn, trong giới hạn độ chính xác đã đo ở mục 6.4.1.")
P("Đối với RQ1, việc mất chữ â không làm bóc tách kém đi, nhưng làm hỏng phần hiển thị cho người đọc. Việc khôi phục trên văn bản đã sửa khắc phục gần hết vấn đề này. Lợi ích của việc truy cập trực tiếp đến từ nội dung. Việc lọc phần thừa trước khi cắt cửa sổ giúp lấy lại khoảng 54% lợi ích đó mà không cần tải lại.")
P("Kết quả của RQ2 cho thấy kết luận âm ở cả hai mức đánh giá, gồm mức từng cặp nguồn và mức nhận định.")
P("Ở mức từng cặp nguồn, hệ thống không vượt được dự đoán hằng số \"mọi cặp phụ thuộc\" (MCC ≈ 0) trên mẫu có 86% cặp phụ thuộc. Hai người gán cũng có mức đồng thuận thấp, với hệ số kappa nhị phân là 0,07.")
P("Ở mức nhận định, EEC có sai số thấp hơn so với việc chỉ đếm số nguồn thô, với MAE là 0,42 so với 0,79. Tuy nhiên, EEC vẫn không vượt được baseline hằng số 1,0, vốn có MAE là 0,21, trên 33 nhận định của tập test mà đều có hai nguồn.")
P("Ba số đo chẩn đoán này đi kèm kết luận âm, nhưng vẫn là phần đóng góp dùng được cho công trình sau. Một là bộ phát hiện bắt được 61,0% quan hệ phụ thuộc mà người gán xác nhận, trong đó cao nhất ở mức đăng lại nguyên văn (76,7%) và thấp nhất ở mức dẫn lại có ghi nguồn (54,4%). Hai là các tín hiệu dựa trên nguồn gốc sạch hơn hẳn, nhưng có chặn trên 0,54 vì 58% cặp phụ thuộc là cặp xuyên ngữ. Ba là mô phỏng (mục 4.8) cho biết bộ phát hiện phải đạt độ nhạy khoảng 0,8, với độ đặc hiệu từ 0,6 trở lên, thì EEC mới tốt hơn dự đoán hằng số.")
P("Phát hiện bất đồng có ích ở khoảng 46% số cặp được in theo nhãn người; lượt kiểm phạm vi bằng mô hình không cải thiện con số này nên đã được tắt.")
P("Bảng 7.1 gom bốn giả thuyết của Bảng 1.1 về một chỗ. Không giả thuyết nào được ủng hộ đầy đủ, và mỗi kết luận đều kèm bằng chứng và mục đo. Đóng góp của luận văn vì vậy không nằm ở việc xác nhận bốn giả thuyết này, mà ở bốn thứ đã làm được trên đường đi. Đó là phép đo xác nhận vấn đề có thật bằng nhãn người, một hệ thống chạy được đầu cuối và tái lập được, một bộ dữ liệu có nhãn, và một đặc tả định lượng cho công trình sau (mục 4.8).")
T(["Giả thuyết", "Kết luận", "Bằng chứng chính", "Mục"], [
    ["H1: Tiền xử lý đặc thù tiếng Việt và truy cập trực tiếp cho độ bao phủ bằng chứng cao hơn",
     "Ủng hộ một phần",
     "Tải lại trực tiếp cho thêm khoảng 15% bằng chứng và giảm tỷ lệ trích dẫn bị loại từ 6,3% xuống 1,1%; lọc phần thừa lấp khoảng 54% khoảng cách đó mà không cần tải lại. Khôi phục chữ â chỉ sửa phần hiển thị cho người đọc",
     "3.1"],
    ["H2: Hai ngưỡng tốt hơn một ngưỡng, rõ nhất ở cặp xuyên ngữ",
     "Không ủng hộ",
     "F1 xuyên ngữ 0,90 so với 0,91 của một ngưỡng chung; MCC ≈ 0 trên mẫu 86% phụ thuộc, tức không vượt dự đoán hằng",
     "6.3"],
    ["H3: AUC của EEC cao hơn của số nguồn thô",
     "Không kiểm định được bằng dữ liệu hiện có",
     "Δ AUC = 0 ở cả ba lần chạy thử, do cấu trúc dữ liệu: nhận định sai hầu như không có nguồn web ủng hộ nên thứ hạng hai phía không đổi, bất kể cỡ mẫu. Cần một bộ nhận định sai được nhiều nguồn web phụ thuộc lẫn nhau ủng hộ, hiện chưa có cho tiếng Việt",
     "6.5"],
    ["H4: Dừng theo EEC cho chất lượng cao hơn dừng theo số vòng cố định, cùng ngân sách",
     "Không ủng hộ ở dạng ban đầu; biến thể có lợi ích nhỏ, không có ý nghĩa thống kê",
     "Bão hoà EEC không hơn dừng ngẫu nhiên cùng chi phí ở mọi ngưỡng đã quét. Biến thể có lợi ích nhỏ **không dùng EEC để dừng** mà dùng số nguồn thô (EEC chỉ chọn nhánh, điều kiện dừng là mọi nhánh đủ nguồn); biến thể này tiết kiệm 20,7% truy vấn trên tập test với lợi ích +0,0029 độ phủ, khoảng tin cậy [−0,0014; 0,0072] chứa 0",
     "6.6"],
], cap="Bảng 7.1. Kết luận cho bốn giả thuyết", widths=[4.2, 2.8, 6.2, 0.9])
P("Ba kết luận âm có ba nguyên nhân khác nhau. Cả ba đều đã được đo trong quá trình thực nghiệm và đều có số liệu đi kèm.")
P("Một là H2 không được ủng hộ do bộ phát hiện phụ thuộc, với độ nhạy chỉ đạt 0,61 và độ đặc hiệu đạt 0,42, trong khi mô phỏng ở mục 4.8 cho biết cần khoảng 0,8 và 0,6. Hai là H3 không kiểm định được vì cấu trúc dữ liệu, do nhận định sai hầu như không có nguồn web ủng hộ nên ngay cả một bộ phát hiện hoàn hảo cũng cho Δ AUC = 0. Ba là H4 không được ủng hộ do tiêu chí bão hoà chỉ nhìn lại vòng vừa qua, trong khi lợi ích của vòng sau lại nằm ở phần chưa quan sát được.")
P("Phần đóng góp dùng được của luận văn vì vậy tập trung ở việc xây dựng hệ thống, bộ dữ liệu có nhãn và các số chẩn đoán này. Đóng góp đó chưa nằm ở việc xác lập EEC như một thước đo đã được kiểm chứng.")
H(2, "7.2. Giới hạn và các mối đe dọa đến tính hợp lệ")
B(["**Người gán thứ nhất là tác giả luận văn**, người thứ hai là một đồng nghiệp không tham gia xây dựng hệ thống. Người gán thứ nhất biết giả thuyết nghiên cứu, nên nhãn của người này có thiên lệch kỳ vọng; mọi cặp mà hai người không thống nhất đều giữ nhãn của người thứ nhất, nên các tỷ lệ báo cáo là **chặn trên lạc quan**. Vòng gán sau nên để người ngoài gán toàn bộ.",
   "**Ranh giới cần thông tin về nguồn gốc mà phiếu không cung cấp.** Đồng thuận giữa hai người chỉ đạt κ 0,073 ở ngưỡng D2+ và 0,120 trên thang năm mức; nó lên 0,295 ở đúng ngưỡng D3+, tức ngưỡng tách \"có dấu vết nguồn gốc quan sát được\" khỏi \"suy ra từ nội dung\" (mục 6.3.3). Vì phiếu chỉ có trích dẫn và phần đầu trang, người gán không có căn cứ để phân biệt D1 với D2, đây là giới hạn của thiết kế phiếu, không phải của người gán. Hai mô hình ngôn ngữ nhận đúng lượng thông tin ấy cũng không quyết được: cả hai dồn hơn 85% số cặp vào D2 và giống nhau hơn hẳn so với giống người (mục 6.3.3). Mọi kết luận ở mức cặp vì vậy phải đọc kèm điều kiện: chúng đúng với định nghĩa D2+ mà luận văn chọn.",
   "**Phiếu gán nhãn không mang bằng chứng nguồn gốc.** Người gán chỉ thấy trích dẫn và 600 ký tự đầu trang, nên không thể kiểm bài B có ghi nguồn bài A hay có trùng câu chữ hay không, hai điều kiện định nghĩa của D3 và D4. Đây nhiều khả năng là nguyên nhân chính của κ thấp, và là chỗ phải sửa đầu tiên nếu tổ chức vòng gán mới.",
   "Các tỷ lệ tính từ nhãn người (85,6% cặp phụ thuộc; 78,8% nhận định hai nguồn tương đương một nguồn) có ba giới hạn: κ nhị phân giữa hai người gán chỉ 0,07 và những cặp không đưa ra thống nhất giữ nhãn người 1; mẫu 400 cặp được rút phân tầng theo cosine từ các cặp cùng ủng hộ một nhận định nên không đại diện cho mọi cặp nguồn tác tử dùng; và quy ước tính D2 là phụ thuộc làm tỷ lệ này cao lên. Dù vậy, kết luận định tính không phụ thuộc vào chỗ đặt ngưỡng: trên 180 cặp test, tỷ lệ phụ thuộc là 98,3% ở ngưỡng D1+, 85,6% ở D2+, 48,3% ở D3+ và 16,7% nếu chỉ tính đăng lại nguyên văn (D4). Ngay ở ngưỡng chặt nhất còn quan sát được dấu vết nguồn gốc (D3+), gần một nửa số cặp nguồn mà tác tử dùng làm bằng chứng vẫn là phụ thuộc.",
   "EEC chưa được kiểm chứng là thước đo tốt: ở mức cặp nguồn không vượt dự đoán hằng, ở mức nhận định không vượt baseline hằng số, và Spearman với nhãn người chỉ 0,06. Luận văn dùng EEC như một đề xuất đã cài đặt và đo, không như một chỉ số đã được chứng minh. EIR còn yếu hơn: được định nghĩa, tính và hiển thị nhưng **không thí nghiệm nào đánh giá riêng**, nên RQ3 chỉ được trả lời cho phần EEC.",
   "Kỳ vọng 'EEC là chặn trên' chỉ đúng khi tỷ lệ cạnh báo nhầm nhỏ; đo được 13,8% cạnh sai của đồ thị vận hành trên 180 cặp test (mục 6.3.1), nên tính chặn trên không được khẳng định.",
   "D1 và một phần D2 nằm ngoài khả năng của tín hiệu văn bản. Ranh giới này mang tính ngữ dụng (hai bài cùng dựa trên một tài liệu cụ thể) hơn là ngữ nghĩa, nên cosine giữa hai đoạn không phát hiện được, và κ giữa hai người gán cũng chỉ đạt 0,07.",
   "Phương án dự phòng của đề cương cho trường hợp κ thấp (gộp D1 với D2 thành một mức rồi gán lại một vòng) chưa được thực hiện vì hết thời gian; đây là việc đầu tiên nếu tiếp tục.",
   "Quy mô thu hẹp so với đề cương: 75 câu hỏi (thay vì 90–120), 400 cặp nhãn (thay vì ~800), chưa đủ 30% cặp âm khó, chưa bổ sung cặp dương PhoMT/MTet.",
   "Một lần chạy cho mỗi câu hỏi; TN4 dùng mô phỏng offline với trần 3 vòng, chỉ một điểm quyết định dừng, nên không đo được phương sai giữa các lần chạy và chất lượng báo cáo theo từng điều kiện.",
   "Toàn bộ mô hình ngôn ngữ qua API: kết quả gắn với phiên bản mô hình tại thời điểm chạy (tháng 11/2026); với Claude và Gemini, tên mô hình API trả về chỉ được ghi từ ngày 13/11/2026.",
   "Cả 50 câu dev đã được dùng để chỉnh agent; tập giữ riêng 25 câu là biện pháp giảm thiểu.",
   "Nhãn TN2 của tập dev có hỗ trợ gợi ý của mô hình (người 1 trùng gợi ý 98,8%), nên chỉ dùng để hiệu chỉnh; tập test và toàn bộ cặp bất đồng được gán lại mù. Độ đồng thuận giữa hai người thấp (TN2 κ nhị phân 0,07; bất đồng κ 0,21), nhãn chốt sau thống nhất mang độ bất định đáng kể, nhất là ranh giới D1/D2 và mâu thuẫn/chỉ chi tiết hơn.",
   "Công thức EEC chỉ chiết khấu hết khi cụm phụ thuộc là đồ thị đầy đủ; với cụm thưa, w̄ bị kéo xuống nên EEC cao hơn số nguồn gốc thật (mục 4.4). Vì đồ thị của hệ thống thưa (độ nhạy 0,61), mọi con số EEC báo cáo mang thêm một phần thổi phồng đến từ chính công thức, cùng chiều với phần đến từ cạnh bị bỏ sót.",
   "Mẫu cặp TN2 chỉ có 14% cặp độc lập nên thiếu năng lực thống kê để phân biệt các phương pháp phát hiện phụ thuộc; các so sánh EEC ở mức nhận định chỉ gồm nhận định 2 nguồn."])
H(2, "7.3. Hướng phát triển")
P("Các kết quả của Chương 6 chỉ ra bốn hướng cụ thể, xếp theo mức độ chắc chắn sẽ cải thiện được chỉ số. "
  "Mục 4.8 cho biết ngưỡng cần đạt: độ nhạy khoảng 0,8 với độ đặc hiệu từ 0,6 trở lên; hệ thống hiện ở mức 0,61 và 0,42. "
  "Ba hướng đầu đều nhắm thẳng vào việc đưa độ nhạy từ 0,61 lên mốc 0,8 đó, nên danh sách này là một lộ trình chứ không phải một tập hợp đề xuất rời rạc.")
P("Hướng thứ năm nằm ở chính công thức. Lấy bao đóng bắc cầu trong mỗi cụm trước khi tính w̄ sẽ bỏ phần thổi phồng khi cụm thưa (mục 4.4), vì hai nguồn đã liên thông thì được coi là cùng một gốc và mọi cụm liên thông cho EEC = 1. Thay đổi này đổi mọi con số EEC đã báo cáo nên phải chạy lại toàn bộ phép đo, và nên được đánh giá cùng với phiên bản bộ phát hiện có độ nhạy cao hơn.")
B(["**Đối chiếu bản dịch cho cặp xuyên ngữ.** 89 trong 154 cặp phụ thuộc của tập test là cặp Việt–Anh, nơi tín hiệu trùng "
   "nguyên văn không thể kích hoạt (0/89) và trần của cả ba tín hiệu nguồn gốc chỉ là 0,54 (mục 6.3.2). Hướng khắc phục: dịch "
   "máy một chiều rồi đo trùng khớp ở mức câu trên bản đã dịch, thay cho việc so cosine giữa hai ngôn ngữ. Đây là nhóm chiếm "
   "quá nửa số cặp phụ thuộc, nên là chỗ có dư địa lớn nhất.",
   "**Đọc liên kết ngay lúc thu thập, không tải lại về sau.** Tín hiệu dẫn nguồn cần các liên kết trong HTML, nhưng tác tử chỉ "
   "lưu phần văn bản mà API tìm kiếm trả về. Khi tải lại 201 nguồn để đo, 46 nguồn lỗi hẳn (35 lỗi HTTP, 6 bị robots.txt "
   "chặn, 4 tệp PDF, 1 đứt kết nối), cộng 16 trang tải được nhưng không trích ra chữ vì dựng bằng JavaScript. Lưu HTML ngay ở bước 2 vừa tránh được mất mát này, vừa cho phép lấy "
   "liên kết ra ngoài, tín hiệu trực tiếp nhất cho quan hệ dẫn lại.",
   "**Chuẩn hoá tham chiếu văn bản gốc.** Tín hiệu cùng văn bản gốc là tín hiệu duy nhất hoạt động được ở cả hai ngôn ngữ "
   "(15/89 cặp xuyên ngữ). Mở rộng từ số hiệu văn bản pháp quy sang tên báo cáo, mã DOI, số hiệu thông cáo và tên người phát "
   "ngôn được trích (kèm chuẩn hoá cách viết giữa bản Việt và bản Anh), là cách rẻ nhất để nâng độ nhạy mà không hạ độ đặc hiệu.",
   "**Phiếu gán nhãn phải mang bằng chứng.** Vòng gán nhãn sau cần hiện sẵn tỷ lệ trùng câu chữ, đoạn trùng dài nhất và câu có "
   "dẫn nguồn ngay trong phiếu, cùng thang rút gọn ba mức. Phiếu hiện tại chỉ có trích dẫn và 600 ký tự đầu trang, không đủ để "
   "trả lời đúng câu hỏi được đặt ra (mục 7.2)."])
B(["Phát hiện D1/D2 bằng tín hiệu ngoài văn bản (thời điểm công bố, cấu trúc liên kết, quan hệ sở hữu giữa cơ quan báo chí).",
   "Trần vòng cao hơn (5 vòng) để kiểm định lại điều kiện dừng khi có nhiều điểm quyết định; tách vai trò của EEC thành chọn nhánh cần tìm tiếp, còn dừng theo số nhánh thiếu nguồn.",
   "Kiểm hậu kỳ bản tiếng Anh của đoạn tóm tắt (đối chiếu từng mệnh đề với bản Việt), người chấm thấy bản Anh hay thêm chi tiết không có ở bản Việt, còn mô hình chấm bỏ sót.",
   "Ngữ liệu song ngữ Việt–Anh cho văn phong học thuật, để cải thiện bản tiếng Anh của báo cáo, rào cản ngôn ngữ trong công bố khoa học với người không bản ngữ đã được định lượng (Amano và cộng sự, 2023).",
   "Kiến trúc đa tác tử; đa phương thức (bảng, biểu đồ vẽ lại từ cùng bộ số liệu)."])

H(2, "7.4. Công bố mã nguồn và dữ liệu")
P("Kho mã công bố kèm luận văn gồm mã nguồn của tác tử, các script sinh bảng và hình, bộ 75 câu hỏi, hai bộ dữ liệu có nhãn và snapshot truy vấn. "
  "Địa chỉ kho là [ĐỊA CHỈ KHO MÃ, điền khi nộp], với giấy phép MIT cho phần mã và CC BY 4.0 cho phần dữ liệu có nhãn. "
  "Tệp docs/TAI_LAP.md trong kho ánh xạ từng bảng và từng hình của luận văn sang tệp dữ liệu và lệnh chạy lại.")
P("Hai phần không công bố cùng kho. Thứ nhất là khoá API của các dịch vụ tìm kiếm và mô hình ngôn ngữ, vì đây là thông tin xác thực cá nhân. "
  "Thứ hai là toàn văn các trang web đã tải, vì bản quyền thuộc về các toà soạn; kho chỉ giữ địa chỉ, ngày truy cập, tiêu đề và các đoạn trích đã dùng làm bằng chứng, "
  "đủ để kiểm chứng từng nhận định nhưng không phải là bản sao của bài báo.")
