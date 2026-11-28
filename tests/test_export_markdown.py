"""Test cho phần kết xuất báo cáo.

Trọng tâm là chỗ dễ sai nhất và cũng là lý do trường ``claim_id`` được thêm
vào ``CitedStatement``: chỉ số EEC/IR phải đứng cạnh **đúng** nhận định mà nó
nói về. In lệch cặp thì báo cáo vẫn trông hợp lệ nhưng nói sai về độ tin cậy
của từng nhận định — loại lỗi không ai phát hiện khi đọc.
"""

from __future__ import annotations

from datetime import datetime, timezone

import pytest

from vi_research_agent.config import ReportConfig
from vi_research_agent.export import (
    EEC_CANH_BAO,
    NOI_CUNG_CUM,
    to_markdown,
    to_metrics_csv,
)
from vi_research_agent.models.schemas import (
    BilingualReport,
    EvidenceConflict,
    ResearchPlan,
    SubQuery,
    SubQueryGap,
    DependencyEdge,
    DependencySignal,
    SourceType,
    CitedStatement,
    EvidenceCluster,
    EvidenceMetrics,
    ExtractedEvidence,
    Source,
    SourceLanguage,
    SourceTrustProfile,
)

URL_A = "https://vnexpress.net/bai-a"
URL_B = "https://tuoitre.vn/bai-b"
URL_C = "https://vov.vn/bai-c"


def _bao_cao() -> BilingualReport:
    return BilingualReport(
        query="Chính sách thuế 2025 tác động thế nào?",
        statements=[
            CitedStatement(
                claim_id="claim-mot",
                text_vi="Nhận định một.",
                text_en="Statement one.",
                evidence_ids=["e1", "e2"],
                source_urls=[URL_A, URL_B],
            ),
            CitedStatement(
                claim_id="claim-hai",
                text_vi="Nhận định hai.",
                text_en="Statement two.",
                evidence_ids=["e3"],
                source_urls=[URL_B, URL_C],
            ),
        ],
        summary_vi="Tóm tắt tiếng Việt.",
        summary_en="English summary.",
        evidence_metrics=[
            EvidenceMetrics(
                claim_id="claim-mot",
                raw_source_count=5,
                effective_evidence_count=3.40,
                independence_ratio=0.68,
                clusters=[
                    EvidenceCluster(
                        claim_id="claim-mot",
                        evidence_ids=["e1", "e2", "e9"],
                        average_pairwise_weight=0.8,
                        representative_evidence_id="e1abcdef12",
                    ),
                    EvidenceCluster(
                        claim_id="claim-mot", evidence_ids=["e3"], average_pairwise_weight=0.0
                    ),
                ],
            ),
            EvidenceMetrics(
                claim_id="claim-hai",
                raw_source_count=4,
                effective_evidence_count=1.25,
                independence_ratio=0.31,
            ),
        ],
        generated_at=datetime(2026, 9, 16, 8, 30, tzinfo=timezone.utc),
        glossary_terms_used=["thuế suất"],
    )


def _doan_cua_nhan_dinh(md: str, so: int) -> str:
    """Phần văn bản thuộc riêng nhận định thứ ``so`` (cắt tới tiêu đề kế tiếp)."""
    dau = md.index(f"### {so}. Nhận định")
    sau = md.find("### ", dau + 5)
    ket = md.find("\n## ", dau)
    gioi_han = [i for i in (sau, ket) if i > 0]
    return md[dau : min(gioi_han)] if gioi_han else md[dau:]


def test_chi_so_dung_canh_dung_nhan_dinh() -> None:
    """Cạnh mỗi nhận định là câu tiếng Việt, không phải ký hiệu — nhưng vẫn
    phải là con số của ĐÚNG nhận định đó."""
    md = to_markdown(_bao_cao())

    mot, hai = _doan_cua_nhan_dinh(md, 1), _doan_cua_nhan_dinh(md, 2)
    assert "tương đương 3.4 nguồn độc lập" in mot
    assert "tương đương 1.2 nguồn độc lập" in hai
    assert "3.4 nguồn độc lập" not in hai, "chỉ số nhận định 1 lọt sang nhận định 2"
    assert "EEC=" not in mot, "ký hiệu phải nằm ở phụ lục, không cạnh nhận định"


def test_ky_hieu_eec_ir_van_con_o_phu_luc() -> None:
    """Đổi cách trình bày không được làm mất số liệu dùng cho chương kết quả."""
    md = to_markdown(_bao_cao())

    phu_luc = md.split("## Phụ lục — cách đo độ độc lập")[1]
    assert "3.40" in phu_luc and "0.68" in phu_luc
    assert "1.25" in phu_luc and "0.31" in phu_luc


def test_canh_bao_chi_hien_o_nhan_dinh_duoi_nguong() -> None:
    md = to_markdown(_bao_cao())

    assert "⚠" not in _doan_cua_nhan_dinh(md, 1)  # EEC 3.40
    assert "⚠" in _doan_cua_nhan_dinh(md, 2)  # EEC 1.25
    assert f"EEC` < {EEC_CANH_BAO:g}" in md, "phải in ngưỡng ra chú giải"


def test_trich_dan_danh_so_theo_thu_tu_xuat_hien_va_dung_chung() -> None:
    md = to_markdown(_bao_cao())

    # A=1, B=2 (nhận định 1), C=3 (mới ở nhận định 2); B giữ nguyên số 2.
    assert "Nhận định một. [1][2]" in md
    assert "Nhận định hai. [2][3]" in md
    assert f"1. <{URL_A}>" in md and f"2. <{URL_B}>" in md and f"3. <{URL_C}>" in md


def test_mo_ta_nguon_dung_metadata_cua_source() -> None:
    sources = [
        Source(
            url=URL_A,
            title="Bài A",
            language=SourceLanguage.VI,
            retrieved_via="search_api",
            published_at=datetime(2025, 4, 6, tzinfo=timezone.utc),
        )
    ]
    md = to_markdown(_bao_cao(), sources=sources)

    assert "**Bài A**" in md
    assert "vnexpress.net" in md and "xuất bản 2025-04-06" in md
    # URL không có Source kèm theo vẫn phải xuất hiện trong danh sách nguồn.
    assert f"<{URL_C}>" in md


def test_nhan_dinh_thieu_chi_so_khong_bi_bo_qua() -> None:
    bc = _bao_cao()
    bc.evidence_metrics = [m for m in bc.evidence_metrics if m.claim_id != "claim-hai"]

    md = to_markdown(bc)

    assert "Nhận định hai." in md
    assert "chưa tính được độ độc lập" in _doan_cua_nhan_dinh(md, 2)


def test_chi_so_khong_khop_nhan_dinh_nao_van_vao_bang() -> None:
    """Chỉ số của claim không được viết thành câu vẫn phải hiện, không im lặng bỏ."""
    bc = _bao_cao()
    bc.evidence_metrics.append(
        EvidenceMetrics(
            claim_id="claim-khong-co-cau",
            raw_source_count=3,
            effective_evidence_count=2.5,
            independence_ratio=0.83,
        )
    )

    md = to_markdown(bc)

    assert "claim-kh" in md
    assert "| — |" in md, "không có số thứ tự nhận định thì cột phải là dấu —"


def test_bao_cao_rong_van_ra_tai_lieu_hop_le() -> None:
    bc = BilingualReport(
        query="câu hỏi không có bằng chứng",
        summary_vi="Không tìm thấy bằng chứng đủ tin cậy cho câu hỏi này.",
        summary_en="No sufficiently reliable evidence was found for this query.",
    )

    md = to_markdown(bc)

    assert md.startswith("# câu hỏi không có bằng chứng")
    assert "Không có nhận định nào được bằng chứng hỗ trợ" in md
    assert "###" not in md


@pytest.mark.parametrize(
    "languages, co_vi, co_en",
    [(["vi", "en"], True, True), (["vi"], True, False), (["en"], False, True)],
)
def test_config_languages_quyet_dinh_ngon_ngu_xuat(
    languages: list[str], co_vi: bool, co_en: bool
) -> None:
    md = to_markdown(_bao_cao(), config=ReportConfig(languages=languages))

    assert ("Nhận định một." in md) is co_vi
    assert ("Statement one." in md) is co_en
    assert ("## Tóm tắt" in md) is co_vi
    assert ("## Summary" in md) is co_en


def test_config_tat_trich_dan_va_danh_sach_nguon() -> None:
    md = to_markdown(
        _bao_cao(),
        config=ReportConfig(include_citations=False, include_source_links=False),
    )

    assert "[1]" not in md and "[2]" not in md
    assert "## Nguồn" not in md
    assert "Nhận định một." in md


def test_tat_trich_dan_nhung_giu_danh_sach_nguon_thi_khong_ra_muc_rong() -> None:
    """Số trích dẫn được sinh từ cùng bảng đánh số với danh sách nguồn — tắt
    trích dẫn thì không được để lại mục "Nguồn" rỗng."""
    md = to_markdown(_bao_cao(), config=ReportConfig(include_citations=False))

    assert "## Nguồn\n\n\n" not in md
    assert "## Nguồn" not in md


def test_phu_luc_in_phan_ra_cum_de_kiem_lai_eec() -> None:
    md = to_markdown(_bao_cao())

    assert "Phụ lục" in md
    assert "2 cụm / 5 bằng chứng" in md
    assert "3 bằng chứng, w̄ = 0.80" in md
    assert "đại diện `e1abcdef`" in md


def _bao_cao_ba_nguon_dang_lai() -> tuple[BilingualReport, list[Source], list[ExtractedEvidence]]:
    """Ca then chốt: 3 nguồn đăng lại cùng một bài + 1 nguồn độc lập."""
    sources = [
        Source(id="s1", url=URL_A, title="A", language=SourceLanguage.VI),
        Source(id="s2", url=URL_B, title="B", language=SourceLanguage.VI),
        Source(id="s3", url=URL_C, title="C", language=SourceLanguage.VI),
    ]
    evidence = [
        ExtractedEvidence(id="e1", source_id="s1", claim_id="k", claim="c", quote="q"),
        ExtractedEvidence(id="e2", source_id="s2", claim_id="k", claim="c", quote="q"),
        ExtractedEvidence(id="e3", source_id="s3", claim_id="k", claim="c", quote="q"),
    ]
    report = BilingualReport(
        query="q",
        statements=[
            CitedStatement(
                claim_id="k",
                text_vi="Nhận định.",
                text_en="Statement.",
                evidence_ids=["e1", "e2", "e3"],
                source_urls=[URL_A, URL_B, URL_C],
            )
        ],
        evidence_metrics=[
            EvidenceMetrics(
                claim_id="k",
                raw_source_count=3,
                effective_evidence_count=2.0,
                independence_ratio=0.67,
                clusters=[
                    EvidenceCluster(
                        claim_id="k", evidence_ids=["e1", "e2"], average_pairwise_weight=1.0
                    ),
                    EvidenceCluster(
                        claim_id="k", evidence_ids=["e3"], average_pairwise_weight=0.0
                    ),
                ],
            )
        ],
    )
    return report, sources, evidence


def test_trich_dan_nhom_theo_cum_phu_thuoc() -> None:
    report, sources, evidence = _bao_cao_ba_nguon_dang_lai()

    md = to_markdown(report, sources=sources, evidence=evidence)

    assert f"Nhận định. [1{NOI_CUNG_CUM}2][3]" in md
    assert "[1][2][3]" not in md, "3 nguồn cùng cụm không được hiện như 3 xác nhận độc lập"
    truoc_nhan_dinh = md.split("## Nhận định")[1].split("###")[0]
    assert NOI_CUNG_CUM not in truoc_nhan_dinh, (
        "chú giải ký hiệu phải ở phụ lục — người đọc gặp nội dung trước, "
        "phương pháp sau"
    )
    assert NOI_CUNG_CUM in md.split("## Phụ lục — cách đo độ độc lập")[1]


def test_khong_co_danh_sach_bang_chung_thi_lui_ve_trich_dan_phang() -> None:
    """Đọc lại log cũ không còn danh sách bằng chứng: mất phần nhóm là chấp
    nhận được, mất trích dẫn thì không."""
    report, sources, _ = _bao_cao_ba_nguon_dang_lai()

    md = to_markdown(report, sources=sources)

    assert "Nhận định. [1][2][3]" in md
    assert NOI_CUNG_CUM not in md


def test_url_khong_thuoc_cum_nao_van_duoc_trich_dan() -> None:
    report, sources, evidence = _bao_cao_ba_nguon_dang_lai()
    # Bỏ e3 khỏi mọi cụm — trích dẫn [3] vẫn phải còn.
    report.evidence_metrics[0].clusters = report.evidence_metrics[0].clusters[:1]

    md = to_markdown(report, sources=sources, evidence=evidence)

    assert f"Nhận định. [1{NOI_CUNG_CUM}2][3]" in md


def test_tong_ket_canh_bao_dem_dung_so_nhan_dinh_duoi_nguong() -> None:
    md = to_markdown(_bao_cao())

    # Một nhận định EEC 3.40 (≥ k), một nhận định 4 nguồn nhưng EEC 1.25.
    assert f"| Từ {EEC_CANH_BAO:g} nguồn độc lập trở lên | 1 |" in md
    assert "| Nhiều nguồn nhưng trùng nội dung / cùng một gốc | 1 |" in md
    assert "| Chỉ một nguồn | 0 |" in md
    assert "Được xác nhận rộng nhất: #1 (≈3.4 nguồn độc lập)." in md
    # Dòng tổng kết phải đứng TRƯỚC phần nhận định, không chôn ở cuối báo cáo.
    assert md.index("Độ tin cậy tổng thể") < md.index("## Nhận định và bằng chứng")


def test_tong_ket_khi_khong_nhan_dinh_nao_duoi_nguong() -> None:
    bc = _bao_cao()
    bc.evidence_metrics = [bc.evidence_metrics[0]]  # chỉ giữ EEC 3.40

    md = to_markdown(bc)

    assert f"| Từ {EEC_CANH_BAO:g} nguồn độc lập trở lên | 1 |" in md
    assert "Chỉ một nguồn\" không có nghĩa" not in md
    # ⚠ vẫn còn trong dòng chú giải giải thích ký hiệu; chỗ không được có là
    # phần nhận định và dòng tổng kết.
    assert "⚠" not in _doan_cua_nhan_dinh(md, 1)
    assert "⚠" not in md.split("## Nhận định")[0]


def test_phu_luc_in_loai_tin_hieu_noi_cum() -> None:
    """Cụm do `common_source` nối là suy luận, yếu hơn cụm do `verbatim` nối —
    phụ lục phải nói được vì sao các bằng chứng cùng cụm."""
    report, sources, evidence = _bao_cao_ba_nguon_dang_lai()
    edges = [
        DependencyEdge(
            source_a="e1",
            source_b="e2",
            signal=DependencySignal.COMMON_SOURCE,
            weight=0.9,
        ),
        DependencyEdge(
            source_a="e1",
            source_b="e2",
            signal=DependencySignal.REPUBLISH_OR_SYNDICATION,
            weight=1.0,
        ),
        # Cạnh ra ngoài cụm: không được tính vào cụm {e1, e2}.
        DependencyEdge(
            source_a="e2",
            source_b="e3",
            signal=DependencySignal.CITATION_OR_QUOTE,
            weight=0.95,
        ),
    ]

    md = to_markdown(report, sources=sources, evidence=evidence, edges=edges)

    assert "nối bởi" in md
    assert "`common_source`" in md and "`republish_or_syndication`" in md
    assert "`citation_or_quote`" not in md, "cạnh ra ngoài cụm bị tính vào cụm"


def test_phu_luc_khong_co_canh_thi_khong_in_phan_tin_hieu() -> None:
    md = to_markdown(_bao_cao())

    assert "Phụ lục" in md
    assert "nối bởi" not in md


def test_csv_co_bom_va_mot_dong_moi_chi_so() -> None:
    csv_text = to_metrics_csv(_bao_cao())

    assert csv_text.startswith("\ufeff"), "thiếu BOM thì Excel hỏng dấu tiếng Việt"
    dong = csv_text.lstrip("\ufeff").strip().splitlines()
    assert len(dong) == 3  # tiêu đề + 2 chỉ số
    assert dong[1].startswith("1,claim-mot,5,3.4000,0.6800,2,")
    # Đọc theo TÊN cột, không theo vị trí cuối: cột mới được nối vào sau.
    import csv as _csv

    hang = list(_csv.DictReader(dong))
    assert hang[0]["duoi_nguong_eec"] == "0", "EEC 3.40 không dưới ngưỡng"
    assert hang[1]["duoi_nguong_eec"] == "1", "EEC 1.25 phải bị cờ dưới ngưỡng"
    assert list(hang[0])[-3:] == ["eir_chuan_hoa", "so_nguon_goc", "don_nguon_goc"]


# --- Nguồn học thuật trong danh sách trích dẫn (PLAN §11)


def _nguon_hoc_thuat(**doi_them: object) -> Source:
    truong: dict[str, object] = dict(
        url=URL_A,
        title="Nhận dạng thực thể tiếng Việt",
        language=SourceLanguage.VI,
        retrieved_via="connector:openalex",
        source_type=SourceType.SCHOLARLY,
        venue="Tạp chí Tin học và Điều khiển học",
        doi="10.15625/1813-9663/12345",
    )
    truong.update(doi_them)
    return Source(**truong)  # type: ignore[arg-type]


def test_nguon_hoc_thuat_in_tap_chi_va_doi() -> None:
    """Tạp chí và DOI phải xuất hiện trong mục Nguồn.

    Thiếu hai trường này thì một bài bình duyệt và một trang tin hiện ra
    giống hệt nhau, nên người đọc báo cáo không phân biệt được lớp bằng
    chứng mạnh nhất với lớp yếu nhất.
    """
    md = to_markdown(_bao_cao(), sources=[_nguon_hoc_thuat()])

    assert "Tạp chí Tin học và Điều khiển học" in md
    assert "doi:10.15625/1813-9663/12345" in md
    assert "học thuật" in md


def test_doi_dung_truoc_url_vi_doi_ben_hon() -> None:
    """DOI đứng trước URL: URL trang đích đổi theo hệ thống nhà xuất bản."""
    md = to_markdown(_bao_cao(), sources=[_nguon_hoc_thuat()])
    dong = next(l for l in md.splitlines() if "doi:" in l)

    assert dong.index("doi:") < dong.index(f"<{URL_A}>")


def test_nguon_hoc_thuat_thieu_doi_van_in_duoc() -> None:
    """Bài không có DOI (kỷ yếu hội nghị trong nước) vẫn phải ra một dòng
    hợp lệ, không có chuỗi ``doi:None``."""
    md = to_markdown(_bao_cao(), sources=[_nguon_hoc_thuat(doi=None, venue="")])

    assert "Nhận dạng thực thể tiếng Việt" in md
    assert "doi:" not in md
    assert "None" not in md


def test_nguon_web_khong_bi_gan_nhan_hoc_thuat() -> None:
    """Đối chứng: web là mặc định nên không in nhãn loại nguồn — in "web"
    lên mọi dòng là nhiễu, và nhãn chỉ có nghĩa khi nó hiếm."""
    sources = [
        Source(
            url=URL_A,
            title="Bài A",
            language=SourceLanguage.VI,
            retrieved_via="search_api",
        )
    ]
    md = to_markdown(_bao_cao(), sources=sources)

    assert "học thuật" not in md


def _ho_so_hai_nguon() -> list[SourceTrustProfile]:
    return [
        SourceTrustProfile(
            source_id="s-a",
            url=URL_A,
            ten_hien_thi="vnexpress.net",
            phan_loai="bao_chi",
            nhan_phan_loai="báo chí",
            ngay_cong_bo="2025-04-06",
            lay_qua="API tìm kiếm",
            co_toan_van=True,
            trung_voi_source_ids=["s-b"],
        ),
        SourceTrustProfile(
            source_id="s-b",
            url=URL_B,
            ten_hien_thi="tuoitre.vn",
            lay_qua="trình duyệt dự phòng",
            co_toan_van=False,
            trung_voi_source_ids=["s-a"],
        ),
    ]


def _sources_hai_nguon() -> list[Source]:
    return [
        Source(id="s-a", url=URL_A, title="Bài A", language=SourceLanguage.VI,
               retrieved_via="search_api"),
        Source(id="s-b", url=URL_B, title="Bài B", language=SourceLanguage.VI,
               retrieved_via="browser_fallback"),
    ]


def test_moi_nguon_co_chu_thich_tin_cay_ngay_duoi() -> None:
    md = to_markdown(
        _bao_cao(), sources=_sources_hai_nguon(), profiles=_ho_so_hai_nguon()
    )

    khoi_nguon = md.split("## Nguồn")[1].split("## Phụ lục")[0]
    assert "báo chí" in khoi_nguon
    assert "đăng 2025-04-06" in khoi_nguon
    assert "lấy qua API tìm kiếm" in khoi_nguon


def test_nguon_chi_co_doan_trich_phai_duoc_bao_ra() -> None:
    """Bằng chứng rút từ snippet yếu hơn hẳn bằng chứng đối chiếu toàn văn —
    không được im lặng."""
    md = to_markdown(
        _bao_cao(), sources=_sources_hai_nguon(), profiles=_ho_so_hai_nguon()
    )

    assert "chỉ có đoạn trích" in md
    assert "không rõ ngày đăng" in md


def test_nguon_trung_noi_dung_chi_bang_so_trich_dan() -> None:
    """Nói "trùng với [2]" chứ không in source_id nội bộ — người đọc phải tra
    ngược được về đúng mục trong danh sách nguồn."""
    md = to_markdown(
        _bao_cao(), sources=_sources_hai_nguon(), profiles=_ho_so_hai_nguon()
    )

    assert "Trùng nội dung với [2]" in md
    assert "Trùng nội dung với [1]" in md
    assert "s-a" not in md and "s-b" not in md


def test_khong_co_ho_so_thi_danh_sach_nguon_van_day_du() -> None:
    """Đọc log cũ (chưa có source_profiles) không được mất mục nguồn nào."""
    md = to_markdown(_bao_cao(), sources=_sources_hai_nguon())

    assert f"1. <{URL_A}>" in md or "Bài A" in md
    assert "chỉ có đoạn trích" not in md


_KE_HOACH = ResearchPlan(
    original_query="Chính sách thuế 2025 tác động thế nào?",
    sub_queries=[
        SubQuery(id="sq1", text="mức thuế suất mới", priority=2),
        SubQuery(id="sq2", text="phản ứng của doanh nghiệp", priority=1),
        SubQuery(id="sq3", text="so sánh với khu vực", priority=3),
    ],
)


def _bao_cao_co_nhanh() -> BilingualReport:
    bc = _bao_cao()
    bc.statements[0].sub_query_id = "sq1"
    bc.statements[1].sub_query_id = "sq2"
    bc.unanswered_sub_queries = [SubQueryGap(sub_query_id="sq3", text="so sánh với khu vực")]
    return bc


def test_bao_cao_chia_muc_theo_truy_van_con_theo_thu_tu_uu_tien():
    md = to_markdown(_bao_cao_co_nhanh(), plan=_KE_HOACH)
    assert "### phản ứng của doanh nghiệp" in md
    assert "### mức thuế suất mới" in md
    assert md.index("### phản ứng của doanh nghiệp") < md.index("### mức thuế suất mới")
    # Số thứ tự nhận định là một dãy duy nhất qua các mục: mục bất đồng và
    # phụ lục gọi tên nhận định bằng số này.
    assert "#### 1. Nhận định" in md and "#### 2. Nhận định" in md
    assert "#### 3. Nhận định" not in md


def test_log_cu_khong_co_nhanh_thi_in_phang_nhu_truoc():
    """``runs/*.json`` cũ không có ``sub_query_id``; ép chúng vào một mục đặt
    tên tuỳ tiện là nói với người đọc một cấu trúc mà dữ liệu không có."""
    md = to_markdown(_bao_cao(), plan=_KE_HOACH)
    assert "### 1. Nhận định" in md
    assert "#### 1. Nhận định" not in md


def test_muc_chua_tra_loi_duoc_liet_ke_nhanh_khong_co_bang_chung():
    md = to_markdown(_bao_cao_co_nhanh(), plan=_KE_HOACH)
    khoi = md.split("## Chưa trả lời được")[1]
    assert "- so sánh với khu vực" in khoi
    # Nhánh đã trả lời không được lọt vào đây
    assert "mức thuế suất mới" not in khoi.split("## ")[0]


def test_muc_bat_dong_in_ca_hai_phia_kem_trich_dan():
    bc = _bao_cao_co_nhanh()
    bc.conflicts = [
        EvidenceConflict(
            evidence_id_a="e1",
            evidence_id_b="e3",
            source_url_a=URL_A,
            source_url_b=URL_C,
            loai="so_lieu",
            mo_ta="10% so với 8%",
        )
    ]
    evidence = [
        ExtractedEvidence(id="e1", source_id="sa", claim_id="claim-mot", quote="Thuế suất 10%."),
        ExtractedEvidence(id="e3", source_id="sc", claim_id="claim-hai", quote="Thuế suất 8%."),
    ]
    md = to_markdown(bc, [Source(id="sa", url=URL_A), Source(id="sc", url=URL_C)],
                     evidence=evidence, plan=_KE_HOACH)
    khoi = md.split("## Các điểm nguồn không thống nhất")[1].split("\n## ")[0]
    assert "số liệu lệch nhau" in khoi
    assert "10% so với 8%" in khoi
    # Cả hai phía phải hiện nguyên văn: người đọc tự phán xử, báo cáo không
    # chọn hộ bên nào đúng.
    assert "Thuế suất 10%." in khoi and "Thuế suất 8%." in khoi
    assert "đúng" not in khoi


def test_khong_co_nhan_dinh_nao_van_in_muc_chua_tra_loi_duoc():
    bc = _bao_cao()
    bc.statements = []
    bc.unanswered_sub_queries = [SubQueryGap(sub_query_id="sq1", text="mức thuế suất mới")]
    md = to_markdown(bc, plan=_KE_HOACH)
    assert "## Chưa trả lời được" in md
    assert "- mức thuế suất mới" in md


def test_nguong_du_phong_khop_config_mac_dinh() -> None:
    """Hằng dự phòng dùng khi xuất lại báo cáo cũ không kèm config phải bằng
    ngưỡng mặc định trong config — lệch thì cùng một lần chạy in ra hai kết
    luận "đủ nguồn độc lập" khác nhau tuỳ đường xuất."""
    from vi_research_agent.config import ReportConfig, WorkflowLimits

    assert EEC_CANH_BAO == ReportConfig().eec_warning_threshold == WorkflowLimits().eec_muc_tieu


def test_nhieu_nguon_mot_goc_duoc_noi_thang_ra() -> None:
    """Năm link cùng dẫn về một gốc là trường hợp dễ gây hiểu lầm nhất; câu
    độ tin cậy và dòng tổng kết phải nói thẳng, không chỉ in EEC."""
    bc = _bao_cao()
    m = bc.evidence_metrics[1]
    bc.evidence_metrics[1] = m.model_copy(update={"don_nguon_goc": True, "so_nguon_goc": 1})
    md = to_markdown(bc)
    assert f"cả {m.raw_source_count} nguồn cùng dẫn về một nguồn gốc" in md
    assert "| Nhiều nguồn nhưng trùng nội dung / cùng một gốc | 1 |" in md



def test_tong_ket_chi_dem_nhan_dinh_co_trong_bao_cao_va_noi_so_bi_luoc() -> None:
    """Báo cáo giới hạn số nhận định mỗi mục: mục tổng thể phải nói rõ trình
    bày bao nhiêu trên tổng, và chỉ chia bậc phần người đọc thấy."""
    bc = _bao_cao()
    bc.evidence_metrics.append(
        EvidenceMetrics(claim_id="khong-in", raw_source_count=1, effective_evidence_count=1.0, independence_ratio=1.0)
    )
    md = to_markdown(bc)
    assert "**2/3 nhận định**" in md
    assert "| Chỉ một nguồn | 0 |" in md


def test_tong_ket_khi_moi_nhan_dinh_chi_mot_nguon() -> None:
    """Ca lần chạy 17/10/2026: không còn "⚠ 138/138" — nói chưa có nhận định
    nào được xác nhận độc lập, và giải thích "một nguồn" nghĩa là gì."""
    bc = _bao_cao()
    bc.evidence_metrics = [
        m.model_copy(update={"raw_source_count": 1, "effective_evidence_count": 1.0}) for m in bc.evidence_metrics
    ]
    md = to_markdown(bc)
    assert "| Chỉ một nguồn | 2 |" in md
    assert "Chưa nhận định nào có từ 2 nguồn độc lập" in md
    assert "không có nghĩa là sai" in md
