# ---------------------------------------------------------------- phụ lục
H(1, "Phụ lục A. Cấu hình chính")
T(["Tham số", "Giá trị"], [
    ["preprocessing.loc_phan_thua", "true, bỏ dòng menu/liên kết trước khi cắt cửa sổ 12.000 ký tự ở bước 3"],
    ["evidence_metrics.formula", "cluster_design_effect (dạng toàn cục: global_design_effect)"],
    ["evidence_metrics.edge_threshold (θ)", "0,5, khoá 15/11/2026 (hiệu chỉnh trên tn2_dev không cải thiện)"],
    ["same_language_similarity_threshold / cross_lingual_similarity_threshold", "0,90 / 0,70"],
    ["ket_hop_tin_hieu", "max (tuỳ chọn noisy_or)"],
    ["trong_so_nhung", "cosine_tho (tuỳ chọn co_gian)"],
    ["common_source_weight / cửa sổ ngữ cảnh", "0,90 / 400 ký tự"],
    ["workflow_limits", "max_search_rounds 3; max_steps 45; min_queries 4; max_nguon_doc_moi_vong 15; tieu_chi_dung eec_bao_hoa; nguong_bao_hoa 0,05; eec_muc_tieu k = 3; 3 nhận định trọng yếu/nhánh"],
    ["search", "Tavily, 8 kết quả/truy vấn; OpenAlex 5 kết quả, tải toàn văn tối đa 3; tải lại khi mất ký tự; tôn trọng robots.txt, giãn cách 1 giây; nguon_mxh: loai_bo; khôi phục chữ â trên văn bản (khoi_phuc_mat_ky_tu)"],
    ["conflict_detection", "cach_chon ngu_nghia; max_pairs 60; cos_toi_thieu 0,45; prompt_phan_xu co_ngay; loc_lam_tron; gop_trung; kiem_pham_vi TẮT từ 15/11/2026 (nhãn mù: không phân biệt được); gop_chu_de"],
    ["report", "song ngữ vi/en; tiêu đề mục diễn đạt lại; dòng độ tin cậy kiểu ro_rang; ngưỡng cảnh báo EEC 3; tach_muc_cap_nhat false (gộp một mục bất đồng); bat_dong_trich_hai_ben day_du; bảng thuật ngữ v2"],
], cap="Bảng A.1. Cấu hình (config/default.yaml)", widths=[6.5, 10])
