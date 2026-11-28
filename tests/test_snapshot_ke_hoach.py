"""Snapshot quỹ đạo truy vấn (search/snapshot_ke_hoach.py).

Tái hiện lỗi 07/11/2026: phát lại câu CBAM chỉ trúng 5/22 truy vấn vì kế
hoạch và truy vấn vòng 2 do mô hình sinh lại, chữ khác đi một chút.
"""
import json

import test_vong_nghien_cuu as tv
from fakes import FakeLLMClient, FakeSearchProvider

from vi_research_agent.models.schemas import ResearchPlan, Source, SourceLanguage, SubQuery
from vi_research_agent.search.snapshot_ke_hoach import SoKeHoach, khoa_cau_hoi

CAU = "CBAM tác động thế nào tới thép Việt Nam?"


def _tach_tu(monkeypatch):
    monkeypatch.setattr(
        "vi_research_agent.pipeline.step3_extraction.segment_words",
        lambda text, segmenter: text.split(),
    )


def _nguon():
    cu = Source(url="https://a.vn/bai-1", raw_text=f"Theo hải quan, {tv._QUOTE_A} Doanh nghiệp điều chỉnh.", language=SourceLanguage.VI)
    moi = Source(url="https://b.vn/bai-2", raw_text=f"Báo cáo ngành ghi nhận {tv._QUOTE_A} trong quý.", language=SourceLanguage.VI)
    return FakeSearchProvider(responses_by_query={"số liệu hải quan thép EU": [cu, moi]}, default=[cu])


def _agent(llm, search, che_do, thu_muc):
    a = tv._agent(llm, search)
    # Test này kiểm ghi/phát lại QUỸ ĐẠO; tắt "ghi đủ vòng" để số vòng giống
    # nhau giữa lần ghi và lần phát lại (chế độ đó có test riêng ở
    # tests/test_bao_hoa_eec.py).
    a.config.workflow_limits.ghi_du_vong = False
    a.config.snapshot.che_do = che_do
    a.config.snapshot.thu_muc = str(thu_muc)
    return a


def test_ghi_roi_phat_lai_khong_goi_mo_hinh_lap_ke_hoach_va_viet_lai(monkeypatch, tmp_path):
    _tach_tu(monkeypatch)
    llm_ghi = FakeLLMClient(json_responses=[
        tv._ke_hoach_mot_nhanh,
        tv._boc_tach(tv._QUOTE_A, "Xuất khẩu thép sang EU giảm."),
        tv._viet_lai("số liệu hải quan thép EU"),
        tv._boc_tach(tv._QUOTE_A, "Xuất khẩu thép sang EU giảm."),
        tv._bao_cao,
    ])
    tim_ghi = _nguon()
    s1 = _agent(llm_ghi, tim_ghi, "ghi", tmp_path).run(CAU)
    assert s1.so_vong == 2

    # Phát lại: CHỈ có lượt bóc tách + báo cáo. Nếu mã gọi lại mô hình lập kế
    # hoạch hay viết lại truy vấn thì sẽ nhận nhầm payload và vỡ/khác kết quả.
    llm_phat = FakeLLMClient(json_responses=[
        tv._boc_tach(tv._QUOTE_A, "Xuất khẩu thép sang EU giảm."),
        tv._boc_tach(tv._QUOTE_A, "Xuất khẩu thép sang EU giảm."),
        tv._bao_cao,
    ])
    tim_phat = _nguon()
    s2 = _agent(llm_phat, tim_phat, "phat_lai", tmp_path).run(CAU)

    assert [q.id for q in s2.plan.sub_queries] == [q.id for q in s1.plan.sub_queries]
    assert [c["query"] for c in tim_phat.calls] == [c["query"] for c in tim_ghi.calls]
    assert [s.url for s in s2.sources] == [s.url for s in s1.sources]
    assert len(llm_phat.calls) == 3
    assert s2.vong_log[1].truy_van_moi == ["số liệu hải quan thép EU"]


def test_tat_thi_khong_ghi_gi(monkeypatch, tmp_path):
    _tach_tu(monkeypatch)
    llm = FakeLLMClient(json_responses=[tv._ke_hoach_mot_nhanh, tv._boc_tach(tv._QUOTE_A, "x"), tv._bao_cao])
    a = _agent(llm, FakeSearchProvider(default=[]), "tat", tmp_path)
    a.config.workflow_limits.max_search_rounds = 1
    a.run(CAU)
    assert not (tmp_path / "ke_hoach").exists()


def test_phat_lai_chay_nhieu_vong_hon_lan_ghi_thi_de_mo_hinh_sinh(tmp_path):
    so = SoKeHoach(tmp_path, "ghi")
    plan = ResearchPlan(original_query=CAU, sub_queries=[SubQuery(id="a", text="x")])
    so.luu_ke_hoach(CAU, plan)
    so.luu_truy_van_vong(CAU, 2, [SubQuery(id="a", text="y")])
    p = SoKeHoach(tmp_path, "phat_lai")
    assert p.ke_hoach(CAU).sub_queries[0].id == "a" and p.da_dung_ke_hoach
    assert [q.text for q in p.truy_van_vong(CAU, 2)] == ["y"]
    assert p.truy_van_vong(CAU, 3) is None and p.vong_tu_snapshot == [2]


def test_ghi_moi_xoa_quy_dao_cu_va_khoa_bo_qua_khoang_trang(tmp_path):
    so = SoKeHoach(tmp_path, "ghi")
    plan = ResearchPlan(original_query=CAU, sub_queries=[SubQuery(id="a", text="x")])
    so.luu_ke_hoach(CAU, plan)
    so.luu_truy_van_vong(CAU, 2, [SubQuery(id="a", text="y")])
    so.luu_ke_hoach(CAU, plan)
    d = json.loads((tmp_path / "ke_hoach" / f"{khoa_cau_hoi(CAU)}.json").read_text(encoding="utf-8"))
    assert d["vong"] == {}
    assert khoa_cau_hoi("  CBAM  tác động thế nào tới thép Việt Nam? ") == khoa_cau_hoi(CAU)
