"""Test đầu nối học thuật, chạy trên payload giả — không gọi mạng.

Hình dạng payload dưới đây lấy từ một bản ghi thật của OpenAlex (đã cắt bớt
các trường không dùng), nên test này pin đúng hợp đồng mà provider phải giữ
với API thật: tóm tắt ở dạng chỉ mục nghịch đảo, DOI ở dạng URL, và
``referenced_works`` ở dạng OpenAlex id.
"""

from __future__ import annotations

import urllib.error

from vi_research_agent.models.schemas import SourceLanguage, SourceType
from vi_research_agent.search.openalex_provider import OpenAlexSearchProvider

WORK = {
    "id": "https://openalex.org/W4399999999",
    "doi": "https://doi.org/10.1016/j.enpol.2024.114001",
    "title": "Carbon border adjustment and Vietnamese steel exports",
    "language": "en",
    "publication_date": "2024-06-01",
    "referenced_works": ["https://openalex.org/W1111111111", "https://openalex.org/W2222222222"],
    "best_oa_location": {
        "landing_page_url": "https://www.sciencedirect.com/science/article/pii/S0301421524001",
        "pdf_url": "https://example.org/oa/paper.pdf",
        "source": {"display_name": "Energy Policy"},
    },
    "primary_location": {"landing_page_url": "https://doi.org/10.1016/j.enpol.2024.114001"},
    "abstract_inverted_index": {
        "Steel": [0],
        "exports": [1],
        "fell": [2],
        "sharply": [3],
    },
}


class _StubProvider(OpenAlexSearchProvider):
    def __init__(self, payload: dict) -> None:
        super().__init__(mailto="", api_key="")
        self.payload = payload
        self.params_da_gui: list[dict] = []

    def _request(self, params: dict) -> dict:  # type: ignore[override]
        self.params_da_gui.append(params)
        return self.payload


def test_dung_lai_tom_tat_tu_chi_muc_nghich_dao() -> None:
    """Không dựng lại được tóm tắt thì nguồn học thuật vào pipeline với
    raw_text rỗng và bị bộ lọc grounding bước 3 loại sạch."""
    source = _StubProvider({"results": [WORK]}).search("thep EU")[0]
    assert source.raw_text == "Steel exports fell sharply"


def test_gan_dung_loai_nguon_va_sieu_du_lieu_hoc_thuat() -> None:
    source = _StubProvider({"results": [WORK]}).search("thep EU")[0]
    assert source.source_type is SourceType.SCHOLARLY
    assert source.venue == "Energy Policy"
    assert source.language is SourceLanguage.EN
    assert source.retrieved_via == "connector:openalex"
    assert source.fulltext_url == "https://example.org/oa/paper.pdf"
    assert source.published_at is not None and source.published_at.year == 2024


def test_giu_ca_hai_dang_doi_va_openalex_id_lam_dinh_danh() -> None:
    """Bài khác có thể dẫn bài này qua OpenAlex id (như ``referenced_works``
    dùng) hoặc qua DOI trần; thiếu một dạng là mất cạnh trích dẫn."""
    source = _StubProvider({"results": [WORK]}).search("thep EU")[0]
    assert source.doi == "10.1016/j.enpol.2024.114001"
    assert "https://openalex.org/W4399999999" in source.external_ids
    assert "10.1016/j.enpol.2024.114001" in source.external_ids
    assert source.referenced_ids == [
        "https://openalex.org/W1111111111",
        "https://openalex.org/W2222222222",
    ]


def test_thieu_tom_tat_van_tra_ve_nguon() -> None:
    """Bài trả phí thường không có tóm tắt. Vẫn phải trả về, vì nó mang
    ``referenced_works`` — tín hiệu trích dẫn không cần văn bản."""
    work = dict(WORK, abstract_inverted_index=None)
    source = _StubProvider({"results": [work]}).search("thep EU")[0]
    assert source.raw_text == ""
    assert source.referenced_ids


def test_loi_mang_tra_ve_list_rong_chu_khong_raise() -> None:
    """Mất nhánh học thuật thì lần chạy vẫn còn nguồn báo; raise ở đây sẽ làm
    vỡ cả pipeline vì một nguồn bổ sung."""

    class _Loi(OpenAlexSearchProvider):
        def _request(self, params: dict) -> dict:  # type: ignore[override]
            raise urllib.error.URLError("khong co mang")

    assert _Loi(api_key="").search("thep EU") == []


def test_gioi_han_per_page_trong_khoang_api_cho_phep() -> None:
    p = _StubProvider({"results": []})
    p.search("x", max_results=500)
    assert p.params_da_gui[0]["per-page"] == "50"


def test_suy_ra_tieng_viet_khi_openalex_khong_khai_bao() -> None:
    """Đo trên kết quả thật (2026-09-16): 1/3 paper trả về cho truy vấn tiếng
    Việt có ``language: null`` dù nội dung hoàn toàn tiếng Việt. Để nguyên
    OTHER thì tín hiệu cùng ngôn ngữ và xuyên ngữ đều phân loại sai cặp chứa
    nguồn đó — sai ở đầu vào của chính EEC/IR."""
    work = dict(
        WORK,
        language=None,
        title="Tác động của Cơ chế Điều chỉnh Biên giới Carbon đến xuất khẩu thép",
        abstract_inverted_index={"Nghiên": [0], "cứu": [1], "này": [2]},
    )
    assert _StubProvider({"results": [work]}).search("thep")[0].language is SourceLanguage.VI


def test_khong_doan_tieng_anh_khi_khong_co_dau_hieu() -> None:
    """Vắng ký tự Việt không có nghĩa là tiếng Anh (có thể Pháp, Trung,
    Nhật...); đoán thành EN sẽ tạo cặp "xuyên ngữ" giả."""
    work = dict(WORK, language=None, title="Zhongguo gangtie chukou", abstract_inverted_index=None)
    assert _StubProvider({"results": [work]}).search("x")[0].language is SourceLanguage.OTHER


def test_ton_trong_ngon_ngu_openalex_da_khai_bao() -> None:
    work = dict(WORK, language="en", title="Carbon border adjustment in Việt Nam")
    assert _StubProvider({"results": [work]}).search("x")[0].language is SourceLanguage.EN
