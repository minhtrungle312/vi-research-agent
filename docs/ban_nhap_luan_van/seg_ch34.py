# ---------------------------------------------------------------- chương 3
H(1, "Chương 3. Kiến trúc hệ thống")
H(2, "3.1. Không gian thiết kế cho tiếng Việt")
T(["Trục thiết kế", "Lựa chọn trong hệ thống", "Lý do"], [
    ["Tìm kiếm", "API tìm kiếm Tavily (8 kết quả/truy vấn) + đầu nối học thuật OpenAlex (5 kết quả, tải toàn văn PDF mở) + tải lại trực tiếp qua trình duyệt khi trang bị cắt nội dung", "Nhiều trang tin trong nước trả nội dung rút gọn qua API"],
    ["Lọc nguồn", "Loại bỏ nguồn mạng xã hội trước khi đọc (cấu hình nguon_mxh: loai_bo; có chế độ đánh dấu hoặc giữ nguyên)", "Nguồn mạng xã hội không phải nguồn tin cậy để làm bằng chứng"],
    ["Tiền xử lý", "Chuẩn hoá Unicode/dấu thanh, tách từ tiếng Việt trước khi so khớp và nhúng", "Từ nhiều âm tiết, nhiều kiểu gõ dấu"],
    ["Luồng công việc", "Động có kiểm soát: tối đa 3 vòng tìm kiếm, 45 lệnh tìm kiếm, tối thiểu 4 truy vấn; đọc tối đa 15 nguồn/vòng, chọn theo độ liên quan; dừng theo bão hoà EEC", "Buộc thăm dò đủ rộng nhưng chặn chi phí"],
    ["Gộp bằng chứng", "Hai ngưỡng nhúng: 0,90 cùng ngôn ngữ, 0,70 xuyên ngữ; sáu tín hiệu phụ thuộc", "Phân bố tương đồng xuyên ngữ thấp hơn (mục 4.2)"],
    ["Cấu trúc tác tử", "Tác tử đơn, module hoá; mỗi vai trò mô hình cấu hình riêng", "Giảm độ phức tạp, tập trung vào phần cốt lõi"],
], cap="Bảng 3.1. Lựa chọn thiết kế", widths=[3, 8, 5.5])
P("Phần kiểm chứng thực nghiệm (thí nghiệm TN1, trả lời RQ1) thu hẹp vào hai trục tiền xử lý tiếng Việt: tách từ và văn bản hỏng dấu.")
P("Trục thứ nhất là tách từ. Luận văn không chạy thí nghiệm cho trục này, vì kết quả tách từ chỉ được lưu kèm bằng chứng mà không bước nào trong tác tử đọc lại.")
P("Việc gộp nhận định, phát hiện phụ thuộc và chọn nguồn đều so sánh nội dung bằng BGE-M3, một mô hình nhúng đa ngữ tự xử lý âm tiết tiếng Việt. Theo đó, trục thiết kế \"tách từ\" của đề cương không còn tác dụng với kiến trúc hiện tại.")
P("Trục thứ hai là văn bản hỏng dấu. API tìm kiếm trả về một phần văn bản tiếng Việt bị xoá đúng chữ \"â/Â\" không dấu (\"tư nhn\", \"ngn sách\", \"chu u\"). Tác tử xử lý vấn đề này theo hai cách. Một là tải lại trang từ địa chỉ gốc để lấy bản văn bản đúng. Hai là khôi phục chữ â ngay trên văn bản đã hỏng, bằng mô hình đếm từ đơn và cặp từ xây dựng từ các nguồn sạch (preprocessing/khoi_phuc_a.py). Mô hình này chọn vị trí chèn theo từ đứng trước và đứng sau, và chỉ thay khi phương án có â thắng phương án giữ nguyên tại một biên cho trước.")
P("Tải lại chỉ sửa được 275/442 nguồn có bằng chứng ở phat_lai50. Trong số nguồn còn lại, một là 94 trang chưa từng được tải, hai là 36 trang trả về rỗng, ba là 37 trang trả về trang khác.")
P("Bộ khôi phục được đo trên 144 văn bản sạch giữ riêng, bằng cách xoá chữ â rồi khôi phục lại. Kết quả đúng 94,5% số từ có â và chèn nhầm 19/300.807 từ. Trên 275 cặp gồm văn bản lỗi và văn bản tải lại thật, gióng theo từ, bộ khôi phục đạt recall 98,5% và precision 99,95% (mô hình đếm không gồm 275 nguồn này).")
P("Khi áp dụng lên các lần chạy đã lưu, số bằng chứng trong báo cáo lấy từ nguồn còn mất chữ â giảm từ 476 xuống 1 (phat_lai50). Mọi trích dẫn vẫn nằm nguyên văn trong văn bản nguồn.")
P("Thí nghiệm này chỉ đo một bước của tác tử, đó là bước bóc tách, thay vì chạy cả hệ thống. Cách làm này nhằm quy chênh lệch quan sát được về chất lượng văn bản đầu vào, không để lẫn với các bước sau.")
P("Mỗi nguồn trong số 284 nguồn được bóc tách ba lần với cùng kế hoạch, cùng prompt và cùng mô hình. Chỉ văn bản đầu vào là thay đổi, gồm ba loại: một là bản lỗi, hai là bản lỗi đã khôi phục chữ â, ba là bản tải lại từ địa chỉ gốc.")
P("Tổng cộng có 284 × 3 = 852 lượt bóc tách. Tất cả các lượt đều hoàn tất và không có lượt nào hỏng JSON.")
P("Ba chỉ số được đem so sánh, gồm số bằng chứng, tỷ lệ trích dẫn bị loại và số trích dẫn còn chữ lỗi, trong đó chỉ số cuối được đối chiếu độc lập với bản tải lại.")
P("Có một đặc điểm cần lưu ý khi đọc kết quả, đó là bản tải lại ngắn hơn đáng kể so với bản API. Trung vị số từ của bản tải lại chỉ bằng 47% số từ của bản API, vì bản này chỉ giữ phần nội dung chính.")
P("Mô hình dùng để bóc tách là qwen3.8-max, với prompt là chat2.")
T(["Chỉ số (trung bình mỗi nguồn)", "Văn bản lỗi", "Lỗi đã khôi phục", "Khôi phục + lọc phần thừa", "Tải lại trực tiếp"], [
    ["Bằng chứng giữ lại", "7,48", "7,38", "8,05", "8,62"],
    ["Nhận định", "7,10", "6,99", "7,60", "8,21"],
    ["Tỷ lệ trích dẫn bị loại (không nguyên văn)", "6,3%", "6,1%", "5,7%", "1,1%"],
    ["Trích dẫn còn chữ mất â", "3,77", "0,07", "0,07", "0,00"]
], cap="Bảng 3.2. TN1: cùng nguồn, bốn phiên bản văn bản (284 nguồn)", widths=[5.2, 2.6, 2.7, 3.0, 2.7])
P("Bảng 3.2 cho giá trị trung bình của từng phiên bản văn bản. Để biết chênh lệch giữa hai phiên bản có chắc chắn hay không, mỗi nguồn được so với chính nó, sau đó khoảng tin cậy 95% được tính bằng bootstrap theo nguồn.")
P("So với văn bản lỗi, bản đã khôi phục chữ â không làm đổi số bằng chứng (−0,10 [−0,28; +0,08]). Tuy nhiên, bản này gần như xoá hết trích dẫn còn chữ lỗi (−3,70 [−4,02; −3,39]).")
P("Bản tải lại trực tiếp cho thêm bằng chứng (+1,14 [+0,77; +1,55]). Bản này cũng giảm số trích dẫn bị loại mỗi nguồn từ 0,50 xuống 0,10 (−0,40 [−0,56; −0,27]).")
P("Ba kết luận. (1) **Mất chữ â không làm mô hình bóc tách kém đi**: khôi phục không thay đổi số bằng chứng hay tỷ lệ trích dẫn bị loại; mô hình đọc được văn bản hỏng dấu. Tác dụng của khôi phục nằm ở **phần hiển thị cho người đọc**: số trích dẫn còn chữ lỗi giảm từ 3,77 xuống 0,07 mỗi nguồn, tức khoảng 98%, gần bằng mức của bản tải lại (0,00).")
P("(2) **Tải lại trực tiếp cho kết quả tốt hơn, nhưng không nhờ sửa chữ â mà nhờ nội dung sạch hơn.** Số bằng chứng mỗi nguồn tăng từ 7,48 lên 8,62, tức thêm khoảng 15%, và tỷ lệ trích dẫn bị loại giảm từ 6,3% xuống 1,1%.")
P("Nguyên nhân nằm ở phần văn bản được đưa vào prompt. Bước bóc tách chỉ nhận tối đa 12.000 ký tự đầu của mỗi nguồn; phần được nhận gọi là **cửa sổ**. Bản tải lại chỉ chứa bài chính nên cửa sổ của nó gần như toàn nội dung, còn văn bản do API trả về kèm menu, liên kết và bài liên quan. Lấy các câu nằm trong cửa sổ của bản tải lại làm mẫu số, cửa sổ của văn bản API chỉ chứa 65,1% số câu đó, trong khi toàn bộ văn bản API vẫn chứa 87,2%. Chênh lệch giữa 65,1% và 87,2% chính là phần bị menu và liên kết chiếm chỗ trong cửa sổ.")
P("(3) H1 phát biểu rằng cấu hình có tiền xử lý đặc thù tiếng Việt và truy cập trực tiếp cho độ bao phủ bằng chứng cao hơn cấu hình mặc định. **Kết quả ủng hộ một nửa phát biểu đó**: truy cập trực tiếp đúng là cho thêm bằng chứng (+1,14 mỗi nguồn trên nền 7,48), còn phần tiền xử lý chính tả thì không (khôi phục chữ â cho −0,10, khoảng tin cậy chứa 0). Lợi ích đến từ chất lượng nội dung chứ không từ chính tả, nên H1 chỉ được ủng hộ một phần.")
P("Từ chẩn đoán này, tác tử thêm một bước lọc phần thừa chạy trước khi cắt cửa sổ (preprocessing/loc_phan_thua.py). Bước này loại bỏ hoàn toàn bốn loại dòng khỏi văn bản. Một là dòng gần như toàn liên kết. Hai là dòng chứa ảnh nhúng. Ba là dòng lặp lại. Bốn là mục danh sách ngắn không có số. Bước này không sửa ký tự nào trong các dòng được giữ lại, nên trích dẫn vẫn được kiểm nguyên văn trên toàn văn bản.")
P("Đo offline: trong số câu mà bản tải lại đưa vào được cửa sổ, tỷ lệ lọt vào cửa sổ của văn bản API tăng từ 65,1% lên 76,4% (trần 87,2% vì phần còn lại không có trong văn bản API); 99,5% trích dẫn từng được dùng ở phat_lai50 vẫn còn sau khi lọc. Tác dụng lên bóc tách (cột 'Khôi phục + lọc phần thừa' của Bảng 3.2, cùng 284 nguồn): số bằng chứng tăng +0,67 [+0,39; +0,98] mỗi nguồn so với chỉ khôi phục, tức lấp khoảng 54% khoảng cách tới tải lại trực tiếp, trong khi tỷ lệ trích dẫn bị loại không đổi (+0,01 [−0,06; +0,08]).")
P("Cấu hình chính thức vì vậy bật cả khôi phục chữ â lẫn lọc phần thừa, và giữ tải lại trực tiếp cho các nguồn còn lỗi.")
FIG("hinh_kien_truc.png",
    "Hình 3.1. Kiến trúc tổng thể của tác tử. Sáu bước xử lý nối tiếp nhau, bốn bước có gọi mô hình ngôn ngữ. "
    "Các kho dữ liệu đi kèm gồm API tìm kiếm, snapshot truy vấn cho phép phát lại, và nhật ký gọi mô hình cùng trạng thái đầy đủ.", width_cm=15.5)
H(2, "3.2. Pipeline sáu bước và vòng lặp nghiên cứu")
P("Hình 3.1 đặt sáu bước cạnh nhau cùng các kho dữ liệu đi kèm, còn Bảng 3.3 mô tả nội dung và đầu ra của từng bước.")
T(["Bước", "Nội dung", "Đầu ra"], [
    ["1. Lập kế hoạch", "Phân rã câu hỏi thành các truy vấn con (trung bình 6,5 nhánh/câu hỏi), Việt và Anh", "Kế hoạch nghiên cứu"],
    ["2. Tìm kiếm và truy hồi", "Phát truy vấn qua Tavily và OpenAlex, khử trùng URL, tải toàn văn; lỗi lẻ của một truy vấn không làm vỡ lần chạy", "Tập nguồn ứng viên"],
    ["3. Bóc tách", "Chọn tối đa 15 nguồn/vòng theo độ liên quan (cosine BGE-M3); mô hình rút nhận định kèm trích dẫn nguyên văn; trích dẫn không khớp nguồn bị loại", "Nhận định + bằng chứng"],
    ["4. Gộp bằng chứng", "Gộp nhận định trùng nghĩa; tính sáu tín hiệu phụ thuộc; dựng đồ thị phụ thuộc (Hình 3.3)", "Đồ thị phụ thuộc G"],
    ["5. Đánh giá bằng chứng", "Tính EEC, EIR, số cụm nguồn gốc cho từng nhận định; đo độ phủ EEC; quyết định có tìm tiếp", "Chỉ số + tín hiệu điều khiển"],
    ["6. Viết báo cáo", "Viết theo từng mục (mỗi nhánh một mục), song ngữ Việt–Anh, mỗi câu trích bằng chứng; phát hiện bất đồng; kiểm số liệu", "Báo cáo song ngữ có trích dẫn"],
], cap="Bảng 3.3. Pipeline", widths=[3.2, 9.5, 4])
P("Sau bước 5, nếu còn nhánh có nhận định trọng yếu chưa đạt EEC ≥ k và độ phủ EEC chưa bão hoà, tác tử sinh truy vấn mới cho đúng các nhánh đó (khác toà soạn, khác ngôn ngữ, hoặc nguồn sơ cấp), rồi quay lại bước 2. Quyết định có tìm tiếp hay không được tính hoàn toàn xác định từ dữ liệu lần chạy. Chỉ nội dung truy vấn vòng sau do mô hình viết.")
P("Hình 3.2 vẽ vòng lặp này cùng ba điều kiện dừng.")
FIG("hinh_vong_lap.png",
    "Hình 3.2. Vòng lặp nghiên cứu và điểm quyết định dừng. Mỗi vòng chạy lại các bước 2 đến 5 cho những nhánh chưa đủ nguồn độc lập; "
    "điều kiện dừng được tính xác định từ dữ liệu của lần chạy, không do mô hình quyết định.", width_cm=14.5)
H(2, "3.3. Cấu hình mô hình")
P("Đề cương dự kiến dùng mô hình nhỏ cục bộ cho bước đọc và tóm tắt trên máy GPU 24–48 GB. Hệ thống cuối cùng dùng toàn bộ mô hình ngôn ngữ qua API, trong khi chỉ mô hình nhúng chạy cục bộ:")
T(["Vai trò", "Mô hình", "Tham số", "Số lượt gọi (50 câu, phat_lai50)"], [
    ["Lập kế hoạch, sinh truy vấn vòng sau, viết báo cáo, đặt tiêu đề mục, kiểm phạm vi bất đồng (lượt kiểm phạm vi nay đã tắt, mục 6.7)", "Anthropic claude-sonnet-5", "temperature 0,2; max_tokens 32.000; không bật thinking", "481"],
    ["Bóc tách nhận định (bước 3)", "Qwen qwen3.8-max", "temperature 0,2; max_tokens 16.384; prompt chat2; so khớp trích dẫn nới lỏng", "2.130"],
    ["Chấm điểm, phân xử bất đồng", "Google gemini-3.8-flash", "temperature 0", "147"],
    ["Nhúng (tương đồng, chọn nguồn, tín hiệu ngữ nghĩa)", "BAAI/bge-m3 (cục bộ, CPU)", "—", "—"],
], cap="Bảng 3.4. Mô hình sử dụng", widths=[5.5, 3.5, 4.5, 3])
P("Mô hình chấm khác hãng với mô hình viết để giảm thiên vị. Mô hình bóc tách được chọn sau khi so sánh trên cùng snapshot. Theo so sánh này, tổ hợp Qwen3.8-Max bóc tách kết hợp Claude viết giữ được chất lượng báo cáo, với chi phí Claude thấp hơn nhiều so với khi để Claude bóc tách. Mọi lượt gọi được ghi vào nhật ký, gồm prompt, phản hồi thô, token, lý do dừng và tên mô hình API trả về, để tra lại khi cần.")
H(2, "3.4. Bóc tách và kiểm soát trích dẫn")
P("Prompt bóc tách đặt ra ba yêu cầu. Một là rút 3–8 nhận định cho tài liệu liên quan. Hai là mỗi trích dẫn phải là một đoạn liền mạch chép nguyên văn, không ghép câu, không dùng dấu \"...\", không sửa chính tả. Ba là nhận định chỉ được nói lại nội dung có trong trích dẫn, không thêm năm, ngày, số liệu.")
P("Trích dẫn được đối chiếu với văn bản nguồn theo chế độ nới lỏng, nghĩa là so khớp theo dãy từ liên tiếp, bỏ qua các khác biệt về khoảng trắng, Unicode và dấu câu. Trích dẫn nào không tìm thấy sẽ bị loại. Trung bình có 7,4 trích dẫn bị loại cho mỗi câu hỏi ở phat_lai50 (ghi50 là 14,0).")
H(2, "3.5. Báo cáo, thông tin tin cậy và bất đồng")
B(["**Báo cáo theo mục**: mỗi nhánh kế hoạch một mục, tiêu đề tiếng Việt được diễn đạt lại từ truy vấn; mỗi câu kèm bản tiếng Anh và danh sách bằng chứng; tóm tắt song ngữ.",
   "**Dòng độ tin cậy dưới mỗi nhận định**: số nguồn, số nguồn câu đó thực trích, EEC (\"tương đương X nguồn độc lập\"), cảnh báo khi các nguồn có liên hệ với nhau hoặc chỉ một nguồn gốc (EEC < 1,5).",
   "**Hồ sơ nguồn**: mỗi nguồn được phân loại theo tên miền thành 8 nhóm (chính thức, tổ chức quốc tế, báo chí, tạp chí ngành, cơ sở dữ liệu pháp luật, học thuật, tư vấn, doanh nghiệp) từ bảng 300 tên miền đã duyệt; kèm ngày đăng, cách lấy (API, đầu nối, PDF), và các nguồn trùng.",
   "**Phát hiện bất đồng**: chọn cặp trích dẫn cùng chủ đề (cosine ≥ 0,45, tối đa 60 cặp), Gemini phân xử có xét ngày đăng (mâu thuẫn / thông tin đã cập nhật); lọc cặp chỉ lệch do làm tròn; gộp các cặp cùng chủ đề thành một mục. Lượt Claude kiểm lại phạm vi (loại cặp khác đối tượng, khác đại lượng, chỉ chi tiết hơn) và mục riêng cho 'thông tin đã cập nhật' **đã được tắt trong cấu hình chính thức sau đánh giá bằng nhãn người (mục 6.7); cả hai vẫn giữ dạng tuỳ chọn**.",
   "**Kiểm số liệu**: mọi con số trong câu báo cáo được đối chiếu với trích dẫn của câu; số không có trong trích dẫn được đánh dấu (mục 6.8)."])
H(2, "3.6. Tái lập: snapshot đóng băng")
P("Ở chế độ ghi, mọi kết quả tìm kiếm, trang tải về, kế hoạch và truy vấn vòng sau được lưu vào snapshot theo khoá nội dung. Ở chế độ phát lại, tác tử chạy lại toàn bộ pipeline "
  "trên snapshot, không gọi Tavily; truy vấn không có trong snapshot trả rỗng và được đếm. Đợt phát lại 50 câu khớp snapshot 100% (0 truy vấn thiếu; 595 truy vấn vòng 2–3 đều khớp). "
  "Mỗi lần chạy lưu trạng thái đầy đủ, nhật ký gọi mô hình và snapshot cấu hình; dữ liệu được nạp vào cơ sở dữ liệu MySQL để phân tích.")

# ---------------------------------------------------------------- chương 4
FIG("hinh_do_thi_phu_thuoc.png",
    "Hình 3.3. Cách dựng đồ thị phụ thuộc cấp nguồn và gộp cụm ở bước 4, minh hoạ trên một nhận định giả định có năm nguồn. "
    "Trọng số mỗi cặp là giá trị lớn nhất trong sáu tín hiệu; cạnh dưới ngưỡng θ bị loại; mỗi thành phần liên thông là một cụm nguồn gốc. "
    "Cụm ba nguồn đóng góp 1,43 thay vì 1,00 vì nó thiếu cạnh S1–S3 (tính chất bàn ở mục 4.4).", width_cm=15.0)
H(1, "Chương 4. Đo lường độ độc lập của bằng chứng")
H(2, "4.1. Phân loại quan hệ phụ thuộc")
T(["Mức", "Mô tả", "Tín hiệu phát hiện chính", "Khả năng phát hiện"], [
    ["D4", "Đăng lại nguyên văn hoặc dịch nguyên văn", "Trùng gần cùng ngôn ngữ; đăng lại (so câu); tương đương xuyên ngữ", "Cao"],
    ["D3", "Dẫn lại, trích lại có ghi nguồn", "Trích dẫn có ghi nguồn; siêu dữ liệu trích dẫn học thuật", "Cao"],
    ["D2", "Cùng nguồn sơ cấp (thông cáo, văn bản pháp quy, cùng người phát ngôn)", "Cùng nguồn gốc (khoá nguồn gốc rút từ văn bản)", "Trung bình"],
    ["D1", "Cùng sự kiện nhưng tường thuật độc lập", "—", "Thấp"],
    ["D0", "Độc lập", "—", "—"],
], cap="Bảng 4.1. Thang phụ thuộc D0–D4", widths=[1.3, 5.5, 6.5, 3])
P("D2–D4 được tính là phụ thuộc, D0–D1 là độc lập. Vì D1 và một phần D2 nằm ngoài khả năng của tín hiệu văn bản, EEC do hệ thống tính được kỳ vọng là chặn trên của số bằng chứng thực sự độc lập. Theo đó, cạnh bị bỏ sót làm EEC cao lên, trong khi cạnh báo nhầm làm EEC thấp đi. Kỳ vọng này chỉ đúng nếu tỷ lệ cạnh báo nhầm nhỏ.")
P("Phép đo được thực hiện trên 180 cặp test có nhãn người. Độ chính xác của đồ thị cấu hình vận hành (đồ thị dùng để tính mọi con số EEC trong luận văn) là 0,862 (94/109, mục 6.3.1). Con số này xấp xỉ tỷ lệ cặp phụ thuộc trong mẫu (0,856), tức khoảng 13,8% cạnh được khẳng định là sai.")
P("Phù hợp với kỳ vọng ấy, trên mẫu 33 nhận định có nhãn người, EEC của hệ thống cao hơn EEC suy từ nhãn người (1,30 so với 1,21; mục 6.5.3), nghĩa là phần bỏ sót phụ thuộc lấn át phần báo nhầm. Tuy nhiên, chiều lệch này chưa kiểm được cho nhận định từ ba nguồn trở lên. Vì vậy trong luận văn này, EEC chỉ được dùng như ước lượng, không được tuyên bố là chặn trên.")
H(2, "4.2. Sáu tín hiệu phụ thuộc")
T(["Tín hiệu (tên trong mã)", "Cách phát hiện", "Trọng số cạnh"], [
    ["near_duplicate_same_language", "Cosine BGE-M3 giữa hai trích dẫn cùng ngôn ngữ ≥ 0,90", "Cosine (tuỳ chọn: co giãn)"],
    ["republish_or_syndication", "Hai nguồn khác tên miền trùng phần lớn câu văn", "Tỷ lệ câu trùng"],
    ["citation_or_quote", "Một nguồn nêu tên hoặc liên kết tới nguồn kia", "0,95"],
    ["citation_metadata", "Danh mục tài liệu tham khảo do nhà xuất bản khai báo (OpenAlex)", "1,0"],
    ["cross_lingual_equivalence", "Cosine BGE-M3 giữa trích dẫn Việt và Anh ≥ 0,70", "Cosine (tuỳ chọn: co giãn)"],
    ["common_source", "Hai bằng chứng cùng dẫn về một tài liệu gốc ngoài tập (cơ quan + mốc thời gian, số hiệu văn bản, con số hiếm) trong cửa sổ 400 ký tự", "0,90"],
], cap="Bảng 4.2. Tín hiệu phụ thuộc", widths=[4.5, 8.5, 3.5])
P("Ngưỡng xuyên ngữ 0,70 được hiệu chuẩn sơ bộ trên 40 cặp PhoMT. Các cặp dịch thật có cosine trung bình là 0,8431, với khoảng dao động từ 0,7454 đến 0,9222. Các cặp ghép ngẫu nhiên có cosine trung bình là 0,4440, với khoảng dao động từ 0,2868 đến 0,6354. Hai phân bố này tách nhau ở khoảng giá trị từ 0,6354 đến 0,7454.")
P("Ngưỡng 0,85 được dùng ban đầu đã bỏ sót 23/40 cặp dịch thật. Việc hiệu chỉnh lại cả hai ngưỡng trên tập dev TN2 (chọn theo chỉ số MCC) không cho ra cấu hình nào vượt được dự đoán hằng số \"mọi cặp đều phụ thuộc\" trên tập test, với MCC xấp xỉ 0 (mục 6.3). Vì tín hiệu hiệu chỉnh này không có ý nghĩa, hai ngưỡng được khoá ở giá trị hiện tại, tức là 0,90 cho cùng ngôn ngữ và 0,70 cho xuyên ngữ.")
H(2, "4.3. Kết hợp tín hiệu và đồ thị cấp nguồn")
P("Với mỗi cặp bằng chứng, trước hết lấy giá trị lớn nhất trong từng tín hiệu. Sau đó, kết hợp giữa các tín hiệu.")
EQ("w_ij = max_k σ_k(i, j)        (mặc định)")
EQ("w_ij = 1 − ∏_k (1 − α_k · σ_k(i, j))        (tuỳ chọn noisy-OR, để so sánh)")
P("Đơn vị đếm là nguồn, không phải bằng chứng, vì hai trích dẫn từ cùng một bài chỉ là một nhân chứng. Bằng chứng được gộp theo nguồn. Trọng số giữa hai nguồn là trọng số lớn nhất giữa các cặp bằng chứng của chúng.")
H(2, "4.4. Số bằng chứng hiệu dụng EEC")
P("Xét nhận định c với N nguồn. Các cạnh có trọng số dưới ngưỡng θ (mặc định 0,5) bị loại bỏ. Các thành phần liên thông còn lại được ký hiệu là C₁, …, C_m, trong đó mỗi thành phần là một cụm nguồn gốc. EEC áp hiệu ứng thiết kế của Kish riêng cho từng cụm rồi cộng lại:")
EQ("EEC(c) = Σ_j  n_j / ( 1 + (n_j − 1) · w̄_j )")
P("Trong đó, n_j là số nguồn của cụm j. w̄_j là trung bình trọng số tính trên mọi cặp nguồn trong cụm. Các cặp không có cạnh, hoặc có cạnh với trọng số dưới θ, đều được tính là 0.")
P("Tính chất:")
B(["Không có cạnh nào: mỗi nguồn là một cụm, EEC = N (trùng đếm nguồn).",
   "Một cụm phụ thuộc hoàn toàn (w̄ = 1): EEC = 1.",
   "EEC ∈ [m, N] với m là số cụm nguồn gốc (mỗi cụm đóng góp từ 1 đến n_j); N = 1 cho EEC = 1; EEC là số thực.",
   "Không bị kéo xuống dưới số cụm độc lập khi kích thước cụm lệch nhau."])
FIG("vi_du_eec.png",
    "Hình 4.1. Ví dụ thật từ đợt phat_lai50 (câu KT-04, nhận định về mốc khởi công đường sắt tốc độ cao). "
    "Bốn nguồn ủng hộ cùng một nhận định; ba trong số đó nằm cùng một cụm nguồn gốc: cafef.vn và hatinh.gov.vn gần trùng nguyên văn "
    "(cosine 0,98), còn bản tiếng Anh của vneconomy tương đương xuyên ngữ với cả hai (0,76 và 0,77). Cụm ba nguồn chỉ đóng góp 1,12, "
    "nên EEC = 2,12 thay vì 4.", width_cm=14.5)
P("Hình 4.1 minh họa cách công thức hoạt động trên một trường hợp thực tế. Ba trang tin đưa lại cùng một mốc thời gian của Bộ Xây dựng được gộp thành một cụm, trong đó có một bản tiếng Anh. Do đó, bốn nguồn chỉ còn tương đương 2,12 bằng chứng độc lập, với EIR = 0,53.")
P("Cách tính theo cụm được chọn vì Kish định nghĩa hiệu ứng thiết kế theo tương quan nội cụm. Dạng toàn cục EEC = N/(1 + (N−1)·ρ̄) mà đề cương nêu lại trộn hai loại cặp khác hẳn nhau, gồm các cặp độc lập nằm giữa hai cụm và các cặp trùng lặp nằm trong cùng một cụm.")
P("Chênh lệch giữa hai dạng đủ lớn để đổi hẳn kết luận. Lấy một tin được 10 trang đăng lại cộng thêm 3 nguồn độc lập, tức N = 13 nguồn trong 4 cụm. Dạng toàn cục cho EEC ≈ 1,64, thấp hơn cả mức 2 mà chỉ hai nguồn độc lập đã đạt được, trong khi dạng theo cụm cho khoảng 4 vì mỗi cụm đóng góp gần 1. Dạng toàn cục vẫn được giữ làm thí nghiệm cắt bỏ.")
P("Công thức có bốn tiên đề biên. Một là mọi nguồn độc lập thì EEC = N. Hai là mọi nguồn cùng một cụm thì EEC tiến về 1. Ba là thêm một bản đăng lại nối với mọi nguồn đã có trong cụm không làm EEC tăng. Bốn là thêm một nguồn độc lập làm EEC tăng đúng một đơn vị.")
P("Tiên đề ba được phát biểu theo chiều tăng vì đó mới là chiều đáng lo. Phát biểu theo chiều giảm, tức thêm một bản đăng lại không làm EEC giảm, luôn đúng một cách tầm thường với công thức này nên không kiểm được điều gì.")
P("Một tính chất của công thức cần nêu rõ là EEC chỉ chiết khấu hết khi cụm là đồ thị đầy đủ. Trọng số w̄ lấy trung bình trên **mọi** cặp trong cụm và cặp không có cạnh tính 0, nên cụm càng thưa thì w̄ càng nhỏ và EEC càng cao. Với cụm mà mọi cạnh đều có trọng số 1, cụm đầy đủ cho EEC = 1,000 ở mọi kích thước, trong khi cụm hình sao hoặc hình chuỗi cho 1,286 khi n = 3, 1,923 khi n = 5 và 3,571 khi n = 10. Dạng đóng của trường hợp cây là n²/(3n − 2), tiệm cận n/3.")
P("Nghĩa là một trang gốc được 9 trang khác chép lại, dù bộ phát hiện bắt đúng cả 9 cạnh, vẫn cho EEC = 3,571 thay vì 1. Đây là cùng một dạng pha loãng mà luận văn dùng để bác dạng Kish toàn cục, chỉ khác chỗ xảy ra: dạng toàn cục pha loãng giữa các cụm, dạng theo cụm pha loãng trong cụm khi đồ thị thưa. Mức pha loãng phụ thuộc hình dạng cụm chứ không chỉ phụ thuộc số cạnh thiếu. Giữ ngẫu nhiên 61% số cạnh của một cụm đầy đủ, tương ứng độ nhạy hiện tại, cho EEC khoảng 1,47 khi n = 5 và 1,56 khi n = 10, nhẹ hơn nhiều so với trường hợp cây.")
P("Hệ quả thực tế là mọi con số EEC trong luận văn được tính trên đồ thị thưa (độ nhạy 0,61, mục 6.3.1) nên mang thêm một phần thổi phồng từ chính công thức, bên cạnh phần đến từ cạnh bị bỏ sót. Hai phần này cùng chiều, nên EEC báo cáo là ước lượng cao. Cách sửa gọn nhất là lấy bao đóng bắc cầu trong mỗi cụm trước khi tính w̄, khi đó mọi cụm liên thông đều cho EEC = 1; việc này đổi mọi con số EEC đã báo cáo nên được ghi thành hướng phát triển (mục 7.3) chứ không áp trong luận văn này.")
P("Cả bốn tiên đề đều được kiểm bằng test đơn vị trong mã nguồn. Mục 4.8 kiểm thêm bằng mô phỏng, để tách sai số của công thức khỏi sai số của bộ phát hiện.")
H(2, "4.5. Tỷ lệ độc lập và cờ đơn nguồn gốc")
EQ("EIR(c) = EEC(c) / N  ∈ (0, 1]")
P("EIR chỉ dùng để hiển thị, vì nó có sàn 1/N nên không thể so sánh trực tiếp giữa các nhận định có N khác nhau. Khi tổng hợp trên nhiều nhận định, cần dùng EIR có trọng số ΣEEC/ΣN. Luận văn không đánh giá riêng EIR. Mọi phép đo ở Chương 6 đều thực hiện trên EEC (mục 6.4). Số cụm nguồn gốc m chính là biến thể EEC_cc của đề cương. Khi N ≥ 2 mà m = 1, nhận định được gắn cờ \"cùng một nguồn gốc\". Biến thể phổ EEC_spec (Vendi) được dùng làm baseline B4 trong TN2.")
H(2, "4.6. Liên tục của trọng số tại ngưỡng")
P("Với trọng số là cosine thô, một cạnh vừa vượt ngưỡng đã mang trọng số xấp xỉ bằng ngưỡng, nên EEC nhảy bậc khi cosine lệch rất nhỏ quanh ngưỡng. Ví dụ một cặp có cosine 0,899 thì không có cạnh nào, còn cosine 0,901 thì có cạnh với trọng số khoảng 0,9.")
P("Hệ thống có tuỳ chọn co giãn σ̃ = (cos − τ)/(1 − τ) để trọng số bắt đầu từ 0 tại ngưỡng, đúng công thức σ̃_sem của đề cương. Kết quả đo độ nhạy nằm ở mục 6.4.2. Cấu hình vận hành giữ dạng thô làm mặc định, vì hiệu chỉnh trên tập dev không phân biệt được hai dạng.")
H(2, "4.7. EEC làm tín hiệu điều khiển")
B(["**Nhận định trọng yếu**: với mỗi nhánh, 3 nhận định có nhiều nguồn nhất.",
   "**Độ phủ EEC**: trung bình của min(EEC, k)/k trên 3 ô nhận định trọng yếu của mọi nhánh (ô trống tính 0), k = 3. Đại lượng này tăng khi một vòng tìm thêm nguồn độc lập hoặc lấp nhánh trống, và đứng yên khi vòng mới chỉ mang về nhận định đơn nguồn.",
   "**Nhánh còn thiếu**: nhánh có nhận định trọng yếu với EEC < k. Truy vấn vòng sau chỉ nhắm các nhánh này.",
   "**Dừng (eec_bao_hoa)**: dừng khi độ phủ EEC tăng ít hơn 0,05 sau một vòng, khi độ phủ đạt tối đa, hoặc khi hết trần 3 vòng / 45 lệnh tìm kiếm.",
   "Các tiêu chí đối chứng có sẵn trong cấu hình: cố định số vòng; đủ số nguồn mỗi nhánh; độ liên quan giảm (ngưỡng 0,5); và tiêu chí nghiêm \"mọi nhận định trọng yếu đạt EEC ≥ k\"."])
P("Tiêu chí bão hoà thay cho tiêu chí nghiêm của đề cương vì trên dữ liệu thật rất ít nhận định đạt EEC ≥ 3 (6,9% nhận định trong báo cáo, Bảng 6.2), nên tiêu chí nghiêm gần như luôn chạy hết trần.")



H(2, "4.8. Mô phỏng: EEC đòi hỏi bộ phát hiện tốt đến mức nào")
P("Hai mục trước định nghĩa EEC trên một đồ thị phụ thuộc cho sẵn. Mục này dùng mô phỏng để tách riêng hai nguồn sai số, sai số của **công thức** và sai số của **bộ phát hiện**, vì trên dữ liệu thật hai thứ đó luôn đi cùng nhau.")
P("Mô phỏng rút số nguồn của mỗi nhận định theo phân bố thật của 50 câu tập dev. Phân bố này lấy trên 921 nhận định có từ hai nguồn trở lên, "
  "rộng hơn tập 737 nhận định *được dẫn trong báo cáo* ở Hình 6.1, và gồm 541 nhận định hai nguồn, 171 nhận định ba nguồn, "
  "83 nhận định bốn nguồn, phần còn lại tới 19 nguồn. Cấu trúc cụm sinh bằng quá trình nhà hàng Trung Hoa với tham số hiệu chỉnh "
  "sao cho 79% nhận định hai nguồn chỉ tương đương một nguồn, đúng tỷ lệ quan sát được ở nhãn người. Mỗi cặp nguồn sau đó "
  "được một bộ phát hiện giả lập quan sát với độ nhạy và độ đặc hiệu cho trước; EEC tính trên đồ thị dự đoán rồi so với số "
  "cụm thật. Chỉ số báo cáo là MAE so với dự đoán hằng số, baseline đã dùng ở mục 6.4.1.")
T(["Điều kiện", "MAE so với số cụm thật"],
  [["EEC theo cụm, đồ thị ĐÚNG", "0,000"],
   ["Hiệu ứng thiết kế Kish toàn cục, đồ thị ĐÚNG", "0,052"],
   ["Dự đoán hằng số (trung vị)", "0,301"]],
  cap="Bảng 4.3. Sai số của riêng công thức khi đồ thị phụ thuộc đúng (2.000 nhận định mô phỏng; sinh bằng scripts/mo_phong_eec.py)", widths=[9, 5])
P("Dòng đầu là phép kiểm tính đúng của cài đặt, không phải một phát hiện. Khi mọi cạnh đều nhị phân và đúng, trọng số trung bình trong mỗi cụm bằng 1 nên cụm nào cũng đếm thành 1. Theo đó, EEC trùng số cụm theo định nghĩa.")
P("Điều đáng nói nằm ở dòng thứ hai. Dạng Kish toàn cục sai 0,052 ngay cả khi đồ thị đúng, vì nó trung bình hoá trọng số trên mọi cặp, kể cả cặp thuộc hai cụm khác nhau. Đây là lý do luận văn áp hiệu ứng thiết kế theo từng cụm.")
P("Hệ quả của dòng đầu là trong khuôn khổ mô phỏng này, sai số quan sát được ở Chương 6 quy về bộ phát hiện chứ không về công thức. Kết luận này gắn với một giả định của mô phỏng, rằng quá trình nhà hàng Trung Hoa sinh ra các cụm đầy đủ nên w̄ bằng đúng 1. Với cụm thưa, bản thân công thức cũng góp sai số theo chiều thổi phồng (mục 4.4), nên phần quy cho bộ phát hiện ở đây là chặn trên của phần thực sự thuộc về nó.")
FIG("mo_phong_eec_yeu_cau.png",
    "Hình 4.2. MAE của EEC trừ MAE của dự đoán hằng số, theo độ nhạy và độ đặc hiệu của bộ phát hiện phụ thuộc "
    "(60 lần lặp × 100 nhận định mỗi ô). Giá trị âm nghĩa là EEC tốt hơn hằng số; đường đen là mức hoà. "
    "Vòng tròn đánh dấu điểm vận hành hiện tại của hệ thống, đo trên nhãn người ở mục 6.3.1 (độ nhạy 0,61 · độ đặc hiệu 0,42). Hộp nét đứt là khoảng tin cậy Wilson 95% của hai giá trị đó, [0,532; 0,684] cho độ nhạy và [0,255; 0,611] cho độ đặc hiệu; độ đặc hiệu chỉ dựa trên 26 cặp độc lập nên dải của nó trải gần hết vùng đang bàn.", width_cm=13.5)
P("Đường đen trong Hình 4.2 là đường hoà, là nơi sai số của EEC bằng sai số của dự đoán hằng số. Đường này thể hiện một yêu cầu định lượng về thời điểm EEC vượt trội hơn dự đoán hằng số. Một là EEC bắt đầu tốt hơn dự đoán hằng số khi độ nhạy đạt khoảng 0,8 với độ đặc hiệu từ 0,6 trở lên. Hai là EEC bắt đầu tốt hơn dự đoán hằng số khi độ nhạy đạt 0,9 với độ đặc hiệu 0,4.")
P("Tại điểm vận hành hiện tại của hệ thống, với độ nhạy 0,61 và độ đặc hiệu 0,42 (mục 6.3.1), mô phỏng dự báo MAE của EEC cao hơn hằng số khoảng 0,21. Mức chênh lệch này sát với mức đo được trên nhãn người ở mục 6.4.1 (+0,205, khoảng tin cậy 95% [+0,050; +0,368]).")
P("Hai số đó nhất quán với nhau, dù không nên đọc là trùng khớp. Khoảng tin cậy của phép đo thật rộng, và MAE của dự đoán hằng số trong mô phỏng (0,301) cao hơn số thực đo (0,212) vì mô phỏng lấy cả nhận định nhiều nguồn còn phép đo thật chỉ có nhận định hai nguồn.")
P("Hình 4.2 còn cho hai nhận xét. Thứ nhất, độ nhạy quyết định gần như toàn bộ kết quả còn độ đặc hiệu ảnh hưởng ít, vì 79% nhận định thực chất chỉ có một nguồn nên báo nhầm một cạnh thường không làm đổi số cụm. Thứ hai, mỗi ô là trung bình của 60 lần lặp nên còn nhiễu Monte Carlo, thấy rõ ở hàng độ nhạy 0,4 không đơn điệu; vị trí đường hoà vì vậy chỉ chính xác trong khoảng ±0,05 theo trục độ nhạy.")
