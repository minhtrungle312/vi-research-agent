"""Nạp cấu hình pipeline từ ``config/default.yaml`` với override qua biến môi trường.

Biến môi trường tiền tố ``VIRA_`` ghi đè các khoá tương ứng, ví dụ:
``VIRA_REPORT_LLM_PROVIDER=openai`` ghi đè ``llm.report.provider``.
"""
from __future__ import annotations

import logging
import os
from functools import lru_cache
from pathlib import Path
from typing import Any, Literal, Optional, Union

import yaml
from dotenv import load_dotenv
from pydantic import BaseModel, Field, model_validator

logger = logging.getLogger(__name__)

_REPO_ROOT = Path(__file__).resolve().parents[2]
_DEFAULT_CONFIG_PATH = _REPO_ROOT / "config" / "default.yaml"

# Ánh xạ biến môi trường override -> đường dẫn khoá lồng nhau trong YAML.
_ENV_OVERRIDES = {
    "VIRA_SNAPSHOT_CHE_DO": ("snapshot", "che_do"),
    "VIRA_NGUON_MXH": ("search", "nguon_mxh"),
    # TN4 phát lại: đổi chiến lược dừng mà không sửa YAML.
    "VIRA_TIEU_CHI_DUNG": ("workflow_limits", "tieu_chi_dung"),
    "VIRA_SO_VONG_TOI_THIEU_DUNG": ("workflow_limits", "so_vong_toi_thieu_dung"),
    "VIRA_GHI_DU_VONG_KHI_PHAT_LAI": ("workflow_limits", "ghi_du_vong_khi_phat_lai"),
    "VIRA_SNAPSHOT_THU_MUC": ("snapshot", "thu_muc"),
    # Chọn hồ sơ mô hình viết báo cáo theo TÊN (vd "qwen_plus", "claude"), đổi
    # cả provider lẫn model cùng lúc. Nên dùng biến này thay cho
    # VIRA_REPORT_LLM_PROVIDER: biến kia chỉ đổi provider, giữ nguyên model,
    # nên đổi sang qwen sẽ gọi Qwen với tên mô hình của Claude.
    "VIRA_REPORT_LLM": ("llm", "report_chon"),
    "VIRA_REPORT_LLM_PROVIDER": ("llm", "report", "provider"),
    "VIRA_SCORING_LLM_PROVIDER": ("llm", "scoring", "provider"),
    "VIRA_SEARCH_PROVIDER": ("search", "provider"),
}


class LLMModelConfig(BaseModel):
    provider: str
    model: str
    temperature: float = 0.2
    endpoint: Optional[str] = None
    # Trần token SINH RA mỗi lượt gọi (phần suy nghĩ + phần chữ cộng chung).
    # None = mặc định của client. Nơi gọi truyền max_tokens tường minh thì
    # giá trị đó thắng.
    max_tokens: Optional[int] = Field(default=None, ge=1)
    # Provider anthropic và qwen. Mô hình đời mới mặc định "suy nghĩ thích ứng":
    # lần chạy thật 17/10/2026, lượt viết báo cáo tiêu hết 8192/8192 token cho
    # phần suy nghĩ và trả về 0 ký tự chữ. None = để mặc định của mô hình.
    thinking: Optional[Literal["disabled", "adaptive"]] = None
    effort: Optional[Literal["low", "medium", "high", "xhigh", "max"]] = None
    # Chỉ có tác dụng ở vai trò report (bước 3 bóc tách dùng report_llm).
    # Biến thể prompt bóc tách và cách so khớp trích dẫn — pipeline/prompt_boc_tach.py.
    # Mặc định = hành vi gốc (prompt viết và đo với Claude). Trong CÙNG một thí
    # nghiệm mọi cấu hình phải dùng cùng một cặp giá trị.
    prompt_boc_tach: Literal["goc", "chat", "chat2"] = "goc"
    so_khop_trich_dan: Literal["chinh_xac", "noi_long"] = "chinh_xac"


class LLMConfig(BaseModel):
    report: LLMModelConfig
    scoring: LLMModelConfig
    local_reader: LLMModelConfig
    # Các hồ sơ THAY THẾ cho vai trò report, chọn bằng report_chon (hoặc biến
    # VIRA_REPORT_LLM). report_chon rỗng hoặc "claude" → dùng khối report ở
    # trên (Claude), tức hành vi trước 07/11/2026 không đổi.
    report_profiles: dict[str, LLMModelConfig] = Field(default_factory=dict)
    report_chon: Optional[str] = None
    # Mô hình RIÊNG cho bước 3 (bóc tách bằng chứng), chọn theo tên hồ sơ trong
    # report_profiles (hoặc "claude" = khối report gốc), hoặc biến
    # VIRA_EXTRACTION_LLM. Rỗng → bước 3 dùng chung mô hình viết báo cáo
    # (hành vi trước 08/11/2026). Dùng cho tổ hợp "Qwen Max bóc tách, Claude
    # viết": bước 3 chiếm ~78% token, bước 6 là phần người đọc nhìn thấy.
    extraction_chon: Optional[str] = None
    extraction: Optional[LLMModelConfig] = None

    @model_validator(mode="after")
    def _ap_ho_so_report(self) -> "LLMConfig":
        import os

        report_goc = self.report
        chon_bt = (os.environ.get("VIRA_EXTRACTION_LLM") or self.extraction_chon or "").strip()
        if chon_bt:
            if chon_bt == "claude":
                self.extraction = report_goc
            elif chon_bt in self.report_profiles:
                self.extraction = self.report_profiles[chon_bt]
            else:
                raise ValueError(
                    f"llm.extraction_chon = {chon_bt!r} không có trong llm.report_profiles "
                    f"(có: {sorted(self.report_profiles) + ['claude']})"
                )
            self.extraction_chon = chon_bt
        chon = (self.report_chon or "").strip()
        if not chon or chon == "claude":
            return self
        if chon not in self.report_profiles:
            raise ValueError(
                f"llm.report_chon = {chon!r} không có trong llm.report_profiles "
                f"(có: {sorted(self.report_profiles) + ['claude']})"
            )
        # Ghi đè report để mọi nơi đọc config.llm.report (factory, run_logger,
        # preflight, nhật ký) thấy đúng mô hình đang dùng, không cần sửa.
        self.report = self.report_profiles[chon]
        return self

    @model_validator(mode="after")
    def _ghi_de_prompt_tu_env(self) -> "LLMConfig":
        """VIRA_PROMPT_BOC_TACH / VIRA_SO_KHOP_TRICH_DAN ghi đè lựa chọn của hồ
        sơ đang dùng — để chạy Claude với prompt mới (so sánh công bằng) mà
        không phải sửa YAML. Chạy SAU khi đã chọn hồ sơ."""
        import os

        upd = {}
        if os.environ.get("VIRA_PROMPT_BOC_TACH"):
            upd["prompt_boc_tach"] = os.environ["VIRA_PROMPT_BOC_TACH"].strip()
        if os.environ.get("VIRA_SO_KHOP_TRICH_DAN"):
            upd["so_khop_trich_dan"] = os.environ["VIRA_SO_KHOP_TRICH_DAN"].strip()
        if upd:
            self.report = LLMModelConfig.model_validate({**self.report.model_dump(), **upd})
            if self.extraction is not None:
                self.extraction = LLMModelConfig.model_validate({**self.extraction.model_dump(), **upd})
        return self

    @property
    def buoc3(self) -> LLMModelConfig:
        """Cấu hình mô hình bóc tách (bước 3): ``extraction`` nếu có, không thì
        ``report``. prompt_boc_tach / so_khop_trich_dan cũng lấy từ đây — đó là
        thuộc tính của mô hình bóc tách, không phải của mô hình viết."""
        return self.extraction or self.report


class ScholarlyConfig(BaseModel):
    """Đầu nối nguồn học thuật (mục 1 proposal: tài liệu khoa học mới phần lớn
    bằng tiếng Anh — Amano và cộng sự, 2023)."""

    enabled: bool = True
    provider: str = "openalex"
    max_results_per_query: int = 5
    """Thấp hơn tìm kiếm web (8) có chủ đích: một truy vấn OpenAlex trả về
    toàn bản ghi đúng loại, không lẫn trang chủ/trang chuyên mục, nên không
    cần lấy dư để bù nhiễu."""
    mailto: str = ""
    """Email liên hệ khai báo với OpenAlex khi không có khoá API (họ phục vụ
    'polite pool' cho request có khai báo). Khoá API đọc từ biến môi trường
    ``OPENALEX_API_KEY``, KHÔNG đặt trong file cấu hình vì file này được
    commit vào repo."""
    only_open_access: bool = False
    """Bật thì chỉ lấy bài truy cập mở. Mặc định tắt: bài trả phí vẫn có tóm
    tắt dùng được làm bằng chứng, và vẫn mang ``referenced_works`` để sinh
    cạnh trích dẫn."""
    fetch_fulltext: bool = True
    """Thử tải PDF truy cập mở để nâng tóm tắt thành toàn văn."""
    max_fulltext_fetches: int = 3
    """Trần số lượt tải PDF mỗi lần chạy. Mỗi lượt là một request nặng (PDF
    paper thường 1-5MB) và nhiều nhà xuất bản chặn client tự động, nên để
    thấp; ngân sách bước (``StepBudget``) vẫn đếm từng lượt."""


class SearchConfig(BaseModel):
    provider: str
    max_results_per_query: int = 8
    browser_fallback_enabled: bool = True
    # Tải lại trực tiếp nguồn tiếng Việt bị MẤT chữ â/Â trong văn bản do API
    # tìm kiếm trả về (gặp 28/46 nguồn ngày 17/10/2026) — xem
    # search/sua_mat_ky_tu.py. Chỉ áp cho nguồn ĐƯỢC CHỌN ĐỂ ĐỌC trong vòng,
    # nên số lượt tải ≤ max_tai_lai_moi_vong. Không tiêu ngân sách tìm kiếm.
    tai_lai_khi_mat_ky_tu: bool = True
    max_tai_lai_moi_vong: int = Field(default=15, ge=0)
    # 14/11/2026: nguồn vẫn mất chữ â sau bước tải lại (trang chặn bot, trả rỗng,
    # trả trang khác — ~38% nguồn có bằng chứng ở phat_lai50) được khôi phục
    # trực tiếp trên văn bản trước khi bóc tách (preprocessing/khoi_phuc_a.py).
    khoi_phuc_mat_ky_tu: bool = False
    # Nguồn mạng xã hội (search/loai_nguon.py, 10/11/2026): loai_bo = không đọc,
    # không thành bằng chứng; danh_dau = đọc nhưng ghi "không phải nguồn uy
    # tín" và không tính vào EEC/IR; giu_nguyen = hành vi cũ (ablation).
    nguon_mxh: Literal["loai_bo", "danh_dau", "giu_nguyen"] = "loai_bo"
    mien_mang_xa_hoi: Optional[list[str]] = None
    """None = danh sách mặc định ``search.loai_nguon.MIEN_MXH_MAC_DINH``."""
    direct_access_domains: list[str] = Field(default_factory=list)
    """Domain ưu tiên truy vấn giới hạn (``include_domains``) — báo/cổng
    thông tin trong nước có thể chưa được index đầy đủ (Bảng 1: 'Động cơ
    tìm kiếm'). Điền theo lĩnh vực thực nghiệm (mục 5.1 proposal)."""
    known_direct_urls: list[str] = Field(default_factory=list)
    """URL cụ thể luôn được fetch trực tiếp qua browser fallback mỗi lần
    chạy (vd: trang tra cứu văn bản pháp luật chính thức), bất kể search API
    có trả về hay không."""
    scholarly: ScholarlyConfig = Field(default_factory=ScholarlyConfig)
    # Đề cương §6.7.3. Chỉ áp cho trang agent TỰ tải (browser fallback).
    ton_trong_robots: bool = True
    gian_cach_truy_cap_giay: float = Field(default=1.0, ge=0.0)


class WorkflowLimits(BaseModel):
    max_steps: int = 25
    min_queries: int = 4
    # Số VÒNG nghiên cứu tối đa (tìm kiếm → bóc tách → đo khoảng trống → tìm
    # tiếp). 1 = luồng tĩnh, chỉ tìm một lượt theo kế hoạch ban đầu.
    #
    # Trước 21/09/2026 khoá này mang tên ấy nhưng chỉ giới hạn vòng nhân bản
    # truy vấn cho đủ ``min_queries`` — tức không có vòng tìm tiếp nào cả.
    # Nay nó mang đúng nghĩa tên nó; sàn ``min_queries`` tự dừng theo số
    # truy vấn nên không cần trần riêng.
    max_search_rounds: int = 3
    # Số nguồn PHÂN BIỆT tối thiểu cho mỗi truy vấn con trước khi coi nhánh
    # đó là đã trả lời. Đếm nguồn chứ không đếm bằng chứng: ba trích dẫn rút
    # từ cùng một bài vẫn là một nguồn, và đó đúng là điều EEC/IR đo.
    min_sources_per_sub_query: int = 2
    # Tiêu chí quyết định nhánh nào còn thiếu (đề cương §5.6, TN4):
    #   eec       — có nhận định trọng yếu với EEC < eec_muc_tieu (MẶC ĐỊNH)
    #   so_nguon  — ít hơn min_sources_per_sub_query nguồn phân biệt; giữ để
    #               chạy đối chứng. Bị lừa bởi bài đăng lại: hai bản sao đếm
    #               là hai nguồn.
    #   co_dinh   — baseline TN4: luôn chạy đủ max_search_rounds vòng (trừ khi
    #               hết ngân sách / vòng trước không thu được nguồn mới); vòng
    #               sau viết lại truy vấn cho MỌI nhánh, không nhắm theo EEC.
    #   lien_quan — baseline TN4: dừng khi nguồn mới của vòng vừa rồi không còn
    #               liên quan (trung bình cosine BGE-M3 của tối đa 5 nguồn mới
    #               liên quan nhất < nguong_dung_lien_quan); vòng sau cũng viết
    #               lại cho mọi nhánh.
    # Hai baseline cố ý KHÔNG nhận thông tin EEC trong prompt viết lại truy
    # vấn: chúng đại diện cho tác tử không có tín hiệu độc lập.
    #   eec_bao_hoa — (08/11/2026) như ``eec`` (nhánh thiếu, truy vấn nhắm nguồn
    #               độc lập, dừng khi mọi nhận định trọng yếu đạt k) VÀ dừng khi
    #               một vòng mới làm độ phủ EEC tăng < nguong_bao_hoa. Lý do: trên
    #               5 lần chạy thật 90–97% nhận định chỉ có 1 nguồn độc lập nên
    #               "mọi nhận định trọng yếu đạt k" không bao giờ thoả, kể cả k=2
    #               — ``eec`` thuần luôn chạy tới hết ngân sách, không khác co_dinh.
    #   eec_nhanh_nguon — (14/11/2026, TN4) EEC vẫn CHỌN NHÁNH và viết truy vấn
    #               như ``eec_bao_hoa``, nhưng DỪNG khi không còn nhánh nào có ít
    #               hơn min_sources_per_sub_query nguồn, và chỉ xét từ vòng
    #               so_vong_toi_thieu_dung. Mô phỏng 50 câu: bão hoà EEC không tốt
    #               hơn dừng ngẫu nhiên cùng chi phí; quy tắc này hơn (+0,0048 độ
    #               phủ, KTC 95% [0,0002; 0,0091]) — xem ket_qua/tn4/.
    tieu_chi_dung: Literal["eec", "eec_bao_hoa", "eec_nhanh_nguon", "so_nguon", "co_dinh", "lien_quan"] = "eec_bao_hoa"
    # Vòng sớm nhất mà tiêu chí dừng được xét (mọi tiêu chí). 1 = hành vi cũ.
    # Không áp cho dừng cứng (trần vòng, ngân sách, không còn nguồn mới).
    so_vong_toi_thieu_dung: int = Field(default=1, ge=1)
    # Chỉ dùng với eec_bao_hoa. Độ phủ EEC = trung bình min(EEC, k)/k trên các
    # ô nhận định trọng yếu (so_nhan_dinh_trong_yeu_moi_nhanh × số nhánh; ô
    # trống = 0), nằm trong [0, 1]. CHƯA hiệu chuẩn — chọn trên tập dev từ
    # phân bố do_phu_eec trong vong_log, không chọn theo kết quả TN4.
    nguong_bao_hoa: float = Field(default=0.05, ge=0.0, le=1.0)
    # Khi snapshot.che_do = "ghi": KHÔNG dừng sớm theo tiêu chí (chỉ dừng khi
    # hết trần vòng / ngân sách / không còn nguồn mới), để snapshot có đủ mọi
    # vòng cho MỌI chiến lược dừng ở TN4 phát lại sau này. Vòng mà tiêu chí lẽ
    # ra đã dừng được ghi ở ThongKeVong.dung_theo_tieu_chi.
    ghi_du_vong: bool = True
    # 13/11/2026 (TN4 offline): cũng chạy đủ vòng khi PHÁT LẠI — tiêu chí dừng chỉ
    # được GHI (dung_theo_tieu_chi), không cắt vòng. Dùng để có bản ghi đủ vòng
    # cho các câu mà lần phát lại đã dừng sớm. Mặc định tắt: hành vi cũ.
    ghi_du_vong_khi_phat_lai: bool = False
    # Chỉ dùng với tieu_chi_dung: lien_quan. CHƯA hiệu chuẩn — chọn trên tập
    # dev (xem phân bố diem_lien_quan_vong trong vong_log), không chọn theo
    # kết quả TN4.
    nguong_dung_lien_quan: float = Field(default=0.5, ge=-1.0, le=1.0)
    # k trong "EEC ≥ k". Cùng giá trị với report.eec_warning_threshold để
    # vòng lặp đuổi theo đúng ngưỡng mà báo cáo dùng để cảnh báo người đọc.
    eec_muc_tieu: float = Field(default=3.0, gt=0.0)
    # Số nhận định nhiều nguồn nhất mỗi nhánh được coi là trọng yếu.
    so_nhan_dinh_trong_yeu_moi_nhanh: int = Field(default=3, ge=1)
    # Hạn mức ĐỌC (bóc tách bằng mô hình) mỗi vòng, TÁCH khỏi max_steps.
    # Trước 17/10/2026 hai việc dùng chung max_steps: với mặc định, tìm kiếm
    # luôn tiêu ~17/25 bước nên bóc tách chỉ còn ~8 nguồn mỗi lần chạy. Nay
    # max_steps chỉ chặn lệnh gọi tìm kiếm; tổng lượt đọc ≤ max_search_rounds
    # × max_nguon_doc_moi_vong. Khi ứng viên nhiều hơn hạn mức, nguồn được
    # chọn theo độ liên quan với câu hỏi (pipeline/xep_nguon.py); phần còn lại
    # là ứng viên của vòng sau.
    max_nguon_doc_moi_vong: int = Field(default=15, ge=1)
    # Loại hẳn nguồn có điểm liên quan (cosine BGE-M3) dưới ngưỡng này. None =
    # tắt: CHƯA hiệu chuẩn, chỉ bật sau khi xem phân bố điểm trên lần chạy thật.
    nguong_lien_quan_toi_thieu: Optional[float] = None


class PreprocessingConfig(BaseModel):
    word_segmenter: str = "underthesea"
    normalize_diacritics: bool = True
    # 15/11/2026: bỏ dòng menu/liên kết của văn bản API trước khi cắt cửa sổ
    # 12.000 ký tự ở bước 3 (preprocessing/loc_phan_thua.py). False = cũ.
    loc_phan_thua: bool = False


class EmbeddingConfig(BaseModel):
    model: str = "BAAI/bge-m3"
    device: str = "cpu"


class EvidenceMergingConfig(BaseModel):
    same_language_similarity_threshold: float = 0.90
    cross_lingual_similarity_threshold: float = 0.85
    # 13/11/2026 (L2/A7): "cosine_tho" = trọng số cạnh nhúng là cosine thô (cũ):
    # cạnh xuất hiện với trọng số ≈ ngưỡng ngay khi vượt ngưỡng, nên EEC/IR nhảy
    # bậc lớn khi cosine lệch 0,002 quanh ngưỡng. "co_gian" = (cos − t)/(1 − t):
    # trọng số bắt đầu từ 0 tại ngưỡng t. Chọn cùng lúc với θ trên tập dev TN2.
    trong_so_nhung: Literal["cosine_tho", "co_gian"] = "cosine_tho"
    enable_signals: dict[str, bool] = Field(default_factory=dict)
    # Trọng số cạnh cho tín hiệu common_source. KHÔNG đặt 1.0 có chủ đích:
    # hai phóng viên đọc cùng một báo cáo vẫn ghi lại độc lập với nhau nên
    # còn một phần nhỏ giá trị xác nhận (sai sót sao chép của bên này không
    # kéo theo bên kia). Nhưng phần lớn giá trị bằng chứng biến mất vì tính
    # đúng đắn của nhận định phụ thuộc hoàn toàn vào tài liệu gốc duy nhất.
    common_source_weight: float = Field(default=0.90, ge=0.0, le=1.0)
    # Số ký tự lấy thêm hai bên quote khi tìm dấu hiệu nguồn gốc trong
    # raw_text. Câu ghi nguồn ("theo Cục Thống kê", "tại Công văn số...")
    # thường nằm ở câu liền kề chứ không nằm trong quote được trích; quét
    # toàn bài thì ngược lại quá rộng, dễ nối hai bài chỉ tình cờ nhắc cùng
    # một văn bản cho hai nhận định khác nhau.
    common_source_context_window: int = Field(default=400, ge=0)
    # Cách gộp nhiều tín hiệu cùng bắt một cặp bằng chứng thành MỘT trọng số
    # cạnh (Đóng góp 1 của đề cương ghi noisy-OR):
    #   max      — trọng số lớn nhất (mặc định, hành vi trước 07/11/2026);
    #   noisy_or — w = 1 − Π_k (1 − α_k · w_k). Cộng dồn bằng chứng từ các tín
    #              hiệu ĐỘC LẬP, nhưng phồng trọng số khi các tín hiệu tương
    #              quan (vd near-duplicate và syndication cùng bật trên một bản
    #              sao). Chọn giữa hai cách là thí nghiệm cắt bỏ, cần nhãn (TN2).
    ket_hop_tin_hieu: Literal["max", "noisy_or"] = "max"
    # α_k cho noisy_or, theo tên tín hiệu (DependencySignal.value). Thiếu = 1.0.
    # CHƯA hiệu chuẩn — ước lượng trên tập dev của TN2.
    he_so_tin_hieu: dict[str, float] = Field(default_factory=dict)


class EvidenceMetricsConfig(BaseModel):
    """Trước đây khoá này có trong YAML nhưng KHÔNG nơi nào đọc — công thức bị
    cố định trong ``evidence/metrics.py``. Nay đã nối vào bước 5 qua
    orchestrator, và giá trị được kiểm tra ngay lúc nạp config."""

    formula: Literal["cluster_design_effect", "global_design_effect"] = (
        "cluster_design_effect"
    )
    # Ngưỡng cạnh θ để tách cụm (chỉ dạng theo cụm). Với các tín hiệu hiện
    # tại mọi cạnh đã vượt ngưỡng phát hiện riêng (≥ 0,6) nên 0,5 KHÔNG đổi
    # kết quả hôm nay; nó chặn việc đồ thị dính thành một khối khi chuyển sang
    # trọng số mềm. CHƯA hiệu chuẩn — phải chọn trên cặp có nhãn (TN2).
    edge_threshold: float = Field(default=0.5, ge=0.0, le=1.0)


class ConflictDetectionConfig(BaseModel):
    """Phát hiện bất đồng giữa các nguồn (``evidence/conflict.py``).

    ``max_pairs`` đặt trần cứng cho chi phí: số cặp gửi đi phân xử không phụ
    thuộc số bằng chứng thu được, nên một lần chạy thu 80 bằng chứng không
    tốn gấp mười lần chạy thu 25. Tầng lọc luật sắp cặp đáng nghi nhất lên
    trước, nên hạ trần làm mất cặp yếu chứ không mất cặp mạnh.

    ``enabled: false`` tắt hẳn (không gọi model chấm điểm) — dùng khi chạy
    thí nghiệm cắt bỏ để đo phần đóng góp của thành phần này.
    """

    enabled: bool = True
    max_pairs: int = 20
    # 10/11/2026: "ngu_nghia" = xếp cặp theo cosine embedding + tín hiệu mốc thời
    # gian (evidence/conflict.py::tim_cap_ung_vien_ngu_nghia); "goc" = cách cũ.
    cach_chon: Literal["goc", "ngu_nghia"] = "goc"
    so_cap_moi_luot: int = Field(default=20, ge=1)
    cos_toi_thieu: float = 0.45
    toi_da_moi_bang_chung: int = Field(default=6, ge=1)
    # 10/11/2026: "co_ngay" = prompt kèm ngày đăng mỗi bên + loại cap_nhat
    # (thông tin đã thay đổi, không phải mâu thuẫn); "goc" = prompt cũ.
    prompt_phan_xu: Literal["goc", "co_ngay"] = "goc"
    loc_lam_tron: bool = False
    gop_trung: bool = False
    # 11/11/2026: lượt kiểm phạm vi trên các cặp đã bị gọi là mâu thuẫn
    # (evidence/conflict.py::kiem_pham_vi). Vai trò mô hình: report (Claude —
    # đã thử trên 73 cặp ghi50), extraction (Qwen) hoặc scoring (Gemini).
    kiem_pham_vi: bool = False
    kiem_pham_vi_llm: Literal["report", "extraction", "scoring"] = "report"
    # 11/11/2026: in các cặp cùng chủ đề thành một mục (gan_nhom_chu_de).
    gop_chu_de: bool = False
    # 13/11/2026: gộp thêm hai cặp CÙNG LOẠI có chung một trích dẫn (cùng nguồn,
    # cùng đoạn trích) dù bên còn lại không giống — phat_lai50 còn lặp chủ đề ở
    # PL-05/06/08, XH-04. Chỉ có tác dụng khi gop_chu_de bật.
    gop_chu_de_chung_trich_dan: bool = False


class ClaimDeduplicationConfig(BaseModel):
    """Ngưỡng gộp các Claim diễn đạt cùng một nhận định bằng câu chữ khác
    nhau (bước 3) — tách khỏi ``evidence_merging`` vì đây là gộp DANH TÍNH
    nhận định, trước khi bước 4 so sánh phụ thuộc giữa các bằng chứng."""

    similarity_threshold: float = 0.85


class DomainCategory(BaseModel):
    """Một nhóm nguồn do người dùng tự định nghĩa, dùng để dán nhãn hiển thị."""

    nhan: str
    domains: list[str] = Field(default_factory=list)


class ReportConfig(BaseModel):
    languages: list[str] = ["vi", "en"]
    synthesis_mode: Literal["single_pass", "per_section"] = "single_pass"
    # Chỉ áp cho per_section. Mỗi mục đưa vào tối đa ngần ấy nhận định, ưu tiên
    # nhận định có nhiều nguồn độc lập nhất (report/sections.py::
    # chon_nhan_dinh_cho_muc). Báo cáo đủ mọi nhận định ngày 17/10/2026 dài
    # ~16.600 từ. None = không giới hạn.
    max_nhan_dinh_moi_muc: Optional[int] = Field(default=6, ge=1)
    # 10/11/2026 (đánh giá ghi50, 82 câu lệch số): số có trong TIÊU ĐỀ nguồn được
    # trích là cờ nhẹ (so_tu_tieu_de), không tính là "lệch số liệu".
    so_tieu_de_la_co_nhe: bool = False
    # Nhận định (do mô hình bóc tách viết) chứa con số KHÔNG có trong trích dẫn
    # của nó, câu hỏi hay tiêu đề nguồn → không đưa phần chữ nhận định vào ngữ
    # cảnh viết mục, chỉ đưa trích dẫn (334/5.343 nhận định của ghi50).
    an_nhan_dinh_co_so_la: bool = False
    # 11/11/2026 (L7): "truy_van" = tiêu đề mục là nguyên văn truy vấn (cũ);
    # "dien_dat_lai" = một lượt gọi diễn đạt lại thành tiêu đề tiếng Việt (không
    # thấy bằng chứng; tiêu đề mang số lạ thì bỏ).
    tieu_de_muc: Literal["truy_van", "dien_dat_lai"] = "truy_van"
    # 13/11/2026: "cu" = dòng độ tin cậy cũ; "ro_rang" = ghi rõ câu trích bao
    # nhiêu trong số nguồn của nhận định, và chỉ nói "cùng một nguồn gốc" khi
    # EEC ≈ 1 (export/markdown.py::_cau_do_tin_cay_ro_rang).
    cau_do_tin_cay: Literal["cu", "ro_rang"] = "cu"
    # 15/11/2026: in "thông tin đã cập nhật" ở mục RIÊNG (True = như 10/11) hay
    # gộp chung mục "không thống nhất" (False). Nhãn mù phat_lai50: chỉ 1/44 cặp
    # của mục riêng được người gán coi là cập nhật, 18/44 là mâu thuẫn thật.
    tach_muc_cap_nhat: bool = True
    # 14/11/2026: câu thuật lại bất đồng phải trích CẢ HAI bên. "tat" = cũ;
    # "hau_kiem" = sau khi viết, thêm id bên kia khi câu chứa số chỉ có trong
    # trích dẫn bên kia (report/verify.py::bo_sung_ben_kia_bat_dong — áp được
    # offline bằng scripts/ap_dung_lai.py); "day_du" = hau_kiem + khối bất đồng
    # trong prompt in id và trích dẫn của cả hai bên, cho phép trích bên kia.
    bat_dong_trich_hai_ben: Literal["tat", "hau_kiem", "day_du"] = "tat"
    """Cách soạn báo cáo: một lượt gọi (bước 6 cũ) hay soạn theo từng mục.

    Giữ cả hai để cắt bỏ được: ``per_section`` tốn N+1 lượt gọi mỗi lần chạy
    nhưng cưỡng chế được "mỗi mục chỉ thấy bằng chứng của nhánh mình" và cho
    ra số liệu kiểm cơ học. ``single_pass`` là đường cũ, dùng làm mốc so."""
    eec_warning_threshold: float = 3.0
    """Dưới ngưỡng này thì nhận định bị đánh dấu ⚠ "chưa đủ xác nhận".

    Giá trị 2.0 hiện là MẶC ĐỊNH CHƯA CÓ CĂN CỨ THỰC NGHIỆM — nó nói "cần ít
    nhất hai nguồn độc lập", một quy ước chứ không phải kết quả đo. Đưa vào
    cấu hình (thay vì để hằng số trong ``export/markdown.py``) để quét được
    ngưỡng trên tập đã gán nhãn và báo cáo lại trong phần thực nghiệm; mọi
    con số ⚠ in ra đều phụ thuộc lựa chọn này."""
    include_citations: bool = True
    include_source_links: bool = True
    glossary_path: str = "../data/glossary/vi_en_academic_terms.json"
    # 14/11/2026 — bảng lĩnh vực v2 (data/glossary/thuat_ngu_linh_vuc_v2.json:
    # sửa nghĩa, tắt mục đa nghĩa, thêm cụm cố định) + cách khớp v2 (cụm dài
    # nhất; Điều/Điểm/Khoản chỉ khi có số hiệu). Mặc định = cũ.
    glossary_linh_vuc: str = "thuat_ngu_linh_vuc.json"
    glossary_khop: Literal["cu", "v2"] = "cu"
    domain_categories: dict[str, DomainCategory] = Field(default_factory=dict)
    """Phân nhóm domain để hiển thị dưới mỗi trích dẫn.

    Cố ý **tách khỏi** ``search.direct_access_domains``: danh sách kia quyết
    định đi lấy nguồn nào nên ảnh hưởng trực tiếp lên IR đo được, còn danh
    sách này chỉ đổi chữ hiển thị. Gộp làm một thì một quyết định trình bày
    sẽ lặng lẽ lái kết quả đo độc lập bằng chứng.
    """


class SnapshotConfig(BaseModel):
    """Đóng băng tầng nguồn (đề cương §6.7.2) — xem ``search/snapshot.py``.

    Quy trình cho thực nghiệm chính: chạy MỘT lần mỗi truy vấn ở ``ghi``, rồi
    mọi cấu hình và mọi lần lặp chạy ở ``phat_lai`` trên cùng thư mục."""

    che_do: Literal["tat", "ghi", "phat_lai"] = "tat"
    thu_muc: str = "data/snapshots/mac_dinh"


class AppConfig(BaseModel):
    llm: LLMConfig
    search: SearchConfig
    workflow_limits: WorkflowLimits
    preprocessing: PreprocessingConfig
    embedding: EmbeddingConfig
    evidence_merging: EvidenceMergingConfig
    evidence_metrics: EvidenceMetricsConfig
    claim_deduplication: ClaimDeduplicationConfig = Field(
        default_factory=ClaimDeduplicationConfig
    )
    conflict_detection: ConflictDetectionConfig = Field(
        default_factory=ConflictDetectionConfig
    )
    report: ReportConfig
    snapshot: SnapshotConfig = Field(default_factory=SnapshotConfig)


def _set_nested(d: dict[str, Any], path: tuple[str, ...], value: Any) -> None:
    cursor = d
    for key in path[:-1]:
        cursor = cursor.setdefault(key, {})
    cursor[path[-1]] = value


def _apply_env_overrides(raw: dict[str, Any]) -> dict[str, Any]:
    for env_name, path in _ENV_OVERRIDES.items():
        value = os.environ.get(env_name)
        if value:
            _set_nested(raw, path, value)
    return raw


def _nap_dotenv() -> None:
    """Nạp ``.env`` nếu đọc được; không đọc được thì cảnh báo, không sập.

    Tệp ``.env`` chứa khoá API nên người dùng hoàn toàn có thể siết quyền
    đọc, và trên máy dùng chung thì nên siết. Trước đây ``PermissionError``
    thoát thẳng ra ngoài ``load_config`` khiến mọi thứ chạm tới cấu hình đều
    chết — kể cả những phần không cần khoá nào (đọc log cũ, xuất báo cáo,
    chạy test). Biến môi trường đặt sẵn ở shell vẫn dùng được bình thường,
    nên hạ xuống mức cảnh báo là đúng: thiếu khoá thật thì lỗi sẽ nổ ở chỗ
    gọi API với thông báo rõ hơn nhiều.
    """
    duong_dan = _REPO_ROOT / ".env"
    try:
        load_dotenv(duong_dan, override=False)
    except OSError as loi:
        logger.warning(
            "Không đọc được %s (%s) — bỏ qua, chỉ dùng biến môi trường có sẵn.",
            duong_dan,
            loi,
        )


@lru_cache(maxsize=1)
def load_config(config_path: Optional[Union[str, Path]] = None) -> AppConfig:
    """Nạp cấu hình. Kết quả được cache — dùng ``load_config.cache_clear()`` trong test."""
    _nap_dotenv()
    path = Path(config_path) if config_path else _DEFAULT_CONFIG_PATH
    with open(path, "r", encoding="utf-8") as f:
        raw = yaml.safe_load(f)
    raw = _apply_env_overrides(raw)
    return AppConfig.model_validate(raw)


def resolve_data_path(relative_to_config: str) -> Path:
    """Ghép đường dẫn tương đối viết trong YAML (gốc = thư mục config/)."""
    return (_REPO_ROOT / "config" / relative_to_config).resolve()
