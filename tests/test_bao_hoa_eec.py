"""Tiêu chí dừng eec_bao_hoa + chế độ "ghi đủ vòng" (08/11/2026).

Bối cảnh: trên 5 lần chạy thật, 90–97% nhận định chỉ có 1 nguồn độc lập nên
"mọi nhận định trọng yếu đạt EEC ≥ k" không bao giờ thoả — tiêu chí eec thuần
luôn chạy tới hết ngân sách. eec_bao_hoa dừng khi một vòng mới không làm độ
phủ EEC tăng đáng kể.
"""
import test_vong_nghien_cuu as tv
from fakes import FakeLLMClient, FakeSearchProvider

from vi_research_agent.models.schemas import (
    Claim,
    EvidenceMetrics,
    ResearchPlan,
    Source,
    SourceLanguage,
    SubQuery,
)
from vi_research_agent.pipeline.vong_nghien_cuu import do_phu_eec


def _m(cid, eec, n):
    return EvidenceMetrics(claim_id=cid, effective_evidence_count=eec, raw_source_count=n, independence_ratio=eec / n)


def test_do_phu_eec_tinh_tren_o_trong_yeu_va_o_trong_bang_0():
    plan = ResearchPlan(original_query="q", sub_queries=[SubQuery(id="a", text="a"), SubQuery(id="b", text="b")])
    claims = [Claim(id="c1", text="x", sub_query_id="a"), Claim(id="c2", text="y", sub_query_id="a")]
    # nhánh a: c1 EEC 3 (đủ k) + c2 EEC 1.5 + 1 ô trống; nhánh b: 3 ô trống.
    dp = do_phu_eec(plan, claims, [_m("c1", 3.0, 3), _m("c2", 1.5, 2)], k=3.0, so_trong_yeu=3)
    assert abs(dp - (1.0 + 0.5) / 6) < 1e-9
    # EEC vượt k bị chặn ở 1 — không để một nhận định rất mạnh che nhánh trống.
    assert do_phu_eec(plan, claims[:1], [_m("c1", 9.0, 9)], k=3.0, so_trong_yeu=3) == 1 / 6


def _nguon():
    cu = Source(url="https://a.vn/bai-1", raw_text=f"Theo hải quan, {tv._QUOTE_A} Doanh nghiệp điều chỉnh.", language=SourceLanguage.VI)
    # Bài 2 chép lại đúng câu của bài 1: vòng 2 mang về nguồn MỚI nhưng KHÔNG
    # độc lập — EEC (và độ phủ) gần như không đổi → bão hoà.
    moi = Source(url="https://b.vn/bai-2", raw_text=f"Báo cáo ngành ghi nhận {tv._QUOTE_A} trong quý.", language=SourceLanguage.VI)
    return FakeSearchProvider(responses_by_query={"số liệu hải quan thép EU": [cu, moi]}, default=[cu])


def _chay(monkeypatch, tmp_path, che_do, responses):
    monkeypatch.setattr("vi_research_agent.pipeline.step3_extraction.segment_words", lambda text, segmenter: text.split())
    a = tv._agent(FakeLLMClient(json_responses=responses), _nguon(), max_rounds=3, tieu_chi="eec_bao_hoa")
    a.config.snapshot.che_do = che_do
    a.config.snapshot.thu_muc = str(tmp_path)
    return a.run("CBAM?")


def test_bao_hoa_dung_o_vong_2_khi_nguon_moi_khong_doc_lap(monkeypatch, tmp_path):
    st = _chay(monkeypatch, tmp_path, "tat", [
        tv._ke_hoach_mot_nhanh,
        tv._boc_tach(tv._QUOTE_A, "Xuất khẩu thép sang EU giảm."),
        tv._viet_lai("số liệu hải quan thép EU"),
        tv._boc_tach(tv._QUOTE_A, "Xuất khẩu thép sang EU giảm."),
        tv._bao_cao,
    ])
    assert [v.ly_do_dung for v in st.vong_log] == [None, "bao_hoa_eec"]
    assert st.vong_log[0].do_phu_eec is not None and st.vong_log[1].do_phu_eec is not None
    assert st.vong_log[1].do_phu_eec - st.vong_log[0].do_phu_eec < 0.05


def test_ghi_du_vong_khong_dung_som_chi_ghi_lai(monkeypatch, tmp_path):
    """Chế độ ghi snapshot: tiêu chí LẼ RA dừng ở vòng 2 nhưng vòng vẫn chạy
    tiếp để snapshot có vòng 3 cho các chiến lược khác khi phát lại."""
    st = _chay(monkeypatch, tmp_path, "ghi", [
        tv._ke_hoach_mot_nhanh,
        tv._boc_tach(tv._QUOTE_A, "Xuất khẩu thép sang EU giảm."),
        tv._viet_lai("số liệu hải quan thép EU"),
        tv._boc_tach(tv._QUOTE_A, "Xuất khẩu thép sang EU giảm."),
        tv._viet_lai("truy vấn vòng ba"),
        tv._boc_tach(tv._QUOTE_A, "Xuất khẩu thép sang EU giảm."),
        tv._bao_cao,
    ])
    assert len(st.vong_log) == 3 and st.vong_log[-1].ly_do_dung == "het_tran_vong"
    assert st.vong_log[1].dung_theo_tieu_chi == "bao_hoa_eec"
    assert st.vong_log[1].ly_do_dung is None, "ghi đủ vòng: không dừng theo tiêu chí"


# --- eec_nhanh_nguon + so_vong_toi_thieu_dung (14/11/2026) -------------------

def _chay_nn(monkeypatch, tmp_path, responses, *, min_sources=2, vong_toi_thieu=1):
    monkeypatch.setattr("vi_research_agent.pipeline.step3_extraction.segment_words", lambda text, segmenter: text.split())
    a = tv._agent(FakeLLMClient(json_responses=responses), _nguon(), max_rounds=3, tieu_chi="eec_nhanh_nguon", min_sources=min_sources)
    a.config.workflow_limits.so_vong_toi_thieu_dung = vong_toi_thieu
    a.config.snapshot.che_do = "tat"
    a.config.snapshot.thu_muc = str(tmp_path)
    return a.run("CBAM?")


_VONG2 = [
    tv._ke_hoach_mot_nhanh,
    tv._boc_tach(tv._QUOTE_A, "Xuất khẩu thép sang EU giảm."),
    tv._viet_lai("số liệu hải quan thép EU"),
    tv._boc_tach(tv._QUOTE_A, "Xuất khẩu thép sang EU giảm."),
    tv._bao_cao,
]


def test_eec_nhanh_nguon_dung_khi_moi_nhanh_du_nguon_du_eec_thap(monkeypatch, tmp_path):
    """Vòng 1: nhánh có 1 nguồn < 2 → tìm tiếp (truy vấn vẫn do EEC chọn).
    Vòng 2: có 2 nguồn → dừng, dù nguồn thứ hai chép lại nguồn đầu (EEC ≈ 1)."""
    st = _chay_nn(monkeypatch, tmp_path, list(_VONG2))
    assert [v.ly_do_dung for v in st.vong_log] == [None, "moi_nhanh_du_nguon"]
    assert st.vong_log[0].do_phu_eec is not None, "EEC vẫn được tính trong vòng để chọn nhánh"


def test_so_vong_toi_thieu_hoan_dung_theo_tieu_chi(monkeypatch, tmp_path):
    """min_sources=1: vòng 1 đã đủ nguồn nhưng so_vong_toi_thieu_dung=2 → chỉ GHI
    lại tiêu chí, chạy tiếp, dừng ở vòng 2."""
    st = _chay_nn(monkeypatch, tmp_path, list(_VONG2), min_sources=1, vong_toi_thieu=2)
    assert [v.ly_do_dung for v in st.vong_log] == [None, "moi_nhanh_du_nguon"]
    assert st.vong_log[0].dung_theo_tieu_chi == "moi_nhanh_du_nguon"


def test_mac_dinh_giu_hanh_vi_cu():
    from vi_research_agent.config import load_config

    load_config.cache_clear()
    wl = load_config().workflow_limits
    assert wl.tieu_chi_dung == "eec_bao_hoa" and wl.so_vong_toi_thieu_dung == 1
