"""Lớp báo cáo chỉ được sắp xếp và diễn đạt — các test ở đây pin đúng bốn
ràng buộc đó, và pin bộ kiểm cơ học không báo động giả."""
from fakes import FakeLLMClient

from vi_research_agent.config import load_config
from vi_research_agent.models.schemas import (
    Claim,
    EvidenceConflict,
    ExtractedEvidence,
    PipelineState,
    ResearchPlan,
    Source,
    SubQuery,
)
from vi_research_agent.report import bundle as bd
from vi_research_agent.report.sections import soan_theo_muc
from vi_research_agent.report.verify import dong_tom_tat, kiem_tra


def _bundle() -> bd.EvidenceBundle:
    st = PipelineState()
    st.plan = ResearchPlan(
        original_query="học phí đại học 2025",
        sub_queries=[
            SubQuery(id="sq1", text="mức trần học phí", priority=1),
            SubQuery(id="sq2", text="lộ trình áp dụng", priority=2),
        ],
    )
    st.sources = [
        Source(id="s1", url="https://vnexpress.net/a", title="VnExpress"),
        Source(id="s2", url="https://tuoitre.vn/b", title="Tuổi Trẻ"),
    ]
    st.claims = [
        Claim(id="c1", text="Trần học phí tăng 10%", sub_query_id="sq1"),
        Claim(id="c2", text="Áp dụng từ năm học 2025-2026", sub_query_id="sq2"),
    ]
    st.evidence = [
        ExtractedEvidence(
            id="e1", claim_id="c1", source_id="s1", quote="trần học phí tăng 10%"
        ),
        ExtractedEvidence(
            id="e2", claim_id="c2", source_id="s2", quote="áp dụng từ năm học 2025-2026"
        ),
    ]
    return bd.tu_state(st, load_config())


def _tra_loi(*payloads):
    return FakeLLMClient(json_responses=list(payloads))


_TOM_TAT = {"summary_vi": "Học phí tăng 10%.", "summary_en": "Tuition rises 10%."}


def test_moi_muc_chi_thay_bang_chung_cua_nhanh_minh():
    """Ràng buộc (2): ngữ cảnh mục sq1 không được chứa bằng chứng của sq2."""
    b = _bundle()
    llm = _tra_loi(
        {"cau": [{"text_vi": "Trần học phí tăng 10%.", "text_en": "x", "evidence_ids": ["e1"]}]},
        {"cau": [{"text_vi": "Áp dụng từ năm học 2025-2026.", "text_en": "y", "evidence_ids": ["e2"]}]},
        _TOM_TAT,
    )
    bao_cao = soan_theo_muc(b, llm)
    ngu_canh_sq1 = llm.calls[0]["messages"][0].content
    assert "e1" in ngu_canh_sq1 and "e2" not in ngu_canh_sq1
    assert [m.tieu_de for m in bao_cao.muc] == ["mức trần học phí", "lộ trình áp dụng"]
    assert bao_cao.so_luot_goi_mo_hinh == 3  # 2 mục + 1 tóm tắt


def test_dan_y_lay_tu_ke_hoach_khong_phai_tu_mo_hinh():
    """Ràng buộc (1): mô hình trả về tiêu đề khác cũng không đổi được dàn ý."""
    b = _bundle()
    llm = _tra_loi(
        {"tieu_de": "Mục do mô hình tự đặt",
         "cau": [{"text_vi": "Tăng 10%.", "text_en": "x", "evidence_ids": ["e1"]}]},
        {"cau": [{"text_vi": "Từ 2025.", "text_en": "y", "evidence_ids": ["e2"]}]},
        _TOM_TAT,
    )
    bao_cao = soan_theo_muc(b, llm)
    assert [m.sub_query_id for m in bao_cao.muc] == ["sq1", "sq2"]
    assert all(m.tieu_de != "Mục do mô hình tự đặt" for m in bao_cao.muc)


def test_cau_khong_co_id_hop_le_bi_loai_tai_cho():
    """Ràng buộc (3): id bịa bị chặn ở lớp soạn, không lọt xuống bộ kiểm."""
    b = _bundle()
    llm = _tra_loi(
        {"cau": [
            {"text_vi": "Câu không nguồn.", "text_en": "x", "evidence_ids": []},
            {"text_vi": "Câu id bịa.", "text_en": "y", "evidence_ids": ["e-khong-co"]},
            {"text_vi": "Trần học phí tăng 10%.", "text_en": "z", "evidence_ids": ["e1"]},
        ]},
        {"cau": [{"text_vi": "Từ 2025-2026.", "text_en": "y", "evidence_ids": ["e2"]}]},
        _TOM_TAT,
    )
    bao_cao = soan_theo_muc(b, llm)
    assert [c.text_vi for c in bao_cao.muc[0].cau] == ["Trần học phí tăng 10%."]
    assert bao_cao.muc[0].so_cau_bi_loai == 2
    assert kiem_tra(bao_cao, b).dat


def test_nhanh_khong_co_bang_chung_thanh_khoang_trong_va_khong_ton_luot_goi():
    b = _bundle()
    b.evidence = [e for e in b.evidence if e.id == "e1"]
    b.claims = [c for c in b.claims if c.id == "c1"]
    llm = _tra_loi(
        {"cau": [{"text_vi": "Tăng 10%.", "text_en": "x", "evidence_ids": ["e1"]}]},
        _TOM_TAT,
    )
    bao_cao = soan_theo_muc(b, llm)
    assert [g.sub_query_id for g in bao_cao.khoang_trong] == ["sq2"]
    assert bao_cao.so_luot_goi_mo_hinh == 2  # không gọi cho nhánh rỗng


def test_bat_dong_chi_vao_muc_co_bang_chung_lien_quan():
    b = _bundle()
    b.conflicts = [
        EvidenceConflict(
            evidence_id_a="e2", evidence_id_b="e1", loai="so_lieu",
            mo_ta="hai nguồn nói khác nhau về mốc áp dụng",
        )
    ]
    b.conflicts[0].evidence_id_a = "e2"
    b.conflicts[0].evidence_id_b = "e2"
    llm = _tra_loi(
        {"cau": [{"text_vi": "Tăng 10%.", "text_en": "x", "evidence_ids": ["e1"]}]},
        {"cau": [{"text_vi": "Từ 2025-2026.", "text_en": "y", "evidence_ids": ["e2"]}]},
        _TOM_TAT,
    )
    soan_theo_muc(b, llm)
    system_sq1 = llm.calls[0]["system"]
    system_sq2 = llm.calls[1]["system"]
    assert "mốc áp dụng" not in system_sq1
    assert "mốc áp dụng" in system_sq2


def test_kiem_bat_so_khong_co_trong_trich_dan():
    b = _bundle()
    llm = _tra_loi(
        {"cau": [{"text_vi": "Trần học phí tăng 15%.", "text_en": "x", "evidence_ids": ["e1"]}]},
        {"cau": [{"text_vi": "Từ năm học 2025-2026.", "text_en": "y", "evidence_ids": ["e2"]}]},
        _TOM_TAT,
    )
    ket = kiem_tra(soan_theo_muc(b, llm), b)
    assert ket.so_cau_co_so_lieu_lech == 1
    assert not ket.dat
    # câu thân bài mang số không có trong trích dẫn -> bắt; đồng thời tóm tắt
    # (nói 10%) giờ cũng lệch so với thân bài -> bắt nốt, đúng theo luật.
    assert sorted(
        l.chi_tiet for l in ket.loi if l.loai == "so_khong_co_trong_trich_dan"
    ) == ["15", "tóm tắt: 10"]
    assert "15" not in dong_tom_tat(ket)  # dòng tóm tắt chỉ đếm, không kể chi tiết


def test_dau_thap_phan_viet_anh_khong_bi_bao_dong_gia():
    """8,18% trong câu và 8.18% trong trích dẫn là MỘT số — không được kêu."""
    b = _bundle()
    b.evidence[0].quote = "tăng trưởng đạt 8.18% trong 6 tháng, tổng 1,200 tỷ"
    llm = _tra_loi(
        {"cau": [{"text_vi": "Tăng trưởng đạt 8,18%, tổng 1.200 tỷ.", "text_en": "x",
                  "evidence_ids": ["e1"]}]},
        {"cau": [{"text_vi": "Từ 2025-2026.", "text_en": "y", "evidence_ids": ["e2"]}]},
        {"summary_vi": "Tăng 8,18%.", "summary_en": "Up 8.18%."},
    )
    ket = kiem_tra(soan_theo_muc(b, llm), b)
    assert ket.dat, [l.model_dump() for l in ket.loi]


def test_tom_tat_khong_duoc_mang_so_moi():
    b = _bundle()
    llm = _tra_loi(
        {"cau": [{"text_vi": "Trần học phí tăng 10%.", "text_en": "x", "evidence_ids": ["e1"]}]},
        {"cau": [{"text_vi": "Từ năm học 2025-2026.", "text_en": "y", "evidence_ids": ["e2"]}]},
        {"summary_vi": "Tổng mức tăng ba năm là 35%.", "summary_en": "z"},
    )
    ket = kiem_tra(soan_theo_muc(b, llm), b)
    assert any("tóm tắt" in l.chi_tiet for l in ket.loi)


def test_tom_tat_chi_thay_cau_da_viet_khong_thay_trich_dan():
    b = _bundle()
    llm = _tra_loi(
        {"cau": [{"text_vi": "Trần học phí tăng 10%.", "text_en": "x", "evidence_ids": ["e1"]}]},
        {"cau": [{"text_vi": "Từ năm học 2025-2026.", "text_en": "y", "evidence_ids": ["e2"]}]},
        _TOM_TAT,
    )
    soan_theo_muc(b, llm)
    ngu_canh_tom_tat = llm.calls[-1]["messages"][0].content
    assert "e1" not in ngu_canh_tom_tat and "trần học phí tăng 10%" not in ngu_canh_tom_tat
    assert "Trần học phí tăng 10%." in ngu_canh_tom_tat


def test_bundle_khong_co_ke_hoach_thi_tra_bao_cao_rong():
    b = _bundle()
    b.plan = None
    llm = _tra_loi()
    bao_cao = soan_theo_muc(b, llm)
    assert bao_cao.muc == [] and bao_cao.so_luot_goi_mo_hinh == 0
    assert llm.calls == []



# --- Cô lập lỗi theo mục (17/10/2026, chuyển mặc định sang per_section) ------

import pytest as _pytest


def _hong(loai=ValueError, thong_diep="JSON hỏng"):
    def _fn(_m, _s):
        raise loai(thong_diep)

    return _fn


def test_mot_muc_hong_khong_keo_ca_bao_cao():
    """Mục sq1 trả JSON hỏng: mục sq2 vẫn in, sq1 vào khoảng trống và muc_loi."""
    b = _bundle()
    llm = _tra_loi(
        _hong(), _hong(),  # hỏng cả lượt đầu lẫn lượt thử lại
        {"cau": [{"text_vi": "Áp dụng từ năm học 2025-2026.", "text_en": "y", "evidence_ids": ["e2"]}]},
        _TOM_TAT,
    )
    bao_cao = soan_theo_muc(b, llm)
    assert [m.sub_query_id for m in bao_cao.muc] == ["sq2"]
    gap = bao_cao.khoang_trong[0]
    assert (gap.sub_query_id, gap.ly_do, gap.so_nhan_dinh) == ("sq1", "loi_soan", 1)
    assert bao_cao.muc_loi[0]["sub_query_id"] == "sq1" and "JSON hỏng" in bao_cao.muc_loi[0]["loi"]
    assert bao_cao.summary_vi == _TOM_TAT["summary_vi"]
    assert bao_cao.so_luot_goi_mo_hinh == 4, "lượt hỏng vẫn là lượt đã tốn tiền"


def test_phan_hoi_bi_cat_o_mot_muc_cung_duoc_co_lap():
    from vi_research_agent.llm.anthropic_client import PhanHoiBiCat

    b = _bundle()
    llm = _tra_loi(
        {"cau": [{"text_vi": "Trần học phí tăng 10%.", "text_en": "x", "evidence_ids": ["e1"]}]},
        _hong(PhanHoiBiCat, "bị cắt ở trần max_tokens=32000"),
        _TOM_TAT,
    )
    bao_cao = soan_theo_muc(b, llm)
    assert [m.sub_query_id for m in bao_cao.muc] == ["sq1"]
    assert "max_tokens" in bao_cao.muc_loi[0]["loi"]


def test_loi_api_khong_bi_nuot():
    """Lỗi mạng/khoá hỏng mọi mục như nhau — nuốt đi chỉ ra báo cáo rỗng
    trông như hợp lệ, nên phải nổi lên."""
    b = _bundle()
    llm = _tra_loi(_hong(ConnectionError, "mất mạng"))
    with _pytest.raises(ConnectionError):
        soan_theo_muc(b, llm)


def test_tom_tat_hong_thi_cac_muc_van_con():
    b = _bundle()
    llm = _tra_loi(
        {"cau": [{"text_vi": "Trần học phí tăng 10%.", "text_en": "x", "evidence_ids": ["e1"]}]},
        {"cau": [{"text_vi": "Áp dụng từ năm học 2025-2026.", "text_en": "y", "evidence_ids": ["e2"]}]},
        _hong(),
        _hong(),  # từ 08/11/2026 tóm tắt được thử lại một lần
    )
    bao_cao = soan_theo_muc(b, llm)
    assert len(bao_cao.muc) == 2 and bao_cao.loi_tom_tat
    assert "Không tạo được đoạn tóm tắt" in bao_cao.summary_vi


def test_moi_muc_hong_thi_tom_tat_noi_ro_khong_co_bang_chung():
    b = _bundle()
    bao_cao = soan_theo_muc(b, _tra_loi(_hong(), _hong(), _hong(), _hong()))
    assert bao_cao.muc == [] and len(bao_cao.muc_loi) == 2
    assert bao_cao.summary_vi.startswith("Không tìm thấy bằng chứng")



def test_json_hong_thu_lai_mot_lan_va_nhac_tranh_ngoac_kep():
    """Lần chạy 17/10/2026: nhánh 22 nhận định mất vì `"xanh"` không escape.
    Lượt thử lại phải qua, và system prompt lượt thử lại có lời nhắc."""
    b = _bundle()
    llm = _tra_loi(
        _hong(),
        {"cau": [{"text_vi": "Trần học phí tăng 10%.", "text_en": "x", "evidence_ids": ["e1"]}]},
        {"cau": [{"text_vi": "Áp dụng từ năm học 2025-2026.", "text_en": "y", "evidence_ids": ["e2"]}]},
        _TOM_TAT,
    )
    bao_cao = soan_theo_muc(b, llm)
    assert [m.sub_query_id for m in bao_cao.muc] == ["sq1", "sq2"]
    assert bao_cao.muc_loi == [] and bao_cao.so_muc_thu_lai == 1
    assert "LẦN TRƯỚC" not in llm.calls[0]["system"] and "LẦN TRƯỚC" in llm.calls[1]["system"]


def test_bi_cat_khong_thu_lai():
    from vi_research_agent.llm.base import PhanHoiBiCat

    b = _bundle()
    llm = _tra_loi(
        _hong(PhanHoiBiCat, "bị cắt"),
        {"cau": [{"text_vi": "Áp dụng từ năm học 2025-2026.", "text_en": "y", "evidence_ids": ["e2"]}]},
        _TOM_TAT,
    )
    bao_cao = soan_theo_muc(b, llm)
    assert [m.sub_query_id for m in bao_cao.muc] == ["sq2"] and bao_cao.so_muc_thu_lai == 0


def test_moi_cau_sai_id_thi_ly_do_la_cau_bi_loai():
    b = _bundle()
    llm = _tra_loi(
        {"cau": [{"text_vi": "Bịa.", "text_en": "x", "evidence_ids": ["khong-ton-tai"]}]},
        {"cau": []},
    )
    bao_cao = soan_theo_muc(b, llm)
    assert [(g.sub_query_id, g.ly_do) for g in bao_cao.khoang_trong] == [
        ("sq1", "cau_bi_loai"), ("sq2", "khong_co_bang_chung")
    ]


def test_nhan_dinh_khong_nhanh_thanh_muc_rieng():
    """Trước 17/10/2026 các nhận định sub_query_id rỗng rơi khỏi báo cáo."""
    from vi_research_agent.report.sections import TIEU_DE_NGOAI_NHANH

    st = PipelineState()
    st.plan = ResearchPlan(original_query="học phí", sub_queries=[SubQuery(id="sq1", text="mức trần", priority=1)])
    st.sources = [Source(id="s1", url="https://a.vn/x", title="A")]
    st.claims = [
        Claim(id="c1", text="Trần tăng 10%", sub_query_id="sq1"),
        Claim(id="c9", text="Bộ GD công bố lộ trình", sub_query_id=None),
    ]
    st.evidence = [
        ExtractedEvidence(id="e1", claim_id="c1", source_id="s1", quote="trần tăng 10%"),
        ExtractedEvidence(id="e9", claim_id="c9", source_id="s1", quote="Bộ GD công bố lộ trình"),
    ]
    b = bd.tu_state(st, load_config())
    llm = _tra_loi(
        {"cau": [{"text_vi": "Trần tăng 10%.", "text_en": "x", "evidence_ids": ["e1"]}]},
        {"cau": [{"text_vi": "Bộ GD công bố lộ trình.", "text_en": "y", "evidence_ids": ["e9"]}]},
        _TOM_TAT,
    )
    bao_cao = soan_theo_muc(b, llm)
    assert [m.tieu_de for m in bao_cao.muc] == ["mức trần", TIEU_DE_NGOAI_NHANH]
    assert bao_cao.muc[1].cau[0].sub_query_id == ""
    # Đọc lại được sau khi ghi ra JSON (lỗi thật 17/10/2026: ghi null → không validate).
    from vi_research_agent.models.schemas import CitedStatement

    CitedStatement.model_validate(bao_cao.muc[1].cau[0].model_dump(mode="json"))
    assert CitedStatement.model_validate({"text_vi": "a", "text_en": "b", "sub_query_id": None}).sub_query_id == ""
    assert "e9" in llm.calls[1]["messages"][0].content and "e1" not in llm.calls[1]["messages"][0].content



def test_gioi_han_nhan_dinh_moi_muc_uu_tien_eec_giu_thu_tu():
    """Báo cáo 17/10/2026 dài ~16.600 từ. Mỗi mục chỉ đưa vào ``toi_da`` nhận
    định, xếp theo EEC → số nguồn → số bằng chứng → thứ tự đến; thứ tự trong
    mục giữ như ban đầu."""
    from vi_research_agent.models.schemas import EvidenceMetrics
    from vi_research_agent.report.sections import chon_nhan_dinh_cho_muc

    cs = [Claim(id=f"c{i}", text=f"n{i}") for i in range(5)]
    ev = {c.id: [ExtractedEvidence(id=f"e{c.id}", claim_id=c.id, source_id="s", quote="q")] for c in cs}
    ev["c4"].append(ExtractedEvidence(id="ec4b", claim_id="c4", source_id="s2", quote="q2"))
    eec = {"c0": 1.0, "c1": 2.4, "c2": 1.0, "c3": 1.0, "c4": 1.0}
    ms = {k: EvidenceMetrics(claim_id=k, raw_source_count=1 + (k == "c4"), effective_evidence_count=v, independence_ratio=1.0) for k, v in eec.items()}
    chon = chon_nhan_dinh_cho_muc(cs, ms, ev, 3)
    assert [c.id for c in chon] == ["c0", "c1", "c4"]
    assert chon_nhan_dinh_cho_muc(cs, ms, ev, None) == cs


def test_soan_theo_muc_gioi_han_va_dem_phan_bo_qua():
    b = _bundle()
    llm = _tra_loi(
        {"cau": [{"text_vi": "Trần học phí tăng 10%.", "text_en": "x", "evidence_ids": ["e1"]}]},
        {"cau": [{"text_vi": "Áp dụng từ năm học 2025-2026.", "text_en": "y", "evidence_ids": ["e2"]}]},
        _TOM_TAT,
    )
    bao_cao = soan_theo_muc(b, llm, max_nhan_dinh_moi_muc=1)
    assert bao_cao.so_nhan_dinh_bo_qua == 0  # mỗi mục chỉ có 1 nhận định



def _bundle_hai_nhan_dinh_mot_muc() -> bd.EvidenceBundle:
    """sq1 có 2 nhận định: c1 (2 nguồn) và c3 (1 nguồn) → giới hạn 1 lược c3."""
    st = PipelineState()
    st.plan = ResearchPlan(original_query="học phí", sub_queries=[SubQuery(id="sq1", text="mức trần học phí", priority=1)])
    st.sources = [
        Source(id="s1", url="https://vnexpress.net/a", title="VnExpress"),
        Source(id="s2", url="https://tuoitre.vn/b", title="Tuổi Trẻ"),
        Source(id="s3", url="https://blog.x/c", title="Blog"),
    ]
    st.claims = [
        Claim(id="c1", text="Trần học phí tăng 10%", sub_query_id="sq1"),
        Claim(id="c3", text="Một số trường tăng 15%", sub_query_id="sq1"),
    ]
    st.evidence = [
        ExtractedEvidence(id="e1", claim_id="c1", source_id="s1", quote="trần học phí tăng 10%"),
        ExtractedEvidence(id="e2", claim_id="c1", source_id="s2", quote="học phí tăng 10% theo trần"),
        ExtractedEvidence(id="e3", claim_id="c3", source_id="s3", quote="một số trường tăng 15%"),
    ]
    return bd.tu_state(st, load_config())


def test_nhan_dinh_bi_luoc_khong_mat_im_lang():
    """§5.6: không loại bỏ im lặng — nhận định bị giới hạn mỗi mục lược đi phải
    có trong báo cáo (kèm EEC + URL) và trong phụ lục Markdown."""
    from vi_research_agent.export.markdown import to_markdown
    from vi_research_agent.report.sections import sang_bao_cao_song_ngu

    b = _bundle_hai_nhan_dinh_mot_muc()
    llm = _tra_loi(
        {"cau": [{"text_vi": "Trần học phí tăng 10%.", "text_en": "x", "evidence_ids": ["e1", "e2"]}]},
        _TOM_TAT,
    )
    bao_cao = soan_theo_muc(b, llm, max_nhan_dinh_moi_muc=1)
    assert bao_cao.so_nhan_dinh_bo_qua == 1
    [luoc] = bao_cao.nhan_dinh_luoc
    assert (luoc.claim_id, luoc.tieu_de_muc, luoc.urls) == ("c3", "mức trần học phí", ["https://blog.x/c"])
    # bundle thử không qua bước 5 nên chưa có EEC: phải in "chưa đo được", không in 0.
    assert luoc.eec is None

    report = sang_bao_cao_song_ngu(bao_cao, b)
    assert [n.claim_id for n in report.nhan_dinh_luoc] == ["c3"]
    md = to_markdown(report, sources=b.sources, plan=b.plan)
    assert "## Nhận định khác chưa đưa vào thân bài" in md
    assert "Một số trường tăng 15%" in md and "(https://blog.x/c)" in md
    assert "EEC chưa đo được" in md


def test_khong_luoc_gi_thi_khong_in_phu_luc():
    from vi_research_agent.export.markdown import to_markdown
    from vi_research_agent.report.sections import sang_bao_cao_song_ngu

    b = _bundle()
    llm = _tra_loi(
        {"cau": [{"text_vi": "Trần học phí tăng 10%.", "text_en": "x", "evidence_ids": ["e1"]}]},
        {"cau": [{"text_vi": "Áp dụng từ năm học 2025-2026.", "text_en": "y", "evidence_ids": ["e2"]}]},
        _TOM_TAT,
    )
    bao_cao = soan_theo_muc(b, llm, max_nhan_dinh_moi_muc=1)
    assert bao_cao.nhan_dinh_luoc == []
    assert "chưa đưa vào thân bài" not in to_markdown(sang_bao_cao_song_ngu(bao_cao, b), sources=b.sources, plan=b.plan)



def test_so_tu_cau_hoi_la_co_nhe_tach_khoi_so_khong_nguon():
    """08/11/2026: 11/12 câu bị cờ ở XH-03/PL-02 là số người dùng đã nêu trong
    câu hỏi ("năm 2026", "Luật … 2025") — tách thành cờ nhẹ; số thật sự không
    có nguồn vẫn là cờ nặng."""
    b = _bundle()
    llm = _tra_loi(
        {"cau": [
            {"text_vi": "Năm 2031, trần học phí tăng 10%.", "text_en": "x", "evidence_ids": ["e1"]},
            {"text_vi": "Năm 2099 trần học phí tăng 10%.", "text_en": "z", "evidence_ids": ["e1"]},
        ]},
        {"cau": [{"text_vi": "Áp dụng từ năm học 2025-2026.", "text_en": "y", "evidence_ids": ["e2"]}]},
        _TOM_TAT,
    )
    bao_cao = soan_theo_muc(b, llm)
    cu = kiem_tra(bao_cao, b)
    moi = kiem_tra(bao_cao, b, cau_hoi="Trần học phí năm 2031 tăng bao nhiêu?")
    assert cu.so_cau_co_so_lieu_lech == 2 and cu.so_cau_co_so_tu_cau_hoi == 0, "không truyền câu hỏi: như cũ"
    assert moi.so_cau_co_so_lieu_lech == 1 and moi.so_cau_co_so_tu_cau_hoi == 1
    assert {l.loai for l in moi.loi} >= {"so_tu_cau_hoi", "so_khong_co_trong_trich_dan"}
    assert [l.chi_tiet for l in moi.loi if l.loai == "so_khong_co_trong_trich_dan"] == ["2099"]



def test_tom_tat_hong_lan_dau_thu_lai_duoc():
    """08/11/2026, PL-08: JSON tóm tắt hỏng một lần → thử lại, không mất tóm tắt."""
    b = _bundle()
    llm = _tra_loi(
        {"cau": [{"text_vi": "Trần học phí tăng 10%.", "text_en": "x", "evidence_ids": ["e1"]}]},
        {"cau": [{"text_vi": "Áp dụng từ năm học 2025-2026.", "text_en": "y", "evidence_ids": ["e2"]}]},
        _hong(),
        _TOM_TAT,
    )
    bao_cao = soan_theo_muc(b, llm)
    assert bao_cao.loi_tom_tat is None and bao_cao.summary_vi == _TOM_TAT["summary_vi"]
    assert "ngoặc kép" in llm.calls[-1]["system"]
