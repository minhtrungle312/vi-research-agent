# -*- coding: utf-8 -*-
TEN = "Lê Minh Trung"
DE_TAI = "Xây Dựng Tác Tử Nghiên Cứu Sâu Cho Nghiên Cứu Tiếng Việt Dựa Trên Mô Hình Ngôn Ngữ Lớn"
NAM = "2026"


def _cover_line(t, size=12, bold=False, sb=0, sa=0, italic=False):
    p = _ap(d.add_paragraph(style="Cover")); p.paragraph_format.space_before = Pt(sb); p.paragraph_format.space_after = Pt(sa)
    _runs(p, t)
    for r in p.runs:
        r.font.size = Pt(size); r.bold = r.bold or bold; r.italic = italic
    return p


def trang_bia(co_huong_dan):
    _cover_line("MINISTRY OF EDUCATION AND TRAINING", 13, True)
    _cover_line("FPT UNIVERSITY", 13, True, sa=96)
    _cover_line(DE_TAI, 20, True, sa=24)
    _cover_line("by", 12, sa=12)
    _cover_line(TEN, 14, True, sa=48)
    _cover_line("A thesis submitted in conformity with the requirements", 12)
    _cover_line("for the degree of Master of Software Engineering", 12, sa=48 if co_huong_dan else 120)
    if co_huong_dan:
        p = d.add_paragraph(style="Cover"); p.alignment = WD_ALIGN_PARAGRAPH.LEFT; p.paragraph_format.left_indent = Cm(5)
        _runs(p, "**Supervisor:**")
        p = d.add_paragraph(style="Cover"); p.alignment = WD_ALIGN_PARAGRAPH.LEFT; p.paragraph_format.left_indent = Cm(5)
        _runs(p, "TS. Trần Trung Tín")
        _cover_line("", sa=60)
    _cover_line(f"© Copyright by {TEN} {NAM}", 12)


# ---- Section 1: hai trang bìa — không đánh số trang
sec0 = d.sections[0]; _le(sec0); _so_trang(sec0, None)
trang_bia(False)
ngat_trang()
trang_bia(True)

# ---- Section 2: phần đầu — i, ii, iii
section_moi("lowerRoman", 1)
for t, sz in ((DE_TAI, 13), (TEN, 12), ("Degree Master of Software Engineering", 12), ("FPT University", 12), (NAM, 12)):
    _cover_line(t, sz, bold=(t == DE_TAI))
P("Tác tử nghiên cứu sâu đo độ tin cậy bằng số nguồn, trong khi tin tức tiếng Việt dẫn lại cùng một gốc. Luận văn xây dựng tác tử sáu bước, chạy trên 75 câu hỏi, và đo mức phụ thuộc bằng nhãn người: 85,6% cặp nguồn là phụ thuộc, 26/33 nhận định hai nguồn thực chất một nguồn. Hai con số này có ba giới hạn, gồm κ giữa hai người gán 0,07, mẫu không đại diện, và quy ước về mức cùng nguồn gốc. Luận văn hình thức hoá EEC theo hiệu ứng thiết kế Kish trên cụm nguồn gốc, rồi đánh giá chính EEC: sai ít hơn số nguồn thô (0,42 so với 0,79) nhưng chưa vượt dự đoán hằng số, vì bộ phát hiện mới bắt 61,0% quan hệ phụ thuộc. Mô phỏng chỉ ra ngưỡng cần đạt là độ nhạy 0,8.", style="Abstract Text").alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
P("**Từ khoá:** tác tử nghiên cứu sâu, độc lập bằng chứng, số bằng chứng hiệu dụng, tiếng Việt, mô hình ngôn ngữ lớn.", style="Abstract Text")

ngat_trang()
P("Abstract", style="Front Title")
P("Deep research agents present confidence as a source count, while Vietnamese news outlets routinely republish a single original report. This thesis builds a six-step Vietnamese deep research agent, runs it on 75 research questions, and measures dependence with human labels: 85.6% of source pairs are dependent, and 26 of 33 two-source claims are effectively single-source. Three caveats apply: an inter-annotator kappa of 0.07, a stratified sample that is not representative, and the convention that two articles citing the same primary document count as dependent. The thesis formalises an Effective Evidence Count (EEC) from the Kish design effect over provenance clusters, then evaluates EEC itself: it is more accurate than the raw source count (MAE 0.42 versus 0.79) but does not beat a constant predictor, because the dependency detector recovers only 61.0% of labelled dependencies. A simulation gives the threshold the detector must reach, a sensitivity of about 0.8.", style="Abstract Text").alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
P("**Keywords:** deep research agent, evidence independence, effective evidence count, Vietnamese, large language model.", style="Abstract Text")

ngat_trang()
P("Lời cam đoan", style="Front Title")
P("Tôi xin cam đoan luận văn này là công trình nghiên cứu của riêng tôi, được thực hiện dưới sự hướng dẫn của TS. Trần Trung Tín. Các số liệu, kết quả thực nghiệm và chương trình trình bày trong luận văn là trung thực, do chính tôi thực hiện, và chưa từng được công bố trong bất kỳ công trình nào khác. Mọi tài liệu tham khảo đều được trích dẫn đầy đủ theo quy định. Các lần chạy thực nghiệm đều được lưu snapshot và nhật ký gọi mô hình, cho phép kiểm chứng lại toàn bộ con số được báo cáo. Tôi xin chịu hoàn toàn trách nhiệm về nội dung luận văn của mình.").alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
P("Thành phố Hồ Chí Minh, ngày 08 tháng 12 năm 2026").alignment = WD_ALIGN_PARAGRAPH.RIGHT
P("Học viên").alignment = WD_ALIGN_PARAGRAPH.RIGHT
P("Lê Minh Trung").alignment = WD_ALIGN_PARAGRAPH.RIGHT

ngat_trang()
P("Lời cảm ơn", style="Front Title")
P("Để hoàn thành luận văn thạc sĩ với đề tài “Xây dựng tác tử nghiên cứu sâu cho nghiên cứu tiếng Việt dựa trên mô hình ngôn ngữ lớn”, ngoài sự cố gắng của bản thân, tôi đã nhận được rất nhiều sự quan tâm, hướng dẫn và giúp đỡ quý báu từ thầy cô, gia đình, bạn bè và đồng nghiệp.")
P("Trước hết, tôi xin bày tỏ lòng biết ơn sâu sắc tới Thầy TS.Trần Trung Tín, người đã trực tiếp hướng dẫn tôi trong suốt quá trình thực hiện luận văn. Thầy đã tận tình định hướng đề tài, góp ý về phương pháp nghiên cứu và chỉnh sửa từng nội dung của luận văn. Những chỉ dẫn và sự động viên kịp thời của Thầy là nguồn động lực to lớn giúp tôi vượt qua những khó khăn trong quá trình nghiên cứu.")
P("Tôi xin chân thành cảm ơn Ban Giám hiệu, quý Thầy Cô giảng viên cùng các cán bộ, nhân viên của Viện Quản trị & Công nghệ FSB, Trường Đại học FPT đã truyền đạt cho tôi những kiến thức nền tảng quý báu và tạo mọi điều kiện thuận lợi về học tập, nghiên cứu trong suốt thời gian theo học tại Trường.")
P("Tôi cũng xin gửi lời cảm ơn tới quý Thầy Cô trong Hội đồng đánh giá luận văn đã dành thời gian đọc, nhận xét và đóng góp những ý kiến xác đáng, giúp luận văn được hoàn thiện hơn.")
P("Bên cạnh đó, tôi xin cảm ơn các anh chị, bạn bè trong lớp 25MSA23245 và các đồng nghiệp đã luôn sẵn lòng chia sẻ kinh nghiệm, hỗ trợ và động viên tôi trong quá trình học tập và thực hiện đề tài.")
P("Cuối cùng, tôi xin gửi lời biết ơn chân thành nhất tới gia đình, những người đã luôn ở bên, yêu thương, ủng hộ và là chỗ dựa tinh thần vững chắc để tôi yên tâm học tập và hoàn thành luận văn này.")
P("Mặc dù đã nỗ lực hết mình, luận văn chắc chắn khó tránh khỏi những thiếu sót do giới hạn về thời gian và kiến thức. Tôi rất mong nhận được những ý kiến đóng góp quý báu của quý Thầy Cô và bạn đọc để đề tài tiếp tục được hoàn thiện.")
P("Tôi xin trân trọng cảm ơn!")
P("Thành phố Hồ Chí Minh, ngày 08 tháng 12 năm 2026\nHọc viên")

ngat_trang()
P("Mục lục", style="Front Title")
_field(d.add_paragraph(style="Table Text"), 'TOC \\o "1-3" \\h \\z \\u', "")
ngat_trang()
P("Danh mục bảng", style="Front Title")
_field(d.add_paragraph(style="Table Text"), 'TOC \\h \\z \\t "Table Caption,1"', "")
P("Danh mục hình", style="Front Title").paragraph_format.space_before = Pt(36)
_field(d.add_paragraph(style="Table Text"), 'TOC \\h \\z \\t "Figure Caption,1"', "")
P("Danh mục phụ lục", style="Front Title").paragraph_format.space_before = Pt(36)
for t in ("Phụ lục A. Cấu hình chính", "Phụ lục B. Đối chiếu đề cương và hệ thống",
          "Phụ lục C. Hướng dẫn gán nhãn cặp nguồn", "Phụ lục D. Bộ 75 câu hỏi nghiên cứu",
          "Phụ lục E. Lược đồ hai bộ dữ liệu có nhãn", "Phụ lục F. Prompt bóc tách và prompt phân xử bất đồng",
          "Phụ lục G. Trích một báo cáo song ngữ"):
    P(t, style="Table Text").paragraph_format.space_after = Pt(6)

ngat_trang()
P("Danh mục từ viết tắt", style="Front Title")
T(["Viết tắt", "Tiếng Anh", "Tiếng Việt"], [
    ["API", "Application Programming Interface", "Giao diện lập trình ứng dụng"],
    ["AUC", "Area Under the ROC Curve", "Diện tích dưới đường cong ROC"],
    ["DRA", "Deep Research Agent", "Tác tử nghiên cứu sâu"],
    ["ECE", "Expected Calibration Error", "Sai số hiệu chỉnh kỳ vọng"],
    ["EEC", "Effective Evidence Count", "Số bằng chứng hiệu dụng"],
    ["EIR", "Evidence Independence Ratio", "Tỷ lệ độc lập bằng chứng"],
    ["IAA", "Inter-Annotator Agreement", "Độ đồng thuận giữa người gán nhãn"],
    ["LLM", "Large Language Model", "Mô hình ngôn ngữ lớn"],
    ["MAE", "Mean Absolute Error", "Sai số tuyệt đối trung bình"],
    ["MCC", "Matthews Correlation Coefficient", "Hệ số tương quan Matthews"],
    ["NLP", "Natural Language Processing", "Xử lý ngôn ngữ tự nhiên"],
    ["RAG", "Retrieval-Augmented Generation", "Sinh văn bản có tăng cường truy hồi"],
    ["RQ", "Research Question", "Câu hỏi nghiên cứu"],
    ["TN", "—", "Thí nghiệm (TN1–TN4)"],
], widths=[2.5, 6.5, 6.5])
P("Quy ước thuật ngữ của luận văn: recall của bộ phát hiện phụ thuộc gọi là **độ nhạy**, precision gọi là **độ chính xác**; **độ phủ EEC** là tỷ lệ nhận định trọng yếu đã đủ bằng chứng độc lập (mục 4.7); **độ bao phủ bằng chứng** là lượng bằng chứng thu được (H1). Các từ đã thành quy ước kỹ thuật được giữ nguyên tiếng Anh, gồm prompt, snapshot và baseline.", style="Table Text")

P("Danh mục ký hiệu", style="Front Title").paragraph_format.space_before = Pt(24)
T(["Ký hiệu", "Ý nghĩa"], [
    ["N", "Số nguồn thô của một nhận định (mỗi nguồn đếm một lần, mục 4.4)"],
    ["m", "Số cụm nguồn gốc của nhận định, tức số thành phần liên thông của đồ thị phụ thuộc sau ngưỡng θ"],
    ["n_j", "Số nguồn trong cụm j"],
    ["w̄_j", "Trung bình trọng số phụ thuộc trên mọi cặp trong cụm j (cặp không có cạnh tính 0)"],
    ["θ", "Ngưỡng trọng số để giữ một cạnh phụ thuộc; mặc định 0,5 (mục 4.3)"],
    ["EEC", "Số bằng chứng hiệu dụng: Σ_j n_j / (1 + (n_j − 1)·w̄_j), nằm trong khoảng [m, N]"],
    ["EIR", "Tỷ lệ độc lập: EEC / N, nằm trong khoảng (0, 1]"],
    ["D0–D4", "Thang nhãn quan hệ giữa hai nguồn, từ độc lập (D0) tới đăng lại nguyên văn (D4); mục 4.1"],
    ["κ", "Hệ số Cohen kappa, đo độ đồng thuận giữa hai người gán nhãn"],
    ["MCC", "Hệ số tương quan Matthews, dùng khi hai lớp mất cân bằng"],
    ["AUC", "Diện tích dưới đường cong ROC, đo khả năng phân biệt hai lớp"],
    ["MAE", "Sai số tuyệt đối trung bình giữa giá trị dự đoán và giá trị theo nhãn người"],
    ["KTC 95%", "Khoảng tin cậy 95%, ở luận văn này tính bằng bootstrap; đơn vị lấy mẫu ghi ở từng bảng"],
], widths=[2.5, 13.0])

# ---- Section 3: nội dung — đánh số từ 1
GIOI_THIEU_CHUONG.update({
    1: "Chương này trình bày bối cảnh và vấn đề nghiên cứu, bốn câu hỏi nghiên cứu cùng giả thuyết, mục tiêu, đối tượng và phạm vi, các đóng góp, và cấu trúc của luận văn.",
    2: "Chương này tổng quan các công trình liên quan, gồm tác tử nghiên cứu sâu và bộ đánh giá, nền tảng lý thuyết về độc lập của bằng chứng, các chỉ số dư thừa trong học máy và truy hồi, phát hiện trùng lặp xuyên ngôn ngữ, và đặc thù tiếng Việt. Từ đó chương xác định khoảng trống nghiên cứu và đưa ra số liệu về mức trùng lặp trong chính dữ liệu thực nghiệm.",
    3: "Chương này mô tả kiến trúc của tác tử. Phần đầu trình bày các lựa chọn thiết kế cho tiếng Việt, pipeline sáu bước và vòng lặp nghiên cứu. Phần sau trình bày cấu hình mô hình, cơ chế kiểm soát trích dẫn, cách trình bày thông tin tin cậy và bất đồng trong báo cáo, và cơ chế snapshot bảo đảm tái lập.",
    4: "Chương này trình bày đóng góp phương pháp chính: thang phân loại quan hệ phụ thuộc, sáu tín hiệu phát hiện, cách kết hợp tín hiệu thành đồ thị cấp nguồn, định nghĩa hình thức của EEC và EIR, và cách dùng EEC làm tín hiệu điều khiển vòng lặp.",
    5: "Chương này mô tả bộ dữ liệu và bộ đánh giá: các tập câu hỏi và cách chia tập, tập cặp nguồn có nhãn phụ thuộc, tập cặp bất đồng có nhãn, các baseline và bộ chỉ số năm tầng.",
    6: "Chương này trình bày thiết lập thực nghiệm, chi phí, và kết quả theo từng câu hỏi nghiên cứu, cùng phân tích lỗi.",
    7: "Chương này tổng kết kết quả, nêu các giới hạn và mối đe dọa đến tính hợp lệ, và đề xuất hướng phát triển.",
})
TOM_TAT_CHUONG.update({
    1: (7, "Chương 1 đã xác định vấn đề trung tâm (số nguồn không đồng nghĩa với số bằng chứng độc lập), và cụ thể hoá thành bốn câu hỏi nghiên cứu. Chương 2 tiếp theo tổng quan các công trình liên quan để định vị đóng góp của luận văn."),
    2: (8, "Các bộ đánh giá và chỉ số hiện có chưa đo độ độc lập của bằng chứng, chưa dùng tín hiệu nguồn gốc và chưa được xây cho tiếng Việt; số liệu trên dữ liệu thực nghiệm cho thấy 40% tổng số nguồn của các nhận định nhiều nguồn không mang thêm bằng chứng độc lập. Chương 3 mô tả hệ thống được xây dựng để giải quyết vấn đề này."),
    3: (7, "Chương 3 đã mô tả tác tử sáu bước với vòng lặp nghiên cứu động, cấu hình mô hình qua API và cơ chế snapshot cho phép phát lại toàn bộ thực nghiệm. Chương 4 trình bày chi tiết bước 4–5: cách đo độ độc lập của bằng chứng."),
    4: (9, "EEC được định nghĩa là tổng hiệu ứng thiết kế Kish trên các cụm nguồn gốc, với đơn vị đếm là nguồn và sáu tín hiệu phụ thuộc; EEC vừa là chỉ số hiển thị cho người đọc vừa là tín hiệu điều khiển vòng lặp. Mô phỏng ở mục 4.8 cho thấy công thức theo cụm khôi phục đúng số cụm khi đồ thị đúng, và chỉ ra ngưỡng mà bộ phát hiện phải đạt (độ nhạy khoảng 0,8 với độ đặc hiệu từ 0,6), để EEC tốt hơn dự đoán hằng số. Chương 5 mô tả dữ liệu và chỉ số dùng để kiểm chứng các định nghĩa này."),
    5: (6, "Chương 5 đã mô tả 75 câu hỏi chia thành tập phát triển và tập giữ riêng, 400 cặp nguồn và 139 cặp bất đồng có nhãn, bảy baseline và bộ chỉ số năm tầng. Chương 6 trình bày kết quả thực nghiệm."),
    6: (12, "Các kết quả vận hành và thống kê mô tả đã có. TN4 cho thấy với trần ba vòng, dừng theo bão hoà EEC không tốt hơn dừng ngẫu nhiên cùng chi phí; tách vai trò (EEC chọn nhánh, dừng khi mọi nhánh đủ nguồn từ vòng 2), cho cải thiện nhỏ, cùng chiều trên dev và test nhưng chưa đủ rõ để đổi cấu hình. TN3 cho thấy EEC không phân biệt đúng/sai tốt hơn số nguồn thô khi nguồn mạng xã hội bị loại, nhưng định lượng được mức thổi phồng của số nguồn. TN2 cho thấy bộ phát hiện bắt được 61,0% quan hệ phụ thuộc mà người gán xác nhận, nhưng độ chính xác 86,2% xấp xỉ tỷ lệ nền; ba tín hiệu dựa trên nguồn gốc sạch hơn nhưng chỉ phủ 35,7%, với chặn trên 0,54 do 58% cặp phụ thuộc là cặp xuyên ngữ. Chương 7 tổng kết và nêu giới hạn của luận văn."),
})
section_moi("decimal", 1)
_chuong["da_co_h1"] = False
for f in ("seg_ch12.py", "seg_ch34.py", "seg_ch57.py"):
    exec(open(f, encoding="utf-8").read())
_dong_chuong()

# ---- Section 4: tài liệu tham khảo + phụ lục — đánh lại từ 1
section_moi("decimal", 1)
_chuong["da_co_h1"] = False
_REF = open("seg_ref.py", encoding="utf-8").read().replace(
    "    p = d.add_paragraph(r_); p.paragraph_format.left_indent = Cm(0.8); p.paragraph_format.first_line_indent = Cm(-0.8)",
    "    p = d.add_paragraph(r_, style=\"biblio\")")
exec(_REF)
_chuong["da_co_h1"] = True
exec(open("seg_pl_a.py", encoding="utf-8").read())
exec(open("seg_doi_chieu.py", encoding="utf-8").read())
exec(open("seg_pl_cdef.py", encoding="utf-8").read())

# Word hỏi cập nhật trường (mục lục, danh mục bảng) khi mở tệp
st_ = d.settings.element; uf = OxmlElement("w:updateFields"); uf.set(qn("w:val"), "true"); st_.append(uf)
