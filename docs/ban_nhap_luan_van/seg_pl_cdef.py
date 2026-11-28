# Phụ lục C–G (28/11/2026): hướng dẫn gán nhãn, bộ câu hỏi, lược đồ dữ liệu,
# prompt và trích một báo cáo. Sinh từ chính tệp dữ liệu trong repo.

H(1, "Phụ lục C. Hướng dẫn gán nhãn cặp nguồn")
P("Phụ lục này chép lại hướng dẫn đã dùng cho hai lượt gán nhãn của TN2 (tệp docs/HUONG_DAN_GAN_NHAN_TN2.md trong kho mã). "
  "Mỗi dòng phiếu là một cặp nguồn A và B lấy từ một lần chạy, và câu hỏi duy nhất người gán phải trả lời là B có phải xác nhận độc lập với A hay không.")
T(["Nhãn", "Nghĩa", "Dấu hiệu thường gặp"], [["D4", "Đăng lại nguyên văn, hoặc dịch nguyên văn", "Cùng câu chữ hoặc bản dịch sát, chỉ khác trang hoặc khung trình bày"], ["D3", "Dẫn lại, trích lại có ghi nguồn", "\"Theo VnExpress…\", \"Reuters cho biết…\", có liên kết sang bài kia"], ["D2", "Cùng nguồn sơ cấp", "Cùng thông cáo, cùng văn bản pháp quy, cùng báo cáo, cùng người phát ngôn, dù hai bài viết khác nhau"], ["D1", "Cùng sự kiện gốc nhưng tường thuật độc lập", "Cùng sự kiện và cùng mốc thời gian, nhưng chi tiết và góc nhìn khác, không dựa trên cùng một tài liệu"], ["D0", "Độc lập", "Hai nguồn đi đến cùng nhận định bằng con đường riêng"]], cap="Bảng C.1. Thang phụ thuộc D0–D4 dùng khi gán nhãn", widths=[1.6, 5.4, 8.5])
P("Quy ước đánh giá mặc định coi D2 đến D4 là phụ thuộc, D0 và D1 là độc lập. Ranh giới quan trọng nhất vì vậy là D1 và D2, "
  "với câu hỏi phân định là hai bài có cùng dựa trên một tài liệu cụ thể nào không. Có thì chọn D2, kể cả khi hai bài chỉ cùng tóm tắt "
  "hoặc cùng trích một điều luật, một văn bản pháp quy hay một thông cáo. Không xác định được thì chọn D1 và ghi lý do vào cột ghi chú.")
B(["Đọc hai đoạn trích mà tác tử đã dùng, và nhận định chung nếu cặp thuộc loại cùng nhận định.",
   "Mở hai địa chỉ nguồn khi đoạn trích chưa đủ để quyết; phiếu có sẵn 600 ký tự đầu mỗi trang.",
   "Chọn mức cao nhất đúng với cặp, ví dụ chép nguyên văn từ một thông cáo là D4 chứ không phải D2.",
   "Cặp cùng chủ đề vẫn gán như thường, vì câu hỏi là quan hệ giữa hai nguồn chứ không phải giữa hai nhận định.",
   "Trang hỏng, trang lạc đề hoặc không mở được thì để trống nhãn và ghi lý do; cặp trống nhãn bị bỏ khỏi đánh giá.",
   "Người thứ hai gán độc lập vào cột riêng, không xem nhãn của người thứ nhất, và hai người không trao đổi cho tới khi tính xong κ.",
   "Phải ẩn ba cột gợi ý của mô hình khi gán. Lượt gán đầu không ẩn, nhãn trùng gợi ý tới 98,8% nên phải bỏ và gán lại mù (mục 6.3.3)."])

H(1, "Phụ lục D. Bộ 75 câu hỏi nghiên cứu")
P("Bộ câu hỏi gồm 50 câu dùng để phát triển và đánh giá, chia đôi thành tập dev và tập test theo mã câu hỏi, "
  "cùng 25 câu giữ riêng chỉ chạy một lần sau khi đã khoá toàn bộ tham số. Năm lĩnh vực được chọn vì đều có nhiều nguồn tin tiếng Việt dẫn lại lẫn nhau.")
T(["Mã", "Lĩnh vực", "Tập", "Câu hỏi"], [
 [
  "KT-01",
  "Kinh tế và chính sách",
  "dev",
  "Sau hơn một năm triển khai Nghị quyết 68-NQ/TW về phát triển kinh tế tư nhân, những mục tiêu định lượng nào (tỷ trọng GDP, số doanh nghiệp, cắt giảm thủ tục) đã được cụ thể hóa thành chính sách có hiệu lực, và những mục tiêu nào vẫn ở mức chủ trương?"
 ],
 [
  "KT-02",
  "Kinh tế và chính sách",
  "test",
  "Nghị quyết 10-NQ/TW (8/6/2026) về phát triển kinh tế có vốn đầu tư nước ngoài khác gì về mặt cách tiếp cận so với chính sách thu hút FDI giai đoạn trước, và mục tiêu 25% tổng vốn đầu tư toàn xã hội đến 2045 dựa trên giả định nào?"
 ],
 [
  "KT-03",
  "Kinh tế và chính sách",
  "dev",
  "GDP 6 tháng đầu năm 2026 tăng 8,18% — mục tiêu tăng trưởng hai con số cả năm theo Nghị quyết 01/2026 còn khả thi tới mức nào, và các tổ chức quốc tế đánh giá khác gì so với cơ quan trong nước?"
 ],
 [
  "KT-04",
  "Kinh tế và chính sách",
  "test",
  "Dự án đường sắt tốc độ cao Bắc–Nam: vì sao mốc khởi công được nêu khác nhau giữa các nguồn (tháng 12/2026 so với cuối 2027), và lập luận kỹ thuật của Bộ Xây dựng về thời gian lập báo cáo nghiên cứu khả thi là gì?"
 ],
 [
  "KT-05",
  "Kinh tế và chính sách",
  "test",
  "Luật Thuế thu nhập cá nhân 2025 rút biểu thuế từ 7 xuống 5 bậc và nâng ngưỡng cao nhất lên 100 triệu đồng/tháng: nhóm thu nhập nào được lợi nhiều nhất, và các nguồn giải thích mốc áp dụng (1/1/2026 hay 1/7/2026) như thế nào?"
 ],
 [
  "KT-06",
  "Kinh tế và chính sách",
  "test",
  "Sau khi Nghị định 232/2025/NĐ-CP bỏ cơ chế độc quyền sản xuất vàng miếng, chênh lệch giá vàng miếng trong nước so với giá thế giới năm 2026 đã thay đổi ra sao, và Ngân hàng Nhà nước giải thích nguyên nhân thế nào?"
 ],
 [
  "KT-07",
  "Kinh tế và chính sách",
  "dev",
  "Mức thuế đối ứng của Hoa Kỳ áp lên hàng hóa Việt Nam đã tác động thế nào tới kim ngạch xuất khẩu sang Mỹ năm 2026 theo từng nhóm hàng chủ lực, và các nguồn đánh giá khác nhau ở điểm nào?"
 ],
 [
  "KT-08",
  "Kinh tế và chính sách",
  "test",
  "Việc FTSE Russell nâng hạng thị trường chứng khoán Việt Nam lên thị trường mới nổi thứ cấp (hiệu lực tháng 9/2026) đã kéo theo dòng vốn ngoại thực tế bao nhiêu so với các dự báo trước đó?"
 ],
 [
  "KT-09",
  "Kinh tế và chính sách",
  "dev",
  "Trung tâm tài chính quốc tế tại TP. Hồ Chí Minh và Đà Nẵng theo Nghị quyết 222/2025/QH15 đã triển khai tới đâu trong năm 2026, và các cơ chế ưu đãi nào bị giới chuyên môn đánh giá là chưa đủ hấp dẫn?"
 ],
 [
  "KT-10",
  "Kinh tế và chính sách",
  "dev",
  "Tăng trưởng tín dụng bất động sản năm 2026 và mặt bằng lãi suất cho vay mua nhà diễn biến ra sao, và các nguồn cảnh báo rủi ro nợ xấu ở mức nào?"
 ],
 [
  "XH-01",
  "Thời sự xã hội",
  "test",
  "Sau một năm vận hành mô hình chính quyền địa phương 2 cấp, những vướng mắc nào được các địa phương nêu lại nhiều lần nhất, và có bằng chứng định lượng nào về hiệu suất giải quyết thủ tục hành chính?"
 ],
 [
  "XH-02",
  "Thời sự xã hội",
  "test",
  "Thiệt hại do thiên tai năm 2025 (409 người chết và mất tích, ~85.100 tỷ đồng) so với trung bình 20 năm cho thấy xu hướng gì, và năng lực cảnh báo sớm hiện được đánh giá ra sao sau đợt mưa lũ 2026?"
 ],
 [
  "XH-03",
  "Thời sự xã hội",
  "test",
  "Phổ điểm kỳ thi tốt nghiệp THPT 2026 phân hóa mạnh hơn hẳn 2025 (Ngữ văn: tỷ lệ từ 7 điểm trở lên giảm từ 51,16% xuống 35,39%): thay đổi này bắt nguồn từ đề thi hay từ quy chế mới, và tác động dự kiến lên điểm chuẩn đại học 2026?"
 ],
 [
  "XH-04",
  "Thời sự xã hội",
  "dev",
  "Nhóm chính sách an sinh số có hiệu lực từ tháng 9/2026 (chi trả lương hưu qua VNeID theo Nghị định 320/2026, cấp căn cước cho trẻ dưới 6 tuổi theo Nghị định 301/2026) đặt ra những rủi ro tiếp cận nào với người cao tuổi và vùng khó khăn?"
 ],
 [
  "XH-05",
  "Thời sự xã hội",
  "dev",
  "Những bất thường về điểm 10 môn Toán tốt nghiệp THPT 2026 tại một số địa phương (Lào Cai, Tuyên Quang) đã được giải trình ra sao, và dữ liệu phổ điểm theo tỉnh có ủng hộ nghi vấn tiêu cực không?"
 ],
 [
  "XH-06",
  "Thời sự xã hội",
  "dev",
  "Lộ trình hạn chế xe máy chạy xăng trong Vành đai 1 Hà Nội từ 1/7/2026 đã được triển khai thế nào, và có số liệu quan trắc nào cho thấy chất lượng không khí thay đổi?"
 ],
 [
  "XH-07",
  "Thời sự xã hội",
  "dev",
  "Nghị quyết 72-NQ/TW về chăm sóc sức khỏe nhân dân đặt lộ trình miễn viện phí cơ bản ra sao, và năm 2026 những nhóm đối tượng nào đã được mở rộng quyền lợi bảo hiểm y tế?"
 ],
 [
  "XH-08",
  "Thời sự xã hội",
  "test",
  "Tình hình lừa đảo trực tuyến và giả mạo bằng deepfake tại Việt Nam năm 2026 ra sao theo số liệu của cơ quan chức năng, và biện pháp xác thực sinh trắc học trong ngân hàng đã giảm thiệt hại tới mức nào?"
 ],
 [
  "XH-09",
  "Thời sự xã hội",
  "test",
  "Sau khi bỏ quy định mỗi cặp vợ chồng chỉ nên có một hoặc hai con, mức sinh của Việt Nam năm 2026 có thay đổi không, và các chính sách khuyến khích sinh con được đề xuất gồm những gì?"
 ],
 [
  "XH-10",
  "Thời sự xã hội",
  "dev",
  "Sau hơn một năm áp dụng mức phạt giao thông mới theo Nghị định 168/2024/NĐ-CP, số vụ tai nạn và số người chết thay đổi thế nào, và các nguồn có thống nhất về nguyên nhân hay không?"
 ],
 [
  "PL-01",
  "Pháp luật",
  "dev",
  "29 luật có hiệu lực từ 1/7/2026 tạo ra thay đổi nền tảng nào với doanh nghiệp vừa và nhỏ, và nhóm luật nào đòi hỏi doanh nghiệp phải điều chỉnh quy trình nội bộ sớm nhất?"
 ],
 [
  "PL-02",
  "Pháp luật",
  "test",
  "Luật Thương mại điện tử 2025 (số 122/2025/QH15) quy định trách nhiệm liên đới của chủ quản nền tảng đến đâu, và nghĩa vụ công khai tiêu chí thuật toán xếp hạng hàng hóa được quy định tại điều nào?"
 ],
 [
  "PL-03",
  "Pháp luật",
  "dev",
  "Nghị định 284/2026/NĐ-CP về xử phạt vi phạm hành chính trong lĩnh vực tài sản mã hóa quy định mức phạt tới 200 triệu đồng cho hành vi nào, và cơ chế này ăn khớp ra sao với khung pháp lý thị trường tài sản mã hóa đang hình thành?"
 ],
 [
  "PL-04",
  "Pháp luật",
  "test",
  "Hộ và cá nhân kinh doanh có doanh thu năm trên 500 triệu đến 3 tỷ đồng chịu thuế suất 15% theo Luật Thuế TNCN 2025: quy định này thay đổi thế nào so với cơ chế thuế khoán trước đó, và áp dụng từ kỳ tính thuế nào?"
 ],
 [
  "PL-05",
  "Pháp luật",
  "dev",
  "Hệ thống văn bản hướng dẫn thi hành Luật Xây dựng 2025 có hiệu lực từ 1/7/2026 thay đổi thủ tục cấp phép và quản lý đầu tư xây dựng ở những khâu nào, và có mâu thuẫn nào với quy định phân cấp cho chính quyền 2 cấp không?"
 ],
 [
  "PL-06",
  "Pháp luật",
  "test",
  "Luật Bảo vệ dữ liệu cá nhân 2025 có hiệu lực từ 1/1/2026 quy định mức phạt tối đa theo doanh thu cho hành vi chuyển dữ liệu cá nhân xuyên biên giới trái phép ra sao, và doanh nghiệp phải lập hồ sơ đánh giá tác động nào?"
 ],
 [
  "PL-07",
  "Pháp luật",
  "dev",
  "Bộ luật Hình sự sửa đổi năm 2025 bãi bỏ hình phạt tử hình đối với những tội danh nào, và lập luận của cơ quan soạn thảo về việc thay thế bằng tù chung thân là gì?"
 ],
 [
  "PL-08",
  "Pháp luật",
  "test",
  "Bảng giá đất áp dụng từ 1/1/2026 tại Hà Nội và TP. Hồ Chí Minh thay đổi thế nào so với bảng giá trước đó, và mức tăng này tác động ra sao tới tiền sử dụng đất và thuế của người dân?"
 ],
 [
  "PL-09",
  "Pháp luật",
  "test",
  "Quy định về 'chủ sở hữu hưởng lợi' trong Luật Doanh nghiệp sửa đổi 2025 yêu cầu doanh nghiệp kê khai những thông tin gì, và mục tiêu phòng chống rửa tiền được giải thích ra sao?"
 ],
 [
  "PL-10",
  "Pháp luật",
  "dev",
  "Luật Thuế tiêu thụ đặc biệt 2025 đưa nước giải khát có đường vào diện chịu thuế theo lộ trình nào, và các nguồn y tế với hiệp hội doanh nghiệp đánh giá khác nhau ra sao về tác động?"
 ],
 [
  "GD-01",
  "Giáo dục",
  "dev",
  "Luật Nhà giáo có hiệu lực từ 1/1/2026 quy định lương nhà giáo được xếp cao nhất trong hệ thống thang bậc lương hành chính sự nghiệp: đến nay văn bản hướng dẫn đã cụ thể hóa mức lương và phụ cấp ra sao?"
 ],
 [
  "GD-02",
  "Giáo dục",
  "test",
  "Việc dùng một bộ sách giáo khoa thống nhất toàn quốc ('Kết nối tri thức với cuộc sống') từ năm học 2026-2027 theo Nghị quyết 248/2025/QH15 được ủng hộ và phản biện bằng những lập luận nào?"
 ],
 [
  "GD-03",
  "Giáo dục",
  "dev",
  "Thông tư 19/2026/TT-BGDĐT sửa đổi quy định dạy thêm, học thêm của Thông tư 29/2024 thay đổi những điểm nào, và phản ứng của giáo viên, phụ huynh được ghi nhận ra sao?"
 ],
 [
  "GD-04",
  "Giáo dục",
  "test",
  "Thông tư 22/2026/TT-BGDĐT về chuyển thể sách giáo khoa in sang sách giáo khoa điện tử đặt ra yêu cầu gì về nội dung, tính ổn định và bảo mật, và việc triển khai thực tế gặp khó khăn nào?"
 ],
 [
  "GD-05",
  "Giáo dục",
  "dev",
  "Khung năng lực số đối với giáo viên và cán bộ quản lý theo Thông tư 18/2026/TT-BGDĐT gồm những miền năng lực nào, và việc bồi dưỡng để đạt khung được tổ chức ra sao?"
 ],
 [
  "GD-06",
  "Giáo dục",
  "test",
  "Thông tư 33/2026/TT-BGDĐT bổ sung mức Tiền bậc 1 (Pre A1) vào Khung năng lực ngoại ngữ dùng cho Việt Nam nhằm mục đích gì, và có liên hệ thế nào với mục tiêu đưa tiếng Anh thành ngôn ngữ thứ hai trong trường học?"
 ],
 [
  "GD-07",
  "Giáo dục",
  "dev",
  "Khung trình độ quốc gia Việt Nam mới theo Quyết định 39/2026/QĐ-TTg (hiệu lực 7/9/2026) khác khung trước đó ở những bậc trình độ và chuẩn đầu ra nào?"
 ],
 [
  "GD-08",
  "Giáo dục",
  "test",
  "Thông tư 59/2026/TT-BGDĐT cho phép ký hợp đồng lao động toàn thời gian với nhà giáo đã nghỉ hưu: quy định này nhằm giải quyết tình trạng thiếu giáo viên ở đâu, và có những giới hạn gì?"
 ],
 [
  "GD-09",
  "Giáo dục",
  "dev",
  "Việc bỏ hội đồng trường tại cơ sở giáo dục đại học công lập từ 1/1/2026 ảnh hưởng thế nào tới cơ chế tự chủ đại học, và các hiệu trưởng, chuyên gia đánh giá ra sao?"
 ],
 [
  "GD-10",
  "Giáo dục",
  "test",
  "Quy định mới về kiểm định chất lượng giáo dục đại học năm 2026 chuyển từ cách tiếp cận 'đạt chuẩn' sang 'cải tiến chất lượng liên tục' cụ thể thay đổi tiêu chuẩn và chu kỳ đánh giá thế nào?"
 ],
 [
  "CS-01",
  "Khoa học máy tính",
  "dev",
  "Luật Trí tuệ nhân tạo (Luật số 134/2025/QH15, hiệu lực 1/3/2026) phân loại hệ thống AI theo mức độ rủi ro như thế nào, và cách tiếp cận này khác EU AI Act ở những điểm chính nào?"
 ],
 [
  "CS-02",
  "Khoa học máy tính",
  "dev",
  "Nghĩa vụ gắn dấu hiệu nhận biết (watermark) cho âm thanh, hình ảnh, video do AI tạo ra theo Luật Trí tuệ nhân tạo được quy định chi tiết ra sao, và các giải pháp kỹ thuật nào được đề cập để thực hiện?"
 ],
 [
  "CS-03",
  "Khoa học máy tính",
  "test",
  "Điều 35 Luật Trí tuệ nhân tạo cho các hệ thống AI đã vận hành trước 1/3/2026 thời hạn chuyển tiếp 18 tháng (y tế, giáo dục, tài chính) và 12 tháng (lĩnh vực khác): doanh nghiệp phải hoàn thành những nghĩa vụ tuân thủ nào?"
 ],
 [
  "CS-04",
  "Khoa học máy tính",
  "dev",
  "Nhà máy chế tạo chip bán dẫn đầu tiên của Viettel và nhà máy kiểm thử, đóng gói chip của FPT khởi động năm 2026 có quy mô và công nghệ ra sao so với mục tiêu của Chiến lược phát triển công nghiệp bán dẫn (Quyết định 1018/QĐ-TTg)?"
 ],
 [
  "CS-05",
  "Khoa học máy tính",
  "dev",
  "Các mô hình ngôn ngữ lớn tiếng Việt do doanh nghiệp trong nước phát triển hiện được đánh giá bằng những bộ dữ liệu, benchmark nào, và kết quả so với các mô hình quốc tế ra sao?"
 ],
 [
  "CS-06",
  "Khoa học máy tính",
  "test",
  "Nền tảng AI hỗ trợ công vụ với hơn 539.000 tài khoản thử nghiệm (tháng 10/2026) cung cấp những chức năng gì cho cán bộ, và các vấn đề về an toàn dữ liệu được đặt ra như thế nào?"
 ],
 [
  "CS-07",
  "Khoa học máy tính",
  "test",
  "Mục tiêu đào tạo nhân lực bán dẫn (khoảng 50.000 kỹ sư đến năm 2030) đang được thực hiện tới đâu, và các trường đại học, doanh nghiệp báo cáo những khó khăn gì?"
 ],
 [
  "CS-08",
  "Khoa học máy tính",
  "test",
  "Luật Trí tuệ nhân tạo cho phép Nhà nước đầu tư trung tâm tính toán AI quốc gia: đến năm 2026 đã có dự án hạ tầng tính toán, trung tâm dữ liệu AI cụ thể nào được công bố, quy mô ra sao?"
 ],
 [
  "CS-09",
  "Khoa học máy tính",
  "dev",
  "Thực hiện Nghị quyết 57-NQ/TW về khoa học, công nghệ, đổi mới sáng tạo và chuyển đổi số, những nhóm nhiệm vụ nào đang chậm tiến độ tính đến cuối năm 2026, và nguyên nhân được nêu là gì?"
 ],
 [
  "CS-10",
  "Khoa học máy tính",
  "test",
  "Danh mục công nghệ số trọng điểm theo Thông tư 31/2025/TT-BKHCN (gồm AI, blockchain, chip bán dẫn) mang lại ưu đãi gì cho doanh nghiệp, và tiêu chí xét vào danh mục được quy định ra sao?"
 ],
 [
  "KT-T01",
  "Kinh tế và chính sách",
  "giữ riêng",
  "Luật Phát triển đô thị số 18/2026/QH16 (hiệu lực 1/10/2026) tháo gỡ những điểm nghẽn quy hoạch nào, và các cơ chế huy động nguồn lực phát triển đô thị mới khác gì so với quy định trước đó?"
 ],
 [
  "KT-T02",
  "Kinh tế và chính sách",
  "giữ riêng",
  "Nghị định 342/2026/NĐ-CP thay thế Nghị định 09/2018/NĐ-CP thay đổi những gì về hoạt động mua bán hàng hóa của doanh nghiệp có vốn đầu tư nước ngoài, đặc biệt với các nền tảng thương mại điện tử?"
 ],
 [
  "KT-T03",
  "Kinh tế và chính sách",
  "giữ riêng",
  "Nghị định 365/2026/NĐ-CP về kinh doanh xuất, nhập khẩu gạo đặt ra điều kiện và cơ chế đánh giá tín nhiệm thương nhân như thế nào, và doanh nghiệp xuất khẩu gạo phản ứng ra sao?"
 ],
 [
  "KT-T04",
  "Kinh tế và chính sách",
  "giữ riêng",
  "Nghị định 357/2026/NĐ-CP tập trung nguồn thu từ cổ phần hóa, thoái vốn nhà nước vào Quỹ Hỗ trợ sắp xếp doanh nghiệp: nguồn thu này được ưu tiên dùng vào đâu và quy mô dự kiến là bao nhiêu?"
 ],
 [
  "KT-T05",
  "Kinh tế và chính sách",
  "giữ riêng",
  "Việc kéo dài thuế suất ưu đãi 0% đối với xăng dầu đến hết năm 2026 tác động thế nào tới giá bán lẻ và chỉ số giá tiêu dùng những tháng cuối năm 2026?"
 ],
 [
  "XH-T01",
  "Thời sự xã hội",
  "giữ riêng",
  "Nghị định 392/2026/NĐ-CP thay đổi gì về điều kiện an ninh, trật tự với các ngành nghề kinh doanh có điều kiện và nghĩa vụ kiểm tra giấy tờ tùy thân của cơ sở lưu trú?"
 ],
 [
  "XH-T02",
  "Thời sự xã hội",
  "giữ riêng",
  "Lượng khách quốc tế đến Việt Nam 9 tháng năm 2026 tăng bao nhiêu và các chính sách thị thực đóng góp thế nào so với các yếu tố khác?"
 ],
 [
  "XH-T03",
  "Thời sự xã hội",
  "giữ riêng",
  "Nghị định 379/2026/NĐ-CP về tiêu chuẩn, định mức sử dụng xe ô tô công thay đổi gì so với Nghị định 72/2023 và 153/2025, và giá trần mua xe được quy định ra sao?"
 ],
 [
  "XH-T04",
  "Thời sự xã hội",
  "giữ riêng",
  "Nghị định 371/2026/NĐ-CP quy định việc tuyển dụng, quản lý người lao động Việt Nam làm việc cho tổ chức, cá nhân nước ngoài tại Việt Nam như thế nào, khác gì quy định trước đây?"
 ],
 [
  "XH-T05",
  "Thời sự xã hội",
  "giữ riêng",
  "Việc nâng mức hỗ trợ phí bảo hiểm nông nghiệp cho hộ nghèo, cận nghèo lên tối đa 95% theo Nghị định 346/2026/NĐ-CP mở rộng đối tượng và loại rủi ro được hỗ trợ thế nào, và tỷ lệ tham gia bảo hiểm nông nghiệp trước đó ra sao?"
 ],
 [
  "PL-T01",
  "Pháp luật",
  "giữ riêng",
  "Nghị định 363/2026/NĐ-CP xử phạt vi phạm hành chính trong lĩnh vực dữ liệu quy định những hành vi và mức phạt nào, và phân định thế nào với các quy định xử phạt về bảo vệ dữ liệu cá nhân?"
 ],
 [
  "PL-T02",
  "Pháp luật",
  "giữ riêng",
  "Nghị định 389/2026/NĐ-CP về xử phạt vi phạm hành chính trong kinh doanh xổ số quy định những hành vi vi phạm, mức phạt và biện pháp khắc phục nào?"
 ],
 [
  "PL-T03",
  "Pháp luật",
  "giữ riêng",
  "Nghị định 374/2026/NĐ-CP hướng dẫn đấu thầu mua sắm theo các hiệp định thương mại tự do thế hệ mới (CPTPP, EVFTA, UKVFTA) đặt ra nghĩa vụ gì với bên mời thầu Việt Nam?"
 ],
 [
  "PL-T04",
  "Pháp luật",
  "giữ riêng",
  "Các thông tư của Bộ Công Thương bắt buộc truy xuất nguồn gốc thực phẩm bằng phương thức điện tử (hiệu lực 15/11/2026) áp dụng cho những nhóm sản phẩm và doanh nghiệp nào, theo lộ trình ra sao?"
 ],
 [
  "PL-T05",
  "Pháp luật",
  "giữ riêng",
  "Nghị định 336/2026/NĐ-CP hoàn thiện Cơ chế một cửa quốc gia và Cơ chế một cửa ASEAN thay đổi thủ tục thông quan thế nào, và kỳ vọng cắt giảm thời gian, chi phí cho doanh nghiệp là bao nhiêu?"
 ],
 [
  "GD-T01",
  "Giáo dục",
  "giữ riêng",
  "Khung kế hoạch thời gian năm học áp dụng từ năm học 2026–2027 theo Quyết định 2308/QĐ-BGDĐT cố định những mốc nào (khai giảng, số tuần thực học, kết thúc học kỳ, năm học) và địa phương được linh hoạt đến mức nào?"
 ],
 [
  "GD-T02",
  "Giáo dục",
  "giữ riêng",
  "Điều lệ Ban đại diện cha mẹ học sinh mới (Thông tư 81/2026/TT-BGDĐT, hiệu lực 15/11/2026) quy định gì về việc thu quỹ, nhận tài trợ và tổ chức họp, so với điều lệ trước?"
 ],
 [
  "GD-T03",
  "Giáo dục",
  "giữ riêng",
  "Nghị định 353/2026/NĐ-CP về phổ cập giáo dục mầm non cho trẻ 5–6 tuổi, giáo dục bắt buộc và xóa mù chữ đặt ra tiêu chuẩn công nhận nào cho cấp xã và cấp tỉnh, và chính sách miễn, giảm học phí đi kèm ra sao?"
 ],
 [
  "GD-T04",
  "Giáo dục",
  "giữ riêng",
  "Hướng dẫn nhiệm vụ giáo dục phổ thông năm học 2026–2027 (Công văn 5208/BGDĐT-GDPT) yêu cầu gì về không dạy trước chương trình lớp 1, giáo dục STEM, trí tuệ nhân tạo và học bạ số?"
 ],
 [
  "GD-T05",
  "Giáo dục",
  "giữ riêng",
  "Việc thí điểm sắp xếp các cơ sở giáo dục phổ thông để vận hành từ năm học 2026–2027 được thực hiện theo tiêu chí nào, và những phản ánh ban đầu về khoảng cách đến trường, sĩ số lớp ra sao?"
 ],
 [
  "CS-T01",
  "Khoa học máy tính",
  "giữ riêng",
  "Sau khi NIST công bố các tiêu chuẩn mật mã hậu lượng tử FIPS 203, 204 và 205 (tháng 8/2024), lộ trình chuyển đổi được các cơ quan chính phủ và ngành tài chính đặt ra đến đâu, và Việt Nam đã có hướng dẫn nào?"
 ],
 [
  "CS-T02",
  "Khoa học máy tính",
  "giữ riêng",
  "Đạo luật Khả năng chống chịu không gian mạng của EU (Cyber Resilience Act) đặt nghĩa vụ báo cáo lỗ hổng và sự cố từ năm 2026 như thế nào, và doanh nghiệp phần mềm Việt Nam có sản phẩm bán vào EU cần chuẩn bị gì?"
 ],
 [
  "CS-T03",
  "Khoa học máy tính",
  "giữ riêng",
  "Các đánh giá công bố năm 2025–2026 cho thấy khoảng cách hiệu năng giữa mô hình ngôn ngữ lớn mã nguồn mở và mô hình đóng thay đổi thế nào, và kết luận có khác nhau tùy bộ đánh giá không?"
 ],
 [
  "CS-T04",
  "Khoa học máy tính",
  "giữ riêng",
  "Giao thức Model Context Protocol (MCP) kết nối tác tử AI với công cụ bên ngoài đặt ra những rủi ro bảo mật nào (như chèn lệnh qua mô tả công cụ), và các khuyến nghị giảm thiểu được đề xuất ra sao?"
 ],
 [
  "CS-T05",
  "Khoa học máy tính",
  "giữ riêng",
  "Mức phủ sóng và số trạm phát sóng 5G tại Việt Nam đến năm 2026 theo số liệu của cơ quan quản lý và các nhà mạng là bao nhiêu, và các nguồn có thống nhất không?"
 ]
], cap="Bảng D.1. Bộ 75 câu hỏi nghiên cứu", widths=[1.5, 2.6, 1.3, 10.1])

H(1, "Phụ lục E. Lược đồ hai bộ dữ liệu có nhãn")
P("Bộ thứ nhất là 400 cặp nguồn có nhãn D0–D4, trong đó 399 cặp có nhãn; bộ thứ hai là 139 cặp bất đồng có nhãn. "
  "Hai bộ được phát cho người gán dưới dạng bảng tính, mỗi dòng một cặp.")
T(["Cột", "Ý nghĩa"], [["STT", "Số thứ tự trong phiếu"], ["cap_id", "Mã cặp, băm từ mã lần chạy và hai mã nguồn"], ["Câu hỏi", "Mã câu hỏi sinh ra cặp"], ["Tập (dev/test)", "Tập dev hoặc test"], ["Loại cặp", "cung_nhan_dinh (hai nguồn cùng ủng hộ một nhận định) hoặc cung_chu_de"], ["Nhận định chung", "Nhận định mà hai nguồn cùng ủng hộ, trống với cặp cùng chủ đề"], ["URL A", "Địa chỉ nguồn A"], ["Tiêu đề A", "Tiêu đề nguồn A"], ["Trích A", "Đoạn trích tác tử đã dùng từ nguồn A"], ["URL B", "Địa chỉ nguồn B"], ["Tiêu đề B", "Tiêu đề nguồn B"], ["Trích B", "Đoạn trích tác tử đã dùng từ nguồn B"], ["Ưu tiên người 2 (x)", "Đánh dấu cặp thuộc mẫu gán đôi"], ["NHÃN NGƯỜI 1 (D0–D4)", "Nhãn của người gán thứ nhất"], ["NHÃN NGƯỜI 2 (D0–D4)", "Nhãn của người gán thứ hai, gán mù"], ["Ghi chú người 1", "Lý do, trường hợp khó"], ["Ghi chú người 2", "Lý do, trường hợp khó"], ["Gợi ý nhãn", "Nhãn do mô hình gợi ý, phải ẩn khi gán"], ["Độ chắc gợi ý", "Mức chắc chắn mô hình tự khai"], ["Lý do gợi ý", "Giải thích của mô hình"], ["Đầu trang A (600 ký tự)", "600 ký tự đầu trang A để kiểm nhanh"], ["Đầu trang B (600 ký tự)", "600 ký tự đầu trang B"]], cap="Bảng E.1. Các cột của phiếu gán nhãn cặp nguồn (400 cặp)", widths=[5.0, 10.5])
T(["Cột", "Ý nghĩa"], [["ma", "Mã cặp bất đồng"], ["cau_hoi_id", "Mã câu hỏi"], ["cau_hoi", "Nội dung câu hỏi"], ["trich_A", "Trích dẫn bên A"], ["url_A", "Địa chỉ nguồn A"], ["ngay_A", "Ngày đăng nguồn A nếu nguồn tự khai"], ["trich_B", "Trích dẫn bên B"], ["url_B", "Địa chỉ nguồn B"], ["ngay_B", "Ngày đăng nguồn B nếu nguồn tự khai"], ["nhan_nguoi_1", "Nhãn người 1: mau_thuan, cap_nhat, khac_pham_vi, chi_tiet, khong_doc_duoc"], ["ben_moi_hon_1", "Bên mới hơn theo người 1, chỉ điền với nhãn cap_nhat"], ["ghi_chu_1", "Ghi chú người 1"], ["nhan_nguoi_2", "Nhãn người 2, gán mù"], ["ben_moi_hon_2", "Bên mới hơn theo người 2"], ["ghi_chu_2", "Ghi chú người 2"]], cap="Bảng E.2. Các cột của phiếu gán nhãn cặp bất đồng (139 cặp)", widths=[5.0, 10.5])

H(1, "Phụ lục F. Prompt bóc tách và prompt phân xử bất đồng")
P("Hai prompt dưới đây là phần hệ thống của hai lượt gọi mô hình có ảnh hưởng trực tiếp tới số liệu được báo cáo. "
  "Phần dữ liệu đi kèm mỗi lượt gọi, gồm câu hỏi nghiên cứu và văn bản nguồn, không chép lại ở đây.")
P("**F.1. Prompt bóc tách nhận định và trích dẫn** (src/vi_research_agent/pipeline/prompt_boc_tach.py)")
P("Bạn đọc một tài liệu nguồn và rút ra các nhận định (claim) có liên quan đến", style="Table Text")
P("CÂU HỎI NGHIÊN CỨU được nêu trong phần đầu tin nhắn, kèm đoạn trích NGUYÊN", style="Table Text")
P("VĂN từ tài liệu làm bằng chứng cho mỗi nhận định.", style="Table Text")
P(" ", style="Table Text")
P("Quy tắc bắt buộc:", style="Table Text")
P("  - \"quote\" PHẢI là đoạn trích nguyên văn từ tài liệu (không diễn giải lại,", style="Table Text")
P("    không tự bịa) — đây là yêu cầu quan trọng nhất, vì trích dẫn bịa đặt là", style="Table Text")
P("    rủi ro đã ghi nhận ở các hệ thống dùng LLM tổng hợp (Walters & Wilder, 2023).", style="Table Text")
P("  - Mức liên quan xét theo CÂU HỎI NGHIÊN CỨU GỐC, không theo việc khớp từ", style="Table Text")
P("    khoá của truy vấn con. Truy vấn con chỉ dùng để phân loại nhận định.", style="Table Text")
P("  - \"sub_query_id\": chọn truy vấn con khớp nhất trong danh sách. Nếu nhận", style="Table Text")
P("    định liên quan đến câu hỏi gốc nhưng không truy vấn con nào khớp, đặt null.", style="Table Text")
P("  - Nếu tài liệu không chứa thông tin nào giúp trả lời câu hỏi gốc, trả về", style="Table Text")
P("    danh sách \"items\" rỗng.", style="Table Text")
P(" ", style="Table Text")
P("Trả lời bằng JSON:", style="Table Text")
P("{\"items\": [{\"sub_query_id\": \"...\" hoặc null, \"claim\": \"...\", \"quote\": \"...\"}, ...]}", style="Table Text")
P(" ", style="Table Text")
P("**F.2. Prompt phân xử bất đồng** (src/vi_research_agent/evidence/conflict.py)")
P("Bạn đối chiếu từng cặp trích dẫn. Mỗi bên có kèm NGÀY ĐĂNG nếu nguồn tự khai.", style="Table Text")
P(" ", style="Table Text")
P("KHÔNG phải mâu thuẫn (mau_thuan=false):", style="Table Text")
P("  - Hai bên nói về hai thời điểm, địa bàn, đối tượng, chỉ số khác nhau.", style="Table Text")
P("  - Một bên nói chi tiết hơn bên kia nhưng không phủ định bên kia.", style="Table Text")
P("  - Số liệu khác vì đơn vị hoặc phạm vi thống kê khác nhau.", style="Table Text")
P("  - Hai con số chỉ khác do LÀM TRÒN (8,18% và 8,2%; 1,19 triệu và 1,2 triệu).", style="Table Text")
P("  - Dự báo/kịch bản của HAI tổ chức hoặc hai báo cáo khác nhau (mỗi bên tự", style="Table Text")
P("    nói đúng con số của tổ chức mình).", style="Table Text")
P(" ", style="Table Text")
P("Nếu hai bên nói về CÙNG một việc nhưng khác nhau, chọn đúng một loại:", style="Table Text")
P("  - cap_nhat: một bên là thông tin CŨ HƠN — dự kiến, dự thảo, đề xuất, kế hoạch", style="Table Text")
P("    trước đó, dự báo trước của cùng tổ chức — và bên kia là thông tin MỚI HƠN", style="Table Text")
P("    hoặc CHÍNH THỨC (dựa vào ngày đăng, hoặc chữ \"dự kiến\", \"đề xuất\", \"mới", style="Table Text")
P("    nhất\", \"điều chỉnh\", \"lùi\", \"nâng dự báo\"). Ghi bên nào mới hơn.", style="Table Text")
P("  - so_lieu: cùng đại lượng, cùng phạm vi, cùng thời điểm công bố, hai con số", style="Table Text")
P("    khác nhau vượt mức làm tròn.", style="Table Text")
P("  - thoi_diem: hai mốc thời gian khác nhau cho cùng một sự kiện, và KHÔNG thấy", style="Table Text")
P("    dấu hiệu bên nào là thông tin cũ.", style="Table Text")
P("  - ket_luan: hai kết luận/nhận định ngược nhau về cùng một việc.", style="Table Text")
P(" ", style="Table Text")
P("Chỉ dựa vào chữ trong hai trích dẫn và ngày đăng, không dùng kiến thức bên", style="Table Text")
P("ngoài. Không phán xử bên nào đúng.", style="Table Text")
P(" ", style="Table Text")
P("Trả lời bằng JSON:", style="Table Text")
P("{", style="Table Text")
P("  \"ket_qua\": [", style="Table Text")
P("    {\"pair_id\": \"...\", \"mau_thuan\": true, \"loai\": \"cap_nhat\", \"moi_hon\": \"B\",", style="Table Text")
P("     \"mo_ta\": \"một câu tiếng Việt nói rõ hai bên lệch ở đâu\"},", style="Table Text")
P("    {\"pair_id\": \"...\", \"mau_thuan\": true, \"loai\": \"so_lieu\", \"moi_hon\": null,", style="Table Text")
P("     \"mo_ta\": \"...\"},", style="Table Text")
P("    {\"pair_id\": \"...\", \"mau_thuan\": false}", style="Table Text")
P("  ]", style="Table Text")
P("}", style="Table Text")
P(" ", style="Table Text")

H(1, "Phụ lục G. Trích một báo cáo song ngữ")
P("Trích từ báo cáo của câu hỏi KT-02 trong đợt phat_lai50, kho ket_qua/hang_loat/phat_lai50/KT-02.md. "
  "Bản đầy đủ dài 40 nhận định; phần chép lại đây gồm tóm tắt hai thứ tiếng, khối độ tin cậy tổng thể và hai nhận định đầu tiên.")
P("**G.1. Tóm tắt**")
P("Ngày 8/6/2026, Tổng Bí thư, Chủ tịch nước Tô Lâm thay mặt Bộ Chính trị ký ban hành Nghị quyết số 10-NQ/TW về phát triển kinh tế có vốn đầu tư nước ngoài, định hướng đến năm 2030, tầm nhìn 2045, sau gần 40 năm thực hiện chính sách thu hút đầu tư nước ngoài. Nghị quyết chuyển từ tư duy thu hút FDI rộng khắp, theo số lượng vốn và địa giới hành chính sang chiến lược chọn lọc, chất lượng cao, theo cụm ngành/chuỗi giá trị, gắn ưu đãi với hiệu quả thực hiện cam kết (công nghệ, chuyển giao, nội địa hóa), đồng thời công nhận khu vực FDI là bộ phận quan trọng của nền kinh tế quốc dân và tích hợp vào chiến lược phát triển tổng thể nhằm tăng quyền tự chủ chiến lược. Mục tiêu đến 2030: thu hút 200-300 tỷ USD vốn đăng ký (150-200 tỷ USD vốn thực hiện), khoảng 75% đến từ các nền kinh tế phát triển, tỷ lệ nội địa hóa 45-50%, khoảng 10.000 doanh nghiệp trong nước tham gia chuỗi cung ứng FDI, và thu hút í", style="Table Text")
P("**G.2. Summary**")
P("On 8 June 2026, General Secretary and President To Lam signed, on behalf of the Politburo, Resolution No. 10-NQ/TW on developing the foreign-invested economic sector, setting strategic orientations for attracting, managing and using foreign investment through 2030 with a vision to 2045, following nearly 40 years of foreign investment policy. The resolution shifts Vietnam's approach from broad, volume-based FDI attraction organized by administrative boundaries toward a more selective, quality-driven strategy organized around industry clusters and value chains, linking incentives to performance outcomes (technology transfer, localization, supply-chain integration), while recognizing the FDI sector as an important component of the national economy and integrating it into the country's overall development strategy to strengthen strategic autonomy. Targets for 2026-2030 include registered FDI", style="Table Text")
P("**G.3. Độ tin cậy tổng thể**")
P("Báo cáo trình bày 40 trong 127 nhận định thu được, mỗi mục ưu tiên các nhận định có nhiều nguồn độc lập nhất. "
  "Khối này phân loại 40 nhận định theo mức xác nhận.", style="Table Text")
T(["Mức xác nhận", "Số nhận định"], [["Từ 3 nguồn độc lập trở lên", "2"], ["Khoảng 2 nguồn độc lập (dưới 3)", "9"],
  ["Nhiều nguồn nhưng trùng nội dung hoặc cùng một gốc", "7"], ["Chỉ một nguồn", "22"]],
  cap="Bảng G.1. Khối độ tin cậy tổng thể của báo cáo KT-02", widths=[8.0, 4.0])
P("Dòng cuối của khối này là một câu cố định, rằng chỉ một nguồn không có nghĩa là sai mà nghĩa là chưa có nguồn thứ hai độc lập xác nhận.", style="Table Text")
P("**G.4. Hai nhận định đầu tiên**")
P("#### 1. Nhận định", style="Table Text")
P("Nghị quyết số 10-NQ/TW ngày 8/6/2026 của Bộ Chính trị về phát triển kinh tế có vốn đầu tư nước ngoài đã được Tổng Bí thư, Chủ tịch nước Tô Lâm thay mặt Bộ Chính trị ký ban hành. [1≡2]", style="Table Text")
P("*EN:* Resolution No. 10-NQ/TW dated 8 June 2026 of the Politburo on the development of the foreign-invested economic sector was signed and issued by General Secretary and State President To Lam on behalf of the Politburo. [1≡2]", style="Table Text")
P("Độ tin cậy của nhận định: 2 nguồn — ⚠ cả 2 nguồn cùng dẫn về một nguồn gốc, nên chỉ tương đương 1 nguồn độc lập.", style="Table Text")
P("#### 2. Nhận định", style="Table Text")
P("Với Nghị quyết 10-NQ/TW ban hành ngày 8/6/2026, Việt Nam chuyển dịch từ thu hút đầu tư nước ngoài rộng khắp sang chiến lược chọn lọc hơn, ưu tiên vốn chất lượng cao, công nghệ tiên tiến, tính bền vững và liên kết chặt chẽ hơn giữa nhà đầu tư nước ngoài với doanh nghiệp trong nước, đồng thời công nhận khu vực kinh tế có vốn đầu tư nước ngoài là một bộ phận quan trọng của nền kinh tế quốc dân. [3≡6≡7][4][5]", style="Table Text")
P("*EN:* With Resolution 10-NQ/TW, issued on 8 June 2026, Vietnam is shifting from broad-based foreign investment attraction to a more selective strategy that prioritises high-quality capital, advanced technology, sustainability and stronger links between foreign investors and domestic enterprises, while also recognising the foreign-invested sector as an important component of the national economy. [3≡6≡7][4][5]", style="Table Text")
P("Độ tin cậy của nhận định: 5 nguồn, tương đương 3.5 nguồn độc lập.", style="Table Text")
