"""Cấu trúc dữ liệu dùng xuyên suốt pipeline 6 bước.

Các model này là hợp đồng dữ liệu (data contract) giữa các bước trong
``pipeline/``. Being pydantic models, chúng vừa validate dữ liệu, vừa dễ
serialize ra JSON để lưu log thực nghiệm / debug (mục 5.4-5.5 proposal cần
tái lập kết quả).
"""
from __future__ import annotations

import enum
from datetime import datetime, timezone
from typing import Optional, Literal
from urllib.parse import urlparse
from uuid import uuid4

from pydantic import BaseModel, Field, model_validator, field_validator


def _new_id() -> str:
    return uuid4().hex[:12]


def _utcnow() -> datetime:
    return datetime.now(timezone.utc)


# ---------------------------------------------------------------------------
# Bước 1 — Lập kế hoạch
# ---------------------------------------------------------------------------


class SubQuery(BaseModel):
    """Một truy vấn con sinh ra khi phân rã câu hỏi nghiên cứu gốc."""

    id: str = Field(default_factory=_new_id)
    text: str
    rationale: str = ""
    """Vì sao truy vấn này cần thiết (dùng để log/giải thích kế hoạch)."""
    priority: int = 1
    """Số càng nhỏ càng ưu tiên; dùng để sắp thứ tự thực hiện."""


class ResearchPlan(BaseModel):
    """Kế hoạch nghiên cứu sinh ra ở bước 1."""

    original_query: str
    sub_queries: list[SubQuery] = Field(default_factory=list)
    information_needs: list[str] = Field(default_factory=list)
    """Loại thông tin cần tìm, vd: số liệu, văn bản pháp luật, ý kiến chuyên gia."""
    domain_hint: Optional[str] = None
    """Gợi ý lĩnh vực (kinh tế/chính sách, thời sự xã hội, pháp luật...) — mục 5.1."""


# ---------------------------------------------------------------------------
# Bước 2 — Tìm kiếm và truy hồi
# ---------------------------------------------------------------------------


class SourceLanguage(str, enum.Enum):
    VI = "vi"
    EN = "en"
    OTHER = "other"


class SourceType(str, enum.Enum):
    """Loại nguồn, quyết định cách đối xử ở bước đánh giá độc lập.

    Phân biệt này cần thiết vì quan hệ phụ thuộc giữa hai bài BÁO phải suy ra
    từ tín hiệu heuristic (trùng câu, trùng khoá nguồn gốc...), còn giữa hai
    CÔNG BỐ KHOA HỌC thì có sẵn quan hệ trích dẫn tường minh qua danh mục tài
    liệu tham khảo — xem ``DependencySignal.CITATION_OR_QUOTE`` và
    ``evidence/dependency_graph.py::detect_citation_by_identifier``.
    """

    WEB = "web"
    """Báo điện tử, cổng thông tin, cơ sở dữ liệu văn bản — nguồn mặc định."""
    SCHOLARLY = "scholarly"
    """Công bố khoa học lấy qua đầu nối học thuật (OpenAlex...)."""


class Source(BaseModel):
    """Một nguồn thu thập được (trang web, bài báo, tài liệu)."""

    id: str = Field(default_factory=_new_id)
    url: str
    title: str = ""
    raw_text: str = ""
    """Nội dung thô lấy được, trước khi tách từ/chuẩn hoá."""
    language: SourceLanguage = SourceLanguage.OTHER
    retrieved_at: datetime = Field(default_factory=_utcnow)
    retrieved_via: str = "search_api"
    """search_api | browser_fallback | connector:<tên nguồn đặc thù>."""
    published_at: Optional[datetime] = None
    published_at_nguon: Optional[str] = None
    """Ngày đăng lấy từ đâu: ``api`` | ``url`` | ``doan_trich`` | ``nhan_trang``
    (search/ngay_dang.py). None ở run cũ hoặc khi không có ngày."""
    domain: Optional[str] = None

    # --- Chỉ dùng cho nguồn học thuật (source_type=SCHOLARLY) -------------
    source_type: SourceType = SourceType.WEB
    venue: str = ""
    """Tên tạp chí/hội nghị — để báo cáo phân biệt được bài bình duyệt với
    tin tức, và để người đọc luận văn tự phán xử độ tin cậy."""
    doi: Optional[str] = None
    fulltext_url: Optional[str] = None
    """URL PDF truy cập mở, nếu có. Tách khỏi ``url`` (trang đích) vì trang
    đích của bài trả phí vẫn fetch được phần tóm tắt còn PDF thì không, và
    bước 2 cần biết địa chỉ nào đáng tốn một lượt fetch."""
    external_ids: list[str] = Field(default_factory=list)
    """Định danh của CHÍNH công bố này (DOI, OpenAlex work id...). Là list vì
    một công bố thường có nhiều định danh và bài khác có thể trích dẫn nó qua
    bất kỳ định danh nào."""
    referenced_ids: list[str] = Field(default_factory=list)
    """Định danh của các công bố mà bài này TRÍCH DẪN. Cạnh phụ thuộc sinh ra
    khi một phần tử ``external_ids`` của nguồn A nằm trong ``referenced_ids``
    của nguồn B — quan hệ tường minh do nhà xuất bản khai báo, không phải suy
    đoán từ câu chữ, nên là tín hiệu có ground truth duy nhất trong đồ thị."""

    @model_validator(mode="after")
    def _fill_domain_from_url(self) -> "Source":
        """Tự suy ra domain từ URL nếu không truyền — nơi tạo Source (Tavily,
        browser fallback...) trước đây thường quên set domain, khiến
        ``evidence/dependency_graph.py::detect_republish_or_syndication`` luôn
        coi các cặp là "khác domain" (vì domain=None), làm mất tác dụng của
        điều kiện loại trừ "cùng domain không tính là đăng lại chéo trang".
        """
        if self.domain is None and self.url:
            netloc = urlparse(self.url).netloc
            self.domain = netloc.removeprefix("www.") if netloc else None
        return self


# ---------------------------------------------------------------------------
# Bước 3 — Bóc tách thông tin
# ---------------------------------------------------------------------------


class ExtractedEvidence(BaseModel):
    """Một đoạn bằng chứng trích ra từ một Source, gắn với một Claim."""

    id: str = Field(default_factory=_new_id)
    source_id: str
    claim_id: str
    quote: str
    """Đoạn trích nguyên văn hoặc diễn giải sát nghĩa làm bằng chứng."""
    segmented_tokens: list[str] = Field(default_factory=list)
    """Kết quả tách từ tiếng Việt (mục 5.2 'Tiền xử lý'), rỗng nếu nguồn không phải tiếng Việt."""
    embedding: Optional[list[float]] = None
    """Vector nhúng BGE-M3 của quote, dùng cho bước gộp bằng chứng."""
    language: Optional["SourceLanguage"] = None
    """Ngôn ngữ của CHÍNH đoạn trích (preprocessing/ngon_ngu.py), dùng để chọn
    ngưỡng tương đồng ở bước 4. None (run cũ) → dùng ngôn ngữ của nguồn.
    Đo 07/11/2026 trên 4 run: 182/540 bằng chứng có ngôn ngữ trích dẫn khác
    nhãn của trang — chủ yếu trích dẫn tiếng Anh từ trang bị gán ``other``."""


class Claim(BaseModel):
    """Một nhận định cần được hỗ trợ bởi bằng chứng."""

    id: str = Field(default_factory=_new_id)
    text: str
    sub_query_id: Optional[str] = None
    evidence_ids: list[str] = Field(default_factory=list)


# ---------------------------------------------------------------------------
# Bước 4-5 — Gộp bằng chứng & đánh giá bằng chứng (đồ thị phụ thuộc, EEC/IR)
# ---------------------------------------------------------------------------


class DependencySignal(str, enum.Enum):
    """Các tín hiệu cho thấy hai nguồn bằng chứng có quan hệ phụ thuộc.

    Mỗi giá trị tương ứng một hàm sinh cạnh riêng trong
    ``evidence/dependency_graph.py``, có thể bật/tắt độc lập để phục vụ thí
    nghiệm cắt bỏ (mục 5.4 proposal).
    """

    NEAR_DUPLICATE_SAME_LANGUAGE = "near_duplicate_same_language"
    REPUBLISH_OR_SYNDICATION = "republish_or_syndication"
    CITATION_OR_QUOTE = "citation_or_quote"
    # Tách khỏi CITATION_OR_QUOTE có chủ đích: tín hiệu kia suy ra từ câu chữ
    # (quote của bên này nằm trong quote bên kia) nên có thể sai, còn tín hiệu
    # này đọc trực tiếp danh mục tài liệu tham khảo do nhà xuất bản khai báo —
    # là tín hiệu DUY NHẤT trong đồ thị có ground truth. Gộp hai cái vào một
    # giá trị thì thí nghiệm cắt bỏ (mục 5.4) không đo riêng được precision
    # của từng cái, mà đó chính là số liệu PLAN.md §8 mục 5 đang cần.
    CITATION_METADATA = "citation_metadata"
    CROSS_LINGUAL_EQUIVALENCE = "cross_lingual_equivalence"
    # Khác bốn tín hiệu trên ở chỗ không so sánh hai bằng chứng với nhau mà
    # đối chiếu khoá nguồn gốc rút từ văn bản (xem evidence/origin_cues.py):
    # hai bài viết độc lập, câu chữ khác hẳn, vẫn phụ thuộc nhau nếu cùng dẫn
    # lại một tài liệu gốc không nằm trong tập bằng chứng.
    COMMON_SOURCE = "common_source"


class DependencyEdge(BaseModel):
    """Một cạnh trong đồ thị phụ thuộc giữa hai evidence/source."""

    source_a: str
    source_b: str
    signal: DependencySignal
    weight: float = Field(ge=0.0, le=1.0)
    """Cường độ phụ thuộc ước lượng được, dùng để tính w̄ trong EEC (xem PLAN.md §4)."""
    detail: str = ""


class EvidenceCluster(BaseModel):
    """Một thành phần liên thông trong đồ thị phụ thuộc cho một Claim."""

    claim_id: str
    evidence_ids: list[str]
    representative_evidence_id: Optional[str] = None
    """Bằng chứng đại diện của cụm, dùng khi hiển thị trích dẫn trong báo cáo."""
    average_pairwise_weight: float = 0.0


class EvidenceMetrics(BaseModel):
    """Kết quả EEC/IR cho một Claim — xem PLAN.md §4 cho công thức."""

    claim_id: str
    raw_source_count: int
    """N — số NGUỒN phân biệt (nhiều trích dẫn cùng một nguồn tính là một)."""
    effective_evidence_count: float
    """EEC — Kish theo cụm sau ngưỡng θ (mặc định), xem evidence/metrics.py."""
    independence_ratio: float
    """EIR = EEC / N, thuộc (0, 1]. Tên trường giữ "independence_ratio" để run
    cũ, CSDL và giao diện vẫn đọc được; đề cương gọi là EIR."""
    clusters: list[EvidenceCluster] = Field(default_factory=list)
    formula: str = "design_effect"
    so_nguon_goc: Optional[int] = None
    """Số cụm nguồn gốc (thành phần liên thông sau ngưỡng θ) — EEC_cc của đề
    cương. None ở run cũ tính trước 26/09/2026."""
    eir_chuan_hoa: Optional[float] = None
    """EIR* = (EEC − 1)/(N − 1) ∈ [0, 1]: bỏ sàn 1/N của EIR để so được giữa
    các nhận định có số nguồn khác nhau. None khi N < 2 (không xác định)."""
    don_nguon_goc: Optional[bool] = None
    """True khi mọi nguồn dẫn về MỘT cụm nguồn gốc — kể cả N = 1. Đây là
    thông tin người đọc cần nhất: "5 nguồn" mà cùng một gốc thì vẫn là một
    lời khai."""


# ---------------------------------------------------------------------------
# Bước 6 — Tổng hợp và viết báo cáo song ngữ
# ---------------------------------------------------------------------------


class CitedStatement(BaseModel):
    """Một câu/đoạn trong báo cáo kèm trích dẫn nguồn."""

    claim_id: str = ""
    """Nhận định mà câu này diễn đạt lại.

    Có trường này thì báo cáo mới join được với ``EvidenceMetrics.claim_id``,
    tức mới in được EEC/IR **cạnh chính câu** mà chỉ số đó nói về. Trước đây
    bước 6 nhận ``claim_id`` từ LLM, dùng để tra bằng chứng rồi bỏ đi, nên
    ``BilingualReport`` mang cả ``statements`` và ``evidence_metrics`` mà
    không có cách nối hai danh sách — chỉ số chỉ in được thành bảng rời.
    Giá trị luôn do bước 6 gán từ ``Claim.id`` đã đối chiếu, không lấy trực
    tiếp chuỗi LLM trả về.

    Mặc định rỗng để các log lần chạy cũ (``runs/*.json``) vẫn đọc lại được.
    """
    sub_query_id: str = ""
    """Nhánh kế hoạch (bước 1) mà câu này thuộc về.

    ``Claim.sub_query_id`` được gán từ bước 3 và ``evaluation/metrics.py::
    coverage_score`` đã dùng nó để đo độ bao phủ, nhưng bước 6 trước đây bỏ
    qua — nên báo cáo là một danh sách phẳng, không nói được truy vấn con nào
    đã trả lời và truy vấn nào tìm mà không ra gì. Gán xác định từ
    ``Claim.sub_query_id``, không lấy từ chuỗi LLM trả về.

    Rỗng nghĩa là nhận định không gắn được vào nhánh nào (bước 3 cho phép
    ``sub_query_id=null`` khi bằng chứng trả lời thẳng câu hỏi gốc).
    """
    text_vi: str
    text_en: str
    evidence_ids: list[str] = Field(default_factory=list)
    source_urls: list[str] = Field(default_factory=list)

    @field_validator("sub_query_id", mode="before")
    @classmethod
    def _null_thanh_rong(cls, v: object) -> object:
        # Log runs/20261017T090829Z-d6545421.json ghi null cho câu ngoài nhánh
        # (bản 17/10/2026 của report/sections.py gán None thay vì ""): không
        # đổi ở đây thì cả lần chạy đó không đọc lại được — load_run,
        # import_run.py và trang danh sách lần chạy của API đều vỡ.
        return "" if v is None else v


class SubQueryGap(BaseModel):
    """Một truy vấn con của kế hoạch không có nhận định nào trong báo cáo.

    In ra thành mục riêng thay vì bỏ im: người đọc cần phân biệt "đã tìm và
    không có gì" với "không nghĩ tới" — hai thứ này dẫn tới hai hành động
    khác nhau, và chỉ cái thứ nhất mới là kết quả nghiên cứu.
    """

    sub_query_id: str
    text: str
    # Vì sao nhánh không có câu nào. Mặc định giữ nghĩa cũ để log cũ đọc đúng.
    #   khong_co_bang_chung — đã tìm, không bóc được nhận định nào;
    #   loi_soan            — CÓ nhận định nhưng lượt soạn mục hỏng (JSON hỏng,
    #                         bị cắt) — gặp thật 17/10/2026: nhánh 22 nhận định
    #                         bị in thành "không thu được bằng chứng";
    #   cau_bi_loai         — mô hình trả câu nhưng mọi câu sai id bằng chứng.
    ly_do: Literal["khong_co_bang_chung", "loi_soan", "cau_bi_loai"] = "khong_co_bang_chung"
    so_nhan_dinh: int = 0


class EvidenceConflict(BaseModel):
    """Hai bằng chứng từ hai nguồn khác nhau nói ngược nhau.

    Đồ thị phụ thuộc (EEC/IR) đo *trùng lặp* — nhiều nguồn chép lại nhau thì
    đếm thành ít. Nó không nói gì về trường hợp các nguồn **bất đồng**: hai
    bằng chứng mâu thuẫn hiện được xử lý y hệt hai bằng chứng đồng thuận, nên
    chỗ đáng đọc nhất của một báo cáo nghiên cứu lại bị san phẳng thành hai
    câu đứng cạnh nhau.

    Không có trường "bên nào đúng" — phán xử đó cần kiến thức ngoài bằng
    chứng đã thu, và một tác tử tự phân xử rồi chỉ in ra bên nó chọn thì
    người đọc mất luôn cơ hội thấy là có tranh cãi.
    """

    id: str = Field(default_factory=_new_id)
    sub_query_id: Optional[str] = None
    claim_ids: list[str] = Field(default_factory=list)
    evidence_id_a: str
    evidence_id_b: str
    source_url_a: str = ""
    source_url_b: str = ""
    loai: str = ""
    """Loại bất đồng: ``so_lieu`` | ``ket_luan`` | ``thoi_diem`` | ``cap_nhat``
    (từ 10/11/2026: thông tin đã thay đổi theo thời gian — KHÔNG phải mâu
    thuẫn, báo cáo in ở mục riêng)."""
    ben_moi_hon: Optional[str] = None
    """``a`` | ``b`` khi ``loai == "cap_nhat"`` và model xác định được bên mới hơn."""
    mo_ta: str = ""
    """Một câu tiếng Việt nói hai bên lệch nhau ở điểm nào."""
    phat_hien_boi: str = "heuristic+llm"
    """Dấu vết cách phát hiện, để đánh giá riêng phần này khi gán nhãn."""
    nhom: Optional[str] = None
    """Id nhóm chủ đề (= id cặp đại diện) — các cặp cùng chủ đề được in thành MỘT
    mục (``conflict_detection.gop_chu_de``, 11/11/2026). None = không gộp."""
    kiem_pham_vi: Optional[str] = None
    """Kết luận của lượt kiểm phạm vi (11/11/2026): ``mau_thuan`` | ``cap_nhat`` |
    ``khac_pham_vi`` | ``chi_tiet`` | ``chua_kiem`` (lượt kiểm lỗi). None = không chạy."""
    ly_do_kiem: str = ""


class NhanDinhLuoc(BaseModel):
    """Nhận định CÓ bằng chứng nhưng không được viết vào thân báo cáo.

    Đề cương §5.6: nhận định không đạt ngưỡng được đánh dấu, "không loại bỏ
    im lặng". Giới hạn số nhận định mỗi mục (max_nhan_dinh_moi_muc) xếp theo
    EEC nên phần bị lược đúng là phần dưới ngưỡng — trước 07/11/2026 chúng
    chỉ còn trong log. Nay in ở phụ lục báo cáo kèm EEC và link nguồn.
    """

    claim_id: str
    text: str
    sub_query_id: Optional[str] = None
    tieu_de_muc: str = ""
    eec: Optional[float] = None
    so_nguon: int = 0
    urls: list[str] = Field(default_factory=list)
    ly_do: Literal["vuot_gioi_han_muc"] = "vuot_gioi_han_muc"


class BilingualReport(BaseModel):
    """Báo cáo đầu ra mặc định song ngữ Việt-Anh (mục 5.5, 6)."""

    query: str
    tach_muc_cap_nhat: Optional[bool] = None
    """Theo ``report.tach_muc_cap_nhat`` lúc xuất (giao diện đọc trường này);
    None = run cũ → in mục riêng như trước."""
    statements: list[CitedStatement] = Field(default_factory=list)
    summary_vi: str = ""
    summary_en: str = ""
    evidence_metrics: list[EvidenceMetrics] = Field(default_factory=list)
    unanswered_sub_queries: list[SubQueryGap] = Field(default_factory=list)
    conflicts: list[EvidenceConflict] = Field(default_factory=list)
    generated_at: datetime = Field(default_factory=_utcnow)
    glossary_terms_used: list[str] = Field(default_factory=list)
    nhan_dinh_luoc: list[NhanDinhLuoc] = Field(default_factory=list)
    tieu_de_muc: dict[str, str] = Field(default_factory=dict)
    """sub_query_id → tiêu đề mục tiếng Việt (report.tieu_de_muc = dien_dat_lai).
    Rỗng = dùng nguyên văn truy vấn (run cũ, hoặc lượt đặt tiêu đề lỗi)."""
    """Nhận định có bằng chứng nhưng không vào thân bài (xem ``NhanDinhLuoc``)."""
    loi_kiem_bat_dong: Optional[str] = None
    """Bước phát hiện bất đồng bị lỗi (vd mô hình chấm điểm hết hạn mức): báo
    cáo vẫn được viết nhưng CHƯA kiểm bất đồng. Khác ``conflicts == []`` (đã
    kiểm, không thấy) — người đọc không được hiểu nhầm hai trường hợp này."""


# ---------------------------------------------------------------------------
# Trạng thái chung của pipeline (dùng bởi orchestrator)
# ---------------------------------------------------------------------------


class SourceTrustProfile(BaseModel):
    """Chú thích độ tin cậy hiển thị dưới mỗi trích dẫn.

    Mọi trường ở đây đều **suy ra từ dữ liệu đã thu được**, không có trường
    nào là điểm số ước lượng: loại nguồn do bước 2 gán khi lấy nguồn, ngày
    công bố và DOI do chính trang/đầu nối khai báo, ``co_toan_van`` là có hay
    không có ``Source.raw_text``, và ``trung_voi_source_ids`` lấy từ đồ thị
    phụ thuộc. Cố ý không có trường "điểm tin cậy": một con số như vậy phải
    tự đặt quy tắc, mà quy tắc đó thì không kiểm chứng được bằng dữ liệu nào
    trong luận văn.

    Tính một lần ở orchestrator rồi đưa vào ``PipelineState`` để báo cáo
    Markdown và giao diện web đọc cùng một kết quả — lặp lại phép suy diễn ở
    hai nơi chính là lỗi đã gặp với chỉ số EEC/IR (``cli.py`` đọc
    ``state.metrics`` còn export đọc ``report.evidence_metrics``).
    """

    source_id: str
    url: str
    ten_hien_thi: str
    """Tên gọn để in cạnh số trích dẫn: tên tạp chí nếu là công bố khoa học,
    còn lại là domain."""
    phan_loai: str = "chua_phan_loai"
    """Khoá nhóm trong ``report.domain_categories``."""
    nhan_phan_loai: str = "chưa phân loại"
    """Nhãn tiếng Việt của nhóm. Domain không nằm trong danh sách nào thì ghi
    "chưa phân loại" chứ không ghi "khác" — chưa xét khác với đã xét và thấy
    không đáng tin."""
    loai_nguon: SourceType = SourceType.WEB
    ngay_cong_bo: Optional[str] = None
    """Ngày công bố dạng ISO, None nếu trang không khai báo."""
    lay_qua: str = ""
    """Đường lấy được nguồn, đã dịch sang tiếng Việt cho người đọc."""
    co_toan_van: bool = False
    """False nghĩa là chỉ có đoạn trích từ kết quả tìm kiếm. Phải hiện ra cho
    người đọc vì bằng chứng rút từ snippet yếu hơn hẳn bằng chứng đối chiếu
    được với toàn văn."""
    doi: Optional[str] = None
    trung_voi_source_ids: list[str] = Field(default_factory=list)
    """Các nguồn khác cùng cụm phụ thuộc — chính là EEC/IR nói bằng lời:
    những nguồn này không phải xác nhận độc lập."""


class ThongKeVong(BaseModel):
    """Một vòng nghiên cứu: tại sao còn tìm tiếp, tìm gì, thu được gì.

    Ghi lại để Chương 4 trả lời được "vòng động có tăng độ bao phủ hay chỉ
    tăng chi phí" — muốn so được thì phải có số nguồn mới VÀ số truy vấn đã
    tốn của từng vòng, không chỉ tổng cuối cùng.
    """

    vong: int = 1
    so_nhanh_thieu: int = 0
    truy_van_moi: list[str] = Field(default_factory=list)
    truy_van_do_llm: bool = False
    so_nguon_moi: int = 0
    so_bang_chung_moi: int = 0
    # Chỉ có khi tieu_chi_dung = "eec": số nhận định trọng yếu còn EEC < k.
    so_nhan_dinh_duoi_k: Optional[int] = None
    diem_lien_quan_vong: Optional[float] = None
    """Trung bình cosine (BGE-M3) của tối đa 5 nguồn mới liên quan nhất trong
    vòng với câu hỏi + truy vấn con. Ghi ở MỌI tiêu chí dừng để so được giữa
    các cấu hình TN4 và để hiệu chuẩn nguong_dung_lien_quan."""
    ly_do_dung: Optional[str] = None
    do_phu_eec: Optional[float] = None
    """Trung bình min(EEC, k)/k trên các ô nhận định trọng yếu (ô trống = 0).
    Ghi ở mọi tiêu chí có tính EEC trong vòng — đầu vào của eec_bao_hoa và để
    hiệu chuẩn nguong_bao_hoa trên tập dev."""
    dung_theo_tieu_chi: Optional[str] = None
    """Chế độ ghi đủ vòng: lý do mà tiêu chí LẼ RA đã dừng ở vòng này (vòng
    vẫn chạy tiếp để snapshot đủ dữ liệu cho mọi chiến lược)."""


def cong_don_thong_ke(
    cu: "Optional[ThongKeBocTach]", moi: "ThongKeBocTach"
) -> "ThongKeBocTach":
    """Cộng dồn phễu bước 3 qua nhiều vòng nghiên cứu.

    Gán đè thay vì cộng dồn sẽ làm phễu chỉ còn số của vòng cuối — tức tỷ lệ
    bịa trích dẫn báo cáo ở Chương 4 thấp hơn thực tế đúng bằng phần đã bị
    ghi đè.
    """
    if cu is None:
        return moi.model_copy()
    # Cộng MỌI trường (không liệt kê tay): bản liệt kê tay trước 08/11/2026 bỏ
    # sót so_trich_dan_khop_noi_long khi trường đó được thêm vào.
    return ThongKeBocTach(
        **{k: getattr(cu, k) + getattr(moi, k) for k in ThongKeBocTach.model_fields}
    )


class TruyVanDaPhat(BaseModel):
    """Một lần phát truy vấn (hoặc fetch URL) ở bước 2.

    Ghi ở mức ĐÃ PHÁT RA chứ không phải đã lập kế hoạch: biến thể sinh thêm
    để chạm sàn ``min_queries`` và các URL fetch trực tiếp đều tốn ngân sách
    thật, nên đều phải nằm ở đây. Mục phương pháp của báo cáo lấy từ bảng này
    — nếu chỉ có số đếm thì không nói được đã tìm NHƯ THẾ NÀO.
    """

    loai: str
    """``tim_kiem`` | ``tim_kiem_domain`` | ``url_truc_tiep`` | ``hoc_thuat`` | ``toan_van``."""
    noi_dung: str
    """Nguyên văn truy vấn, hoặc URL với ``url_truc_tiep``/``toan_van``."""
    so_nguon_moi: int = 0
    # Vòng nghiên cứu phát ra truy vấn này. Không có cột này thì không tách
    # được nguồn thu ở vòng 1 với nguồn thu nhờ vòng tìm tiếp.
    vong: int = 1
    loi: Optional[str] = None
    """Lỗi khi phát truy vấn này (11/11/2026: một lỗi tìm kiếm/tải PDF không còn
    làm vỡ cả lần chạy — truy vấn đó trả 0 nguồn và lỗi ghi ở đây)."""
    """Số nguồn MỚI (sau khử trùng URL) mà lần phát này đóng góp. Truy vấn trả
    về toàn nguồn đã thấy vẫn tốn một bước ngân sách — chỗ này cho thấy điều
    đó thay vì giấu đi."""


class ThongKeBocTach(BaseModel):
    """Phễu bước 3: mỗi mục bị loại ở đây là một mục không bao giờ vào báo cáo.

    Thiếu bảng này thì ở Chương 4, "nguồn không cho bằng chứng nào" và "model
    trả JSON hỏng cho nguồn đó" nhìn giống hệt nhau.
    """

    so_nguon_dua_vao: int = 0
    so_nguon_json_hong: int = 0
    so_muc_thieu_truong: int = 0
    so_muc_id_sai: int = 0
    """Mục vẫn được giữ, chỉ bị bỏ liên kết nhánh — đếm riêng để không lẫn với mục bị loại."""
    so_trich_dan_khong_nguyen_van: int = 0
    """Tỷ lệ bịa trích dẫn của model — con số đáng báo cáo, không phải chi tiết cài đặt."""
    so_muc_giu_lai: int = 0
    so_trich_dan_khop_noi_long: int = 0
    so_nhan_dinh_meta: int = 0
    """Mục bị loại vì nhận định nói về chính tài liệu ("tài liệu này không đề
    cập…") — chỉ đếm với biến thể prompt có bật lọc (chat2)."""
    """Mục được giữ NHỜ so khớp nới lỏng (lệch khoảng trắng/Unicode/dấu câu);
    trích dẫn đã được thay bằng đoạn gốc của nguồn. Luôn 0 với ``chinh_xac``."""


class LoiKiemTra(BaseModel):
    loai: str
    """``id_khong_ton_tai`` | ``cau_khong_trich_dan`` | ``so_khong_co_trong_trich_dan``
    | ``so_tu_cau_hoi`` (cờ NHẸ: số không có trong trích dẫn nhưng có trong câu
    hỏi người dùng — vd "năm 2026", "Luật … 2025", số hiệu văn bản)."""
    sub_query_id: str = ""
    trich_cau: str = ""
    chi_tiet: str = ""


class KetQuaKiemTra(BaseModel):
    """Kết quả một lượt kiểm cơ học báo cáo (``report/verify.py``).

    Đặt trong ``schemas`` cùng các model khác để ``PipelineState`` mang được
    nó mà không tạo vòng import giữa lớp lõi và lớp báo cáo."""
    so_cau: int = 0
    so_cau_khong_trich_dan: int = 0
    so_id_khong_ton_tai: int = 0
    so_cau_co_so_lieu_lech: int = 0
    so_cau_co_so_tu_cau_hoi: int = 0
    so_cau_co_so_tu_tieu_de: int = 0
    """Câu mà mọi số lệch (ngoài số từ câu hỏi) đều có trong TIÊU ĐỀ nguồn được
    trích — cờ nhẹ, từ 10/11/2026 (47/82 câu lệch của ghi50)."""
    """Câu mà MỌI số lệch đều có trong câu hỏi gốc (tách khỏi so_cau_co_so_lieu_lech
    từ 08/11/2026: 11/12 câu bị cờ ở hai lần chạy XH-03/PL-02 thuộc loại này)."""
    so_so_lieu_kiem: int = 0
    loi: list[LoiKiemTra] = Field(default_factory=list)

    @property
    def dat(self) -> bool:
        """Không phát hiện sai lệch cơ học nào. Không đồng nghĩa 'báo cáo đúng'."""
        return not self.loi

    def ty_le_cau_sach(self) -> float:
        if self.so_cau == 0:
            return 1.0
        ban = {
            (l.sub_query_id, l.trich_cau)
            for l in self.loi
            if l.loai not in ("id_khong_ton_tai", "so_tu_cau_hoi")
        }
        return (self.so_cau - len(ban)) / self.so_cau


class PipelineState(BaseModel):
    """Trạng thái tích luỹ qua 6 bước — truyền xuyên suốt orchestrator.

    Tách riêng khỏi từng bước để mỗi bước (``pipeline/step*.py``) chỉ cần đọc
    những gì nó cần và trả về phần cập nhật của mình, giúp việc thử nghiệm và
    unit test từng bước không phụ thuộc lẫn nhau.
    """

    plan: Optional[ResearchPlan] = None
    sources: list[Source] = Field(default_factory=list)
    claims: list[Claim] = Field(default_factory=list)
    evidence: list[ExtractedEvidence] = Field(default_factory=list)
    dependency_edges: list[DependencyEdge] = Field(default_factory=list)
    metrics: list[EvidenceMetrics] = Field(default_factory=list)
    source_profiles: list[SourceTrustProfile] = Field(default_factory=list)
    """Chú thích tin cậy theo từng nguồn. Mặc định rỗng để log các lần chạy
    cũ trong ``runs/`` vẫn đọc lại được."""
    report: Optional[BilingualReport] = None

    steps_taken: int = 0
    queries_issued: int = 0
    """Dùng để đối chiếu với ``workflow_limits`` (Bảng 1: 'động nhưng có kiểm soát')."""

    seen_urls: list[str] = Field(default_factory=list)
    """URL đã thu thập, giữ Ở ĐÂY chứ không trong thân hàm tìm kiếm.

    Trước đây tập này là biến cục bộ của ``search_and_retrieve``, nên gọi bước
    2 lần thứ hai (vòng tìm tiếp) sẽ thu lại đúng các URL cũ và cấp
    ``Source.id`` mới; đồ thị phụ thuộc coi hai bản sao là hai nguồn độc lập
    và EEC phồng lên — sai ở đúng đại lượng trung tâm của luận văn."""
    conflicts: list[EvidenceConflict] = Field(default_factory=list)
    """Các điểm nguồn không thống nhất, phát hiện ở bước 6.

    Để trên state (không chỉ nằm trong ``report``) vì đây là kết quả của lớp
    LÕI: nó tính từ bằng chứng và cạnh phụ thuộc, không phụ thuộc cách viết
    báo cáo. Lớp báo cáo nhận nó qua bundle như mọi dữ kiện khác."""
    bao_cao_kiem_tra: Optional[KetQuaKiemTra] = None
    """Kết quả kiểm cơ học báo cáo — rỗng nếu chạy chế độ một lượt."""
    query_log: list[TruyVanDaPhat] = Field(default_factory=list)
    so_vong: int = 1
    vong_log: list[ThongKeVong] = Field(default_factory=list)
    extraction_stats: Optional[ThongKeBocTach] = None
    bat_dong_bi_loai: list[EvidenceConflict] = Field(default_factory=list)
    """Cặp phân xử gọi là mâu thuẫn nhưng lượt kiểm phạm vi kết luận khác phạm vi
    / chỉ chi tiết hơn — không in vào báo cáo, giữ lại để kiểm và gán nhãn."""
    # Điền khi lần chạy vỡ giữa chừng: kiểu + thông điệp lỗi, và bước đang chạy.
    # Log dở dang ghi vào runs/do_dang/, không vào runs/ (xem cli.py).
    loi: Optional[str] = None
    het_han_muc: Optional[str] = None
    """Một mô hình/dịch vụ báo HẾT HẠN MỨC ở bước phụ (vd Gemini ở bước phát
    hiện bất đồng) — lần chạy vẫn hoàn tất, nhưng script hàng loạt phải dừng
    cả đợt (llm/han_muc.py)."""
    """Phễu bước 3 của lần chạy gần nhất; ``None`` với log cũ trong ``runs/``."""
